# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Stabilize, then project: projection-holographic-world toy, v0.2.0.

Two rings of N phase oscillators. The SOURCE ring holds the intended
pattern psi and is stabilized by the calibrator v0.2.0 loop (SELF-fine,
gain 4.0, lever "both", target D* from the frozen v0.1.0 reference). The
WORLD ring has its own native pattern chi = psi + 1.0 rad and its own
noise. After the source transient, the source's stabilized phases are
projected into the world as an extra drive beta_j * sin(theta_j - phi_j).

v0.2.0 adds (see prereg_v0.2.0.md):
  gravity  - bidirectional attraction: the source update gains
             gamma * sin(phi_j - theta_j), so the world pulls the source
             back during the projection window. gamma = 0 recovers v0.1.0.
  cascade  - eureka events: when a world site's local projection fidelity
             cos(phi_j - psi_j) crosses 0.9 upward, the drive to its
             neighbours j+/-1 is boosted x1.5 for the next 20 ticks.

v0.3.0 adds (see prereg_v0.3.0.md):
  spooky   - nonlocal action at a distance: a eureka ALSO boosts the
             ANTIPODE (j+24 mod 48) x1.5 for 20 ticks, and switches on a
             global field (all sites x1.1) for 20 ticks. Multipliers stack
             multiplicatively (targeted site while the field is active:
             1.5 x 1.1 = 1.65). Local mode is v0.2.0's cascade exactly.
  chains   - eureka cascades counted RECURSIVELY (breadth-first through
             the ring, no cap): a site joins a chain if it fires within
             20 ticks of ANY chain site it neighbours. Chain size is the
             number of distinct sites. Chains and rates are counted in
             the same measure window as P/W (ticks 1500-1999); the
             v0.2.0 one-step cascade mean is kept for comparison.
  hot      - the world noise sigma_w is swept up to the melt point 1.10
             (source sigma stays 0.20); the world is heated, not the
             source.

v0.6.0 adds (see prereg_v0.6.0.md):
  per_seed - per-seed D-level gate: the drive is ON only while the
             source's CURRENT D is above the seed's OWN median D
             (D_GATE_PER_SEED, from a source-only calibration, same
             method as D_GATE but per seed). Every seed broadcasts on
             ~50% of ticks; no seed is starved. Arms P (scale 2.0,
             budget-preserving) and Q (scale 1.0). No gate-code change
             was needed: run_projection already takes d_gate per run;
             v0.6.0 passes a different frozen value per seed.

v0.5.0 adds (see prereg_v0.5.0.md):
  d_level  - D-level gate: the drive is ON only while the source's
             CURRENT D is above D_GATE (the pooled median D from a
             source-only calibration, 0.9463587583991173). Clarity
             itself, not steadiness. Arms A (scale 1.0) and B
             (scale 2.0, budget-preserving).
  budget   - budget-preserving gating: when the gate is ON, the drive
             is scaled by 1/calibration duty (2.0 for both gates), so
             the time-averaged drive equals A when the realized duty
             equals the calibration duty. Arm C is the v0.4.0 variance
             gate with scale 2.0. The gate decision is a pure helper
             (gate_decision) so it is unit-testable.

  gate     - coherence-gated projection: the drive is ON only while the
             source is steady — the variance of D over the last GATE_K
             ticks is below GATE_VAR. The world receives the intention
             in clear bursts, not as a time average. The gate consumes
             no RNG; with gate_var = infinity it is always ON and the
             run reproduces the ungated trajectory exactly.

Conditions (see prereg.md for v0.1.0, prereg_v0.2.0.md for v0.2.0):
  none      - no projection (baseline: P0, W0).
  empathy   - state-dependent coupling (listen first): the drive budget A
              is allocated by local disorder w_j = (1 - cos(phi_j-chi_j))/2.
  blind     - uniform coupling: every site gets alpha = A.
  overwrite - empathy allocation, but the world's own anchor kp is
              switched off during projection (love = 0).
  unstab    - OBS source (loop off) with the empathy drive: stabilize-first
              control.

The source dynamics mirror calibrator.py exactly (same RNG streams, same
update order), so with gamma = 0 and cascades off its trajectory
reproduces the calibrator bit-for-bit; the world uses its own RNG stream
(seed*1000+777). Stdlib only. Deterministic per seed.
"""
import bisect
import json
import math
import os
import random
from collections import deque

N = 48
KAPPA = 0.5
KP = 0.03
DT = 0.1
TRANSIENT = 500
MEASURE = 1500
SIGMA_OBS = 0.02
GAIN = 4.0
DELTA_MAX = 0.05
DELTA_CHI = 1.0  # world native pattern chi = psi + 1.0 rad
PROJ_MEASURE = 500  # last 500 ticks of the projection window are measured
DRIVE_A = 0.02  # frozen operating point (prereg.md)
OVERWRITE_SWEEP = (0.005, 0.01, 0.015, 0.02, 0.03)
GAMMA_GRID = (0.0, 0.005, 0.01, 0.02)  # frozen (prereg_v0.2.0.md)
EUREKA_THRESHOLD = 0.9  # frozen local-fidelity threshold for a eureka
CASCADE_BOOST = 1.5  # frozen drive multiplier on a eureka's neighbours
CASCADE_WINDOW = 20  # frozen boost length in ticks
SPOOKY_FIELD = 1.1  # frozen global-field multiplier (prereg_v0.3.0.md)
ANTIPODE = N // 2  # 24: a site's antipode is j + 24 mod 48
GATE_K = 50  # frozen steadiness window in ticks (prereg_v0.4.0.md)
GATE_VAR = 4.8905517883035454e-05  # frozen median 50-tick D variance
# (pooled median from a source-only calibration; prereg_v0.4.0.md)
D_GATE = 0.9463587583991173  # frozen pooled median D (source-only
# calibration; prereg_v0.5.0.md). Gate ON iff current D >= D_GATE.
DUTY_D = 0.500  # calibration duty of the D-level gate (fraction of
# pooled calibration ticks with D >= D_GATE, exactly 0.500000)
SCALE_B = 2.0  # budget-preserving scale, Arm B: 1 / DUTY_D
SCALE_C = 2.0  # budget-preserving scale, Arm C: 1 / 0.500 (v0.4.0 duty)
D_GATE_PER_SEED = {  # frozen per-seed median D (source-only
    # calibration, same method as D_GATE but per seed; prereg_v0.6.0.md).
    # Gate ON iff current D >= the seed's own median, so every seed
    # broadcasts on ~50% of ticks (750/1500, by construction).
    7: 0.9388361517588022, 21: 0.9554743247615083,
    42: 0.898472402624074, 3: 0.9650454959883614,
    11: 0.934492229675089, 13: 0.9171418840387645,
    17: 0.9545942238782812, 23: 0.9543689478384958,
    29: 0.9554566440699076, 31: 0.9497977700987719}
SCALE_P = 2.0  # budget-preserving scale, Arm P: 1 / 0.500 (per-seed duty)

_REF_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "frozen_reference.json")
_REF = None


def load_reference():
    """Frozen v0.1.0 Phase 1 D* values, loaded from disk, never re-measured."""
    global _REF
    if _REF is None:
        with open(_REF_PATH) as f:
            _REF = json.load(f)
    return _REF


def d_star_for(seed, sigma):
    return load_reference()[f"{seed}|{sigma}"]["d_star"]


def synergy(pw_gl, pw_g, pw_l, pw_n):
    """Love+gravity synergy factor S (prereg_v0.2.0.md):
    S = PW(gravity, love) - PW(gravity, no love) - PW(no gravity, love)
        + PW(no gravity, no love).
    S > 0 synergy, S ~ 0 additive, S < 0 interference."""
    return pw_gl - pw_g - pw_l + pw_n


def cascade_sizes_from_events(events, window=CASCADE_WINDOW, n_sites=N):
    """Cascade sizes for a list of (tick, site) eureka events (time-ordered).

    For each seed event (t, j), the size is 1 + the number of DISTINCT
    immediate neighbours (j-1, j+1, ring-wrapped) that fire their own
    eureka within (t, t+window]. A seed that pulls no neighbour counts
    as size 1. Pure function, no RNG.
    """
    sizes = []
    for (t, j) in events:
        neighbours = {(j - 1) % n_sites, (j + 1) % n_sites}
        pulled = set()
        for (t2, j2) in events:
            if t < t2 <= t + window and j2 in neighbours:
                pulled.add(j2)
        sizes.append(1 + len(pulled))
    return sizes


def drive_multipliers(boost_until, spooky_until, t, spooky):
    """Per-site drive multipliers for this tick. Pure function, no RNG.

    Local (spooky=False): 1.5 on sites boosted by a recent eureka, 1.0
    elsewhere — exactly v0.2.0. Spooky: targeted sites (neighbour or
    antipode of a recent eureka) get 1.5 x 1.1 = 1.65 while the global
    field is active, any other site gets 1.1 while the field is active,
    1.0 otherwise. Multipliers stack multiplicatively
    (prereg_v0.3.0.md). The field is active while t < spooky_until; a
    site is boosted while t < boost_until[i]."""
    field = spooky and t < spooky_until
    mults = []
    for i in range(len(boost_until)):
        m = 1.0
        if t < boost_until[i]:
            m *= CASCADE_BOOST
        if field:
            m *= SPOOKY_FIELD
        mults.append(m)
    return mults


def chain_sizes_from_events(events, window=CASCADE_WINDOW, n_sites=N):
    """Recursive chain sizes for a list of (tick, site) eureka events
    (time-ordered). For each seed event, the chain is all events
    reachable from it: an event B is reachable from event A when B's
    site is a ring-neighbour of A's site (j_B = j_A +/- 1 mod n_sites)
    and t_A < t_B <= t_A + window. Chain size is the number of DISTINCT
    sites among the reachable events (the seed's site included). No cap:
    a chain can in principle wrap the whole ring. Computed exactly by
    dynamic programming over the event DAG in reverse time order, with
    one 48-bit mask per event (a site's bit is set when the site is in
    the reachable set). Pure function, no RNG."""
    if not events:
        return []
    by_site = {}
    for idx, (t, j) in enumerate(events):
        by_site.setdefault(j, []).append((t, idx))
    ticks_by_site = {}
    for j, lst in by_site.items():
        lst.sort()
        ticks_by_site[j] = [tt for (tt, _) in lst]
    masks = [0] * len(events)
    order = sorted(range(len(events)), key=lambda i: -events[i][0])
    for i in order:
        (t, j) = events[i]
        m = 1 << j
        for nb in ((j - 1) % n_sites, (j + 1) % n_sites):
            lst = by_site.get(nb)
            if not lst:
                continue
            ticks = ticks_by_site[nb]
            k = bisect.bisect_right(ticks, t)
            while k < len(lst) and ticks[k] <= t + window:
                m |= masks[lst[k][1]]
                k += 1
        masks[i] = m
    return [m.bit_count() for m in masks]


def eureka_rate_in_window(events, t0, t1):
    """Eureka events per 100 ticks in [t0, t1] (inclusive). Pure function."""
    n = sum(1 for (t, _j) in events if t0 <= t <= t1)
    return n * 100.0 / (t1 - t0 + 1)


def window_var(window):
    """Population variance of the values in window (a deque or list).
    Pure function, no RNG. Same /n convention as the variances
    elsewhere in this file."""
    n = len(window)
    if n == 0:
        return 0.0
    m = sum(window) / n
    return sum((x - m) ** 2 for x in window) / n


def gate_decision(gate_mode, d, d_window, gate_k, gate_var, d_gate):
    """Whether the projection drive is ON at this tick. Pure function,
    no RNG. gate_mode "variance": ON while the variance of D over the
    last gate_k ticks is below gate_var (v0.4.0; a short window
    defaults to ON). gate_mode "d_level": ON while the current D is
    above d_gate (v0.5.0). Unknown mode raises ValueError."""
    if gate_mode == "variance":
        return (len(d_window) < gate_k
                or window_var(d_window) < gate_var)
    if gate_mode == "d_level":
        return d >= d_gate
    raise ValueError(f"unknown gate_mode {gate_mode!r}")


def run_projection(seed, sigma_src, sigma_w, condition, A=DRIVE_A,
                   a_overwrite=None, gamma=0.0, cascade=False,
                   spooky=False, gated=False, gate_k=GATE_K,
                   gate_var=None, gate_mode="variance", d_gate=None,
                   gate_scale=1.0):
    """One projection run. Returns P/W means and variances over the measure
    window, the source D mean/var over the calibrator measure window
    (ticks >= TRANSIENT), the P/W series, and (v0.2.0/v0.3.0) cascade
    statistics.

    condition: "none", "empathy", "blind", "overwrite", "unstab".
    For "overwrite", a_overwrite is the drive budget (the empathy shape
    is kept, only the budget changes); the world's anchor is off.
    For "unstab" the source runs OBS (loop off) with the empathy drive.
    gamma: world->source pull, active only during the projection window.
    cascade: eureka detection + neighbour boost on (see prereg_v0.2.0.md).
    spooky: nonlocal boost on (antipode + global field, see
    prereg_v0.3.0.md); implies cascade detection. With gamma = 0.0,
    cascade = False and spooky = False this reproduces v0.1.0 exactly;
    with cascade = True and spooky = False it reproduces v0.2.0 exactly.
    gated: coherence gate on (see prereg_v0.4.0.md). The drive is ON
    only while the gate decision is true (see gate_decision); otherwise
    the drive is zero for that tick. gate_mode "variance" is the v0.4.0
    gate (variance of D over the last gate_k ticks below gate_var);
    gate_mode "d_level" is the v0.5.0 gate (current D above d_gate).
    v0.6.0 passes a per-seed d_gate (D_GATE_PER_SEED[seed]) for the
    same mode — the gate code is unchanged; only the threshold varies
    per seed.
    gate_scale multiplies the final per-site drive when the gate is ON
    (1.0 default; 2.0 for the budget-preserving arms of v0.5.0, so the
    time-averaged drive equals A when the realized duty equals the
    calibration duty). The gate multiplies the final per-site drive
    (after empathy allocation and cascade/spooky multipliers); eureka
    detection and boost bookkeeping continue regardless of gate state.
    The gate consumes no RNG. With gated = True and the gate forced ON
    (gate_var = infinity, or d_gate = -infinity) and gate_scale = 1.0
    the run reproduces the ungated trajectory exactly. gated = True
    requires gate_var (a float) for mode "variance" and d_gate (a
    float) for mode "d_level"; otherwise ValueError.
    """
    ref = load_reference()
    if gated and gate_mode == "variance" and gate_var is None:
        raise ValueError("gated=True with gate_mode='variance' requires"
                         " gate_var (a float)")
    if gated and gate_mode == "d_level" and d_gate is None:
        raise ValueError("gated=True with gate_mode='d_level' requires"
                         " d_gate (a float)")
    rng = random.Random(seed * 1000 + 7)
    obs_rng = random.Random(seed * 1000 + 99)
    wrng = random.Random(seed * 1000 + 777)
    psi = [2.0 * math.pi * i / N for i in range(N)]
    chi = [p + DELTA_CHI for p in psi]
    det = [rng.gauss(0.0, 0.02) for _ in range(N)]
    th = [psi[i] + rng.gauss(0.0, 0.1) for i in range(N)]
    wdet = [wrng.gauss(0.0, 0.02) for _ in range(N)]
    ph = [chi[i] + wrng.gauss(0.0, 0.1) for i in range(N)]
    d_star = ref[f"{seed}|{sigma_src}"]["d_star"]
    total = TRANSIENT + MEASURE
    p_series, w_series = [], []
    d_series = []  # source D over the calibrator measure window
    d_all = []  # source D for every tick (gate window + diagnostics)
    d_window = deque(maxlen=gate_k)  # last gate_k D values (v0.4.0)
    gate_on_ticks = 0  # projection-window ticks with the drive ON
    gate_total_ticks = 0  # projection-window ticks (drive ON or OFF)
    gate_scale_sum = 0.0  # sum of the applied gate factor over the
    # projection window (v0.5.0 diagnostic: mean_gate_scale =
    # gate_scale_sum / gate_total_ticks = duty * gate_scale when gated)
    d_on_sum = 0.0  # D during projection ticks, split by gate state
    d_on_n = 0      # (v0.5.0 diagnostic: does the gate select clearer
    d_off_sum = 0.0  # moments? Compare with v0.4.0's +0.0136 for the
    d_off_n = 0     # variance gate.)
    var_on_sum = 0.0  # 50-tick D variance, split the same way
    var_on_n = 0
    var_off_sum = 0.0
    var_off_n = 0
    events = []  # (tick, site) eureka events, time-ordered
    boost_until = [0] * N  # site j is boosted while t < boost_until[j]
    spooky_until = 0  # global field active while t < spooky_until
    prev_c = None  # previous tick's local fidelity, for crossing detection
    for t in range(total):
        # --- source: calibrator v0.2.0 (SELF gain 4.0 lever both; OBS if unstab)
        d = sum(math.cos(th[i] - psi[i]) for i in range(N)) / N
        d_all.append(d)
        d_window.append(d)
        if condition == "unstab":
            delta = 0.0
        else:
            d_obs = d + obs_rng.gauss(0.0, SIGMA_OBS)
            delta = max(-DELTA_MAX, min(DELTA_MAX, GAIN * (d_star - d_obs)))
        kp_eff = KP * (1.0 + delta)
        kappa_eff = KAPPA * (1.0 + delta)
        # --- world: projection drive for this tick ---
        projecting = t >= TRANSIENT and condition != "none"
        if projecting:
            wdis = [(1.0 - math.cos(ph[i] - chi[i])) / 2.0 for i in range(N)]
            mw = sum(wdis) / N
            shape = [wj / mw if mw > 1e-12 else 1.0 for wj in wdis]
            if condition == "blind":
                betas = [A] * N
            elif condition == "overwrite":
                budget = A if a_overwrite is None else a_overwrite
                betas = [budget * s for s in shape]
            else:  # empathy / unstab
                betas = [A * s for s in shape]
            kp_w = 0.0 if condition == "overwrite" else KP
            if cascade:
                mults = drive_multipliers(boost_until, spooky_until, t,
                                          spooky)
                betas = [b * m for b, m in zip(betas, mults)]
            if gated:
                # gate (v0.4.0 variance / v0.5.0 D-level): drive ON only
                # while gate_decision is true; when ON the final
                # per-site drive is scaled by gate_scale (budget-
                # preserving arms use 2.0), when OFF it is zero. The
                # window is full (gate_k values) long before the
                # projection window starts; if it were ever short, the
                # variance gate defaults to ON.
                on = gate_decision(gate_mode, d, d_window, gate_k,
                                   gate_var, d_gate)
                gate_total_ticks += 1
                # ON/OFF diagnostics (v0.5.0): D and 50-tick variance
                # at this tick, split by gate state.
                if on:
                    d_on_sum += d
                    d_on_n += 1
                    var_on_sum += window_var(d_window)
                    var_on_n += 1
                else:
                    d_off_sum += d
                    d_off_n += 1
                    var_off_sum += window_var(d_window)
                    var_off_n += 1
                if on:
                    gate_on_ticks += 1
                    gate_scale_sum += gate_scale
                    if gate_scale != 1.0:
                        betas = [b * gate_scale for b in betas]
                else:
                    betas = [0.0] * N
        else:
            betas = [0.0] * N
            kp_w = KP
        # --- eureka detection (state at start of tick, before stepping) ---
        if cascade and projecting:
            c_now = [math.cos(ph[i] - psi[i]) for i in range(N)]
            if prev_c is not None:
                for j in range(N):
                    if (c_now[j] >= EUREKA_THRESHOLD
                            and prev_c[j] < EUREKA_THRESHOLD):
                        events.append((t, j))
                        targets = ((j - 1) % N, (j + 1) % N)
                        if spooky:
                            # nonlocal: the antipode is boosted too.
                            targets = targets + ((j + ANTIPODE) % N,)
                        for nb in targets:
                            if t + CASCADE_WINDOW + 1 > boost_until[nb]:
                                boost_until[nb] = t + CASCADE_WINDOW + 1
                        if spooky:
                            # nonlocal: a global field switches on.
                            if t + CASCADE_WINDOW + 1 > spooky_until:
                                spooky_until = t + CASCADE_WINDOW + 1
            prev_c = c_now
        # --- measure (last PROJ_MEASURE ticks) ---
        if t >= total - PROJ_MEASURE:
            p_series.append(sum(math.cos(ph[i] - psi[i])
                                for i in range(N)) / N)
            w_series.append(sum(math.cos(ph[i] - chi[i])
                                for i in range(N)) / N)
        if t >= TRANSIENT:
            d_series.append(d)
        # --- step source (same order as calibrator.py) ---
        for i in range(N):
            drift = (det[i]
                     + kappa_eff * (math.sin(th[(i - 1) % N] - th[i])
                                    + math.sin(th[(i + 1) % N] - th[i]))
                     + kp_eff * math.sin(psi[i] - th[i]))
            if projecting:
                # gravity: the world pulls the source back (v0.2.0).
                drift += gamma * math.sin(ph[i] - th[i])
            th[i] += DT * drift + sigma_src * math.sqrt(DT) * rng.gauss(0.0, 1.0)
        # --- step world ---
        for i in range(N):
            drift = (wdet[i]
                     + KAPPA * (math.sin(ph[(i - 1) % N] - ph[i])
                                + math.sin(ph[(i + 1) % N] - ph[i]))
                     + kp_w * math.sin(chi[i] - ph[i])
                     + betas[i] * math.sin(th[i] - ph[i]))
            ph[i] += DT * drift + sigma_w * math.sqrt(DT) * wrng.gauss(0.0, 1.0)
    n = len(p_series)
    mp = sum(p_series) / n
    mw_ = sum(w_series) / n
    md = sum(d_series) / len(d_series)
    vd = sum((x - md) ** 2 for x in d_series) / len(d_series)
    vp = sum((x - mp) ** 2 for x in p_series) / n
    vw = sum((x - mw_) ** 2 for x in w_series) / n
    # --- cascade statistics (v0.3.0: counted in the SAME measure window
    # as P/W, ticks 1500-1999; seeds need a full 20-tick window inside
    # the run, t <= 1979. v0.2.0 counted over 500-1999; the one-step
    # mean below is therefore not directly comparable to v0.2.0's stored
    # values, and the chained metric is the judged one.) ---
    m0 = total - PROJ_MEASURE
    m1 = total - 1
    win_events = [(t, j) for (t, j) in events if m0 <= t <= m1]
    all_sizes = cascade_sizes_from_events(win_events)
    seed_sizes = [s for ((t, _j), s) in zip(win_events, all_sizes)
                  if t <= total - 1 - CASCADE_WINDOW]
    cascade_mean = (sum(seed_sizes) / len(seed_sizes)) if seed_sizes else None
    all_chains = chain_sizes_from_events(win_events)
    seed_chains = [s for ((t, _j), s) in zip(win_events, all_chains)
                   if t <= total - 1 - CASCADE_WINDOW]
    chain_mean = (sum(seed_chains) / len(seed_chains)) if seed_chains else None
    rate = eureka_rate_in_window(events, m0, m1)
    return {"P": mp, "W": mw_, "P+W": mp + mw_, "varP": vp, "varW": vw,
            "d_src_mean": md, "d_src_var": vd,
            "offset": md - d_star, "p_series": p_series,
            "w_series": w_series, "d_all": d_all,
            "duty": (gate_on_ticks / gate_total_ticks) if gated else 1.0,
            "gate_on_ticks": gate_on_ticks,
            "gate_total_ticks": gate_total_ticks,
            "mean_gate_scale": (gate_scale_sum / gate_total_ticks
                                if gated else 1.0),
            "d_on_mean": (d_on_sum / d_on_n) if d_on_n else None,
            "d_off_mean": (d_off_sum / d_off_n) if d_off_n else None,
            "var_on_mean": (var_on_sum / var_on_n) if var_on_n else None,
            "var_off_mean": (var_off_sum / var_off_n) if var_off_n else None,
            "cascade_mean": cascade_mean, "cascade_n": len(seed_sizes),
            "cascade_sizes": seed_sizes, "n_eurekas": len(events),
            "chain_mean": chain_mean, "chain_n": len(seed_chains),
            "chain_sizes": seed_chains,
            "eureka_rate": rate,
            "n_eurekas_window": len(win_events)}
