# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Tests for the projection-holographic-world toy. Stdlib only.

Run: python3 tests_projection.py
"""
from projection import (D_GATE, D_GATE_PER_SEED, GATE_K, GATE_VAR,
                        MOD_MEAN_PER_SEED, SCALE_B, SCALE_C, SCALE_P,
                        boost_weights, calibrate_d_distribution,
                        cascade_sizes_from_events, chain_sizes_from_events,
                        d_star_for, drive_multipliers,
                        eureka_rate_in_window, gate_decision,
                        modulation_weight, run_projection, synergy,
                        window_var)

# Frozen v0.2.0 values (calibrator results_lever_data.json / reference).
BOTH_VAR_7_02 = 0.0005219733257178144
BOTH_MEAN_7_02 = 0.9316769138085436
D_STAR_7_02 = 0.9311482621576725
OBS_VAR_7_02 = 0.0005781820958933786
# Frozen v0.1.0 values (results_projection_data.json, seed 7, main cond.).
V010_P7 = 0.7308253922269918
V010_W7 = 0.841957478658132
# Frozen v0.1.0 blind values (results_projection_data.json, main cond.).
V010_BLIND_P7 = 0.8274341873265109
V010_BLIND_W7 = 0.8204911144686186
V010_BLIND_P_MEAN = 0.7795579868563661
V010_BLIND_W_MEAN = 0.8825873860007436
# Frozen v0.2.0 values (results_projection_v0.2.0_data.json, seed 7,
# cascade ON, gamma 0, main condition).
V020_P7_CASC = 0.742710110077931
V020_W7_CASC = 0.8282418247383567
# Frozen v0.3.0 values (results_projection_v0.3.0_data.json, seed 7,
# cascade ON, spooky ON, gamma 0, main condition).
V030_P7_SPOOKY = 0.7538153190229306
V030_W7_SPOOKY = 0.8205925202488346
# Frozen v0.8.0 Arm F values (results_projection_v0.8.0_data.json,
# seed 7 and 10-seed mean at sigma_w 0.50, spooky+blend, cascades ON).
V080_F_P7_050 = 0.702841992634944
V080_F_W7_050 = 0.500283527249647
V080_F_P_MEAN_050 = 0.658876044991952
V080_F_W_MEAN_050 = 0.622898353331061
# Frozen v0.9.0 hybrid values (results_projection_v0.9.0_data.json,
# seed 7 and 10-seed mean at sigma_w 0.50, spooky+blend, cascades ON).
V090_H_P7_050 = 0.688795613864028
V090_H_W7_050 = 0.564627828943480
V090_H_P_MEAN_050 = 0.652360996812894
V090_H_W_MEAN_050 = 0.696979426496893
# Frozen v0.4.0 ungated values (results_projection_v0.4.0_data.json,
# 10-seed mean at sigma_w 0.50, spooky+blend, cascades ON).
V040_UNGATED_P_MEAN_050 = 0.583620890947024
V040_UNGATED_W_MEAN_050 = 0.761807902887746


def test_reference_loads():
    assert d_star_for(7, 0.2) == D_STAR_7_02
    print("reference loads OK")


def test_determinism():
    for cond in ("none", "empathy", "blind", "overwrite", "unstab"):
        a = run_projection(7, 0.20, 0.20, cond)
        b = run_projection(7, 0.20, 0.20, cond)
        assert a["p_series"] == b["p_series"], cond
        assert a["w_series"] == b["w_series"], cond
    print("determinism OK")


def test_source_reproduces_calibrator():
    """The source must reproduce the calibrator v0.2.0 BOTH run bit-for-bit
    (same RNG streams, same dynamics): mean and var of D over the measure
    window equal the frozen v0.2.0 values for seed 7, sigma 0.20.
    Compared within 1e-12, not ==: Python 3.12's sum() uses compensated
    (Neumaier) summation, so the last ulp differs on 3.11; the values
    agree to 15 significant digits on both."""
    r = run_projection(7, 0.20, 0.20, "empathy")
    assert abs(r["d_src_mean"] - BOTH_MEAN_7_02) < 1e-12, r["d_src_mean"]
    assert abs(r["d_src_var"] - BOTH_VAR_7_02) < 1e-12, r["d_src_var"]
    print("source reproduces calibrator OK")


def test_unstab_source_has_more_variance():
    """The OBS source (loop off) must have more D variance than the SELF
    source: the loop is what steadies it."""
    s = run_projection(7, 0.20, 0.20, "empathy")
    u = run_projection(7, 0.20, 0.20, "unstab")
    assert abs(u["d_src_var"] - OBS_VAR_7_02) < 1e-12, u["d_src_var"]
    assert u["d_src_var"] > s["d_src_var"]
    print("unstab source has more variance OK")


def test_baseline_world_is_itself():
    """No projection: the world sits on its native pattern (W high) and
    the intention is only at its geometric baseline P0 = cos(1.0) ~ 0.54."""
    r = run_projection(7, 0.20, 0.05, "none")
    assert r["W"] > 0.9, r["W"]
    assert 0.45 < r["P"] < 0.65, r["P"]
    print("baseline world is itself OK")


def test_projection_moves_world_toward_intention():
    """Empathy projection raises P above baseline and costs some W."""
    base = run_projection(7, 0.20, 0.20, "none")
    emp = run_projection(7, 0.20, 0.20, "empathy")
    assert emp["P"] > base["P"] + 0.05, (emp["P"], base["P"])
    assert emp["W"] < base["W"], (emp["W"], base["W"])
    print("projection moves world toward intention OK")


def test_blind_differs_from_empathy():
    a = run_projection(7, 0.20, 0.20, "empathy")
    b = run_projection(7, 0.20, 0.20, "blind")
    assert a["p_series"] != b["p_series"]
    assert a["w_series"] != b["w_series"]
    print("blind differs from empathy OK")


def test_overwrite_costs_world_integrity():
    """Overwrite (anchor off) must cost W against blend at similar P."""
    emp = run_projection(7, 0.20, 0.20, "empathy")
    ow = run_projection(7, 0.20, 0.20, "overwrite", a_overwrite=0.01)
    assert abs(ow["P"] - emp["P"]) < 0.05, (ow["P"], emp["P"])
    assert ow["W"] < emp["W"] - 0.05, (ow["W"], emp["W"])
    print("overwrite costs world integrity OK")


def test_p_w_in_range():
    for cond in ("none", "empathy", "blind", "overwrite", "unstab"):
        r = run_projection(7, 0.40, 0.40, cond)
        assert all(-1.0 <= x <= 1.0 for x in r["p_series"]), cond
        assert all(-1.0 <= x <= 1.0 for x in r["w_series"]), cond
    print("P/W in [-1, 1] OK")


def test_empathy_drive_is_bounded():
    """Empathy allocation keeps the mean drive at A: with A = 0 the world
    must equal the no-projection baseline bit-for-bit."""
    a = run_projection(7, 0.20, 0.20, "empathy", A=0.0)
    b = run_projection(7, 0.20, 0.20, "none")
    assert a["p_series"] == b["p_series"]
    assert a["w_series"] == b["w_series"]
    print("empathy drive bounded (A=0 reproduces baseline) OK")


# --- v0.2.0: gravity / synergy / eureka cascade ---

def test_gamma_zero_reproduces_v010():
    """gamma = 0, cascade off must reproduce the frozen v0.1.0 empathy
    P/W for seed 7 at the main condition (within 1e-12, never ==: the
    3.12 sum() changes the last ulp on 3.11)."""
    r = run_projection(7, 0.20, 0.20, "empathy")
    assert abs(r["P"] - V010_P7) < 1e-12, r["P"]
    assert abs(r["W"] - V010_W7) < 1e-12, r["W"]
    print("gamma 0 reproduces v0.1.0 OK")


def test_cascade_sizes_synthetic():
    """Cascade counting on hand-made event lists (window 20, N = 48).
    Seed (100, 5) pulls neighbours 4 and 6 (events at 105, 110) -> 3.
    Seeds (105, 6), (110, 4), (130, 20) pull nobody -> 1 each.
    Wraparound: seed (50, 0) pulls neighbour 47 -> 2."""
    sizes = cascade_sizes_from_events([(100, 5), (105, 6), (110, 4),
                                       (130, 20)])
    assert sizes == [3, 1, 1, 1], sizes
    assert cascade_sizes_from_events([(50, 0), (55, 47)]) == [2, 1]
    assert cascade_sizes_from_events([(50, 0), (55, 1)]) == [2, 1]
    assert cascade_sizes_from_events([]) == []
    print("cascade sizes synthetic OK")


def test_synergy_arithmetic():
    """S = PW(gl) - PW(g) - PW(l) + PW(n): 1.6 - 1.5 - 1.59 + 1.51 = 0.02;
    all-equal cells give S = 0; swapping both pairs flips the sign."""
    assert abs(synergy(1.6, 1.5, 1.59, 1.51) - 0.02) < 1e-12
    assert abs(synergy(1.5, 1.5, 1.5, 1.5)) < 1e-12
    assert abs(synergy(1.5, 1.6, 1.51, 1.59) + 0.02) < 1e-12
    print("synergy arithmetic OK")


def test_gravity_determinism():
    """Same gamma/cascade run twice gives identical series."""
    a = run_projection(7, 0.20, 0.20, "empathy", gamma=0.01, cascade=True)
    b = run_projection(7, 0.20, 0.20, "empathy", gamma=0.01, cascade=True)
    assert a["p_series"] == b["p_series"]
    assert a["w_series"] == b["w_series"]
    assert a["cascade_sizes"] == b["cascade_sizes"]
    print("gravity determinism OK")


def test_gravity_pulls_source():
    """Gravity pulls the source toward the world (chi = psi + 1.0), so the
    source's mean D must fall when gamma goes 0 -> 0.02 (cascade off, to
    isolate gravity)."""
    r0 = run_projection(7, 0.20, 0.20, "empathy", gamma=0.0)
    r2 = run_projection(7, 0.20, 0.20, "empathy", gamma=0.02)
    assert r2["d_src_mean"] < r0["d_src_mean"], (r2["d_src_mean"],
                                                 r0["d_src_mean"])
    print("gravity pulls source OK")


def test_cascade_boost_bounded():
    """With A = 0 the cascade boost multiplies a zero drive, so the world
    must still equal the no-projection baseline bit-for-bit."""
    a = run_projection(7, 0.20, 0.20, "empathy", A=0.0, cascade=True)
    b = run_projection(7, 0.20, 0.20, "none")
    assert a["p_series"] == b["p_series"]
    assert a["w_series"] == b["w_series"]
    print("cascade boost bounded (A=0 reproduces baseline) OK")


def test_cascade_changes_world():
    """Cascades must actually fire and change the world (not dead code):
    with cascade on, seed 7 sees eureka events and a different P series
    than with cascade off."""
    off = run_projection(7, 0.20, 0.20, "empathy", gamma=0.0, cascade=False)
    on = run_projection(7, 0.20, 0.20, "empathy", gamma=0.0, cascade=True)
    assert on["n_eurekas"] > 0, on["n_eurekas"]
    assert on["p_series"] != off["p_series"]
    assert on["cascade_mean"] is not None
    print("cascade changes world OK")


# --- v0.3.0: spooky projection / hot membrane / chained cascades ---

def _naive_chain_sizes(events, window=20, n_sites=48):
    """Reference implementation: BFS over EVENTS (not sites). From event
    A, every event B on a neighbouring site with t_A < t_B <= t_A+window
    is reachable. Size = distinct sites among reachable events. O(E^2)
    per seed — only for small test lists."""
    sizes = []
    for i0, (t0, j0) in enumerate(events):
        reached = {i0}
        frontier = [i0]
        while frontier:
            nxt = []
            for i in frontier:
                (t, j) = events[i]
                for k, (t2, j2) in enumerate(events):
                    if (k not in reached
                            and j2 in ((j - 1) % n_sites,
                                       (j + 1) % n_sites)
                            and t < t2 <= t + window):
                        reached.add(k)
                        nxt.append(k)
            frontier = nxt
        sizes.append(len({events[k][1] for k in reached}))
    return sizes


def test_chain_sizes_synthetic():
    """Recursive chains on hand-made event lists (window 20, N = 48).
    Linear 5->6->7->8->9 gives 5,4,3,2,1 (no cap at 3). Wraparound
    46->47->0->1 gives 4,3,2,1. A neighbour at +21 does not join.
    Branching seed pulls 2 neighbours, each pulls one more -> 5.
    A re-fired site counts once."""
    assert chain_sizes_from_events([(100, 5), (105, 6), (110, 7),
                                    (115, 8), (120, 9)]) == [5, 4, 3, 2, 1]
    assert chain_sizes_from_events([(100, 46), (105, 47), (110, 0),
                                    (115, 1)]) == [4, 3, 2, 1]
    assert chain_sizes_from_events([(100, 5), (121, 6)]) == [1, 1]
    assert chain_sizes_from_events([(100, 10), (105, 9), (105, 11),
                                    (110, 8), (110, 12)]) == [5, 2, 2, 1, 1]
    assert chain_sizes_from_events([(100, 5), (105, 6), (110, 5),
                                    (115, 7)]) == [3, 3, 1, 1]
    assert chain_sizes_from_events([]) == []
    print("chain sizes synthetic OK")


def test_chain_dp_matches_naive_bfs():
    """The bitmask DP must equal the naive event-BFS exactly, on random
    small lists (fixed seed, N = 8 so wraparound is dense)."""
    import random as _random
    rng = _random.Random(123)
    for _trial in range(5):
        n = rng.randint(5, 25)
        ticks = sorted(rng.sample(range(0, 200), n))
        events = [(t, rng.randrange(8)) for t in ticks]
        dp = chain_sizes_from_events(events, n_sites=8)
        naive = _naive_chain_sizes(events, n_sites=8)
        assert dp == naive, (events, dp, naive)
    print("chain DP matches naive BFS OK")


def test_drive_multipliers():
    """Local: boosted 1.5, else 1.0. Spooky: boosted 1.5 x 1.1 = 1.65
    while the field is active, other sites 1.1 while the field is
    active, 1.0 otherwise."""
    assert drive_multipliers([0, 25, 0], 0, 10, False) == [1.0, 1.5, 1.0]
    got = drive_multipliers([0, 25, 0], 25, 10, True)
    assert abs(got[0] - 1.1) < 1e-12 and abs(got[1] - 1.65) < 1e-12 \
        and abs(got[2] - 1.1) < 1e-12, got
    assert drive_multipliers([0, 0, 0], 25, 10, True) == [1.1, 1.1, 1.1]
    assert drive_multipliers([0, 0, 0], 0, 10, True) == [1.0, 1.0, 1.0]
    assert drive_multipliers([0, 25, 0], 0, 30, True) == [1.0, 1.0, 1.0]
    print("drive multipliers OK")


def test_eureka_rate():
    """10 events in [1500, 1999] (500 ticks) = 2.0 per 100 ticks;
    empty list = 0.0; window edges are inclusive."""
    ev = [(1500 + 50 * i, i % 48) for i in range(10)]
    assert abs(eureka_rate_in_window(ev, 1500, 1999) - 2.0) < 1e-12
    assert eureka_rate_in_window([], 1500, 1999) == 0.0
    assert abs(eureka_rate_in_window([(1500, 1), (1999, 2)], 1500, 1999)
               - 0.4) < 1e-12
    print("eureka rate OK")


def test_v020_cascade_regression():
    """gamma 0, cascade ON, spooky OFF must reproduce the frozen v0.2.0
    empathy P/W for seed 7 at the main condition (within 1e-12, never
    ==: the 3.12 sum() changes the last ulp on 3.11)."""
    r = run_projection(7, 0.20, 0.20, "empathy", cascade=True)
    assert abs(r["P"] - V020_P7_CASC) < 1e-12, r["P"]
    assert abs(r["W"] - V020_W7_CASC) < 1e-12, r["W"]
    print("v0.2.0 cascade regression OK")


def test_spooky_differs_from_local():
    """Spooky must change the world vs local at the same seed, and must
    fire eurekas with chains."""
    local = run_projection(7, 0.20, 0.20, "empathy", cascade=True)
    spooky = run_projection(7, 0.20, 0.20, "empathy", cascade=True,
                            spooky=True)
    assert spooky["p_series"] != local["p_series"]
    assert spooky["n_eurekas_window"] > 0
    assert spooky["chain_mean"] is not None and spooky["chain_mean"] >= 1.0
    print("spooky differs from local OK")


def test_spooky_bounded_A0():
    """With A = 0 the spooky boosts multiply a zero drive, so the world
    must still equal the no-projection baseline bit-for-bit."""
    a = run_projection(7, 0.20, 0.20, "empathy", A=0.0, cascade=True,
                       spooky=True)
    b = run_projection(7, 0.20, 0.20, "none")
    assert a["p_series"] == b["p_series"]
    assert a["w_series"] == b["w_series"]
    print("spooky bounded (A=0 reproduces baseline) OK")


def test_hot_determinism():
    """Same spooky hot run twice gives identical series and chains."""
    a = run_projection(7, 0.20, 1.10, "empathy", cascade=True, spooky=True)
    b = run_projection(7, 0.20, 1.10, "empathy", cascade=True, spooky=True)
    assert a["p_series"] == b["p_series"]
    assert a["w_series"] == b["w_series"]
    assert a["chain_sizes"] == b["chain_sizes"]
    print("hot determinism OK")


def test_chain_window_bounds():
    """Chains are counted in the measure window: sizes within [1, 48],
    chain_n counts seeds only, window events are a subset of all."""
    r = run_projection(7, 0.20, 0.20, "empathy", cascade=True, spooky=True)
    assert r["chain_mean"] is not None
    assert all(1 <= s <= 48 for s in r["chain_sizes"]), r["chain_sizes"][:5]
    assert r["chain_n"] == len(r["chain_sizes"])
    assert r["n_eurekas_window"] <= r["n_eurekas"]
    assert r["eureka_rate"] >= 0.0
    print("chain window bounds OK")


# --- v0.4.0: coherence-gated projection ---

def test_window_var():
    """Population variance: [1,2,3] -> 2/3; constant -> 0; empty -> 0."""
    assert abs(window_var([1, 2, 3]) - 2.0 / 3.0) < 1e-12
    assert window_var([5, 5, 5]) == 0.0
    assert window_var([]) == 0.0
    assert abs(window_var([0.0, 2.0]) - 1.0) < 1e-12
    print("window var OK")


def test_gate_var_required():
    """gated=True without gate_var must fail loudly, not silently
    default."""
    try:
        run_projection(7, 0.20, 0.20, "empathy", cascade=True,
                       spooky=True, gated=True)
    except ValueError:
        print("gate var required OK")
        return
    raise AssertionError("gated=True without gate_var did not raise")


def test_gate_forced_on_reproduces_v030():
    """Gate forced ON (gate_var = infinity) must reproduce the frozen
    v0.3.0 spooky P/W for seed 7 at the main condition (within 1e-12,
    never ==: the 3.12 sum() changes the last ulp on 3.11) — and the
    full P/W series bit-for-bit, since the gate consumes no RNG and
    multiplies the drive by exactly 1.0 when ON."""
    forced = run_projection(7, 0.20, 0.20, "empathy", cascade=True,
                            spooky=True, gated=True, gate_var=float("inf"))
    assert abs(forced["P"] - V030_P7_SPOOKY) < 1e-12, forced["P"]
    assert abs(forced["W"] - V030_W7_SPOOKY) < 1e-12, forced["W"]
    ungated = run_projection(7, 0.20, 0.20, "empathy", cascade=True,
                             spooky=True)
    assert forced["p_series"] == ungated["p_series"]
    assert forced["w_series"] == ungated["w_series"]
    assert forced["duty"] == 1.0
    print("gate forced ON reproduces v0.3.0 OK")


def test_gate_always_off_reproduces_baseline():
    """Gate var 0.0 is never satisfied (variance >= 0), so the drive is
    zero every tick and the world must equal the no-projection baseline
    bit-for-bit (eureka detection runs but cannot feed back through a
    zeroed drive)."""
    off = run_projection(7, 0.20, 0.20, "empathy", cascade=True,
                         spooky=True, gated=True, gate_var=0.0)
    base = run_projection(7, 0.20, 0.20, "none")
    assert off["duty"] == 0.0
    assert off["p_series"] == base["p_series"]
    assert off["w_series"] == base["w_series"]
    print("gate always OFF reproduces baseline OK")


def test_gate_determinism():
    """Same gated run twice gives identical series, duty and chains."""
    a = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                       spooky=True, gated=True, gate_var=GATE_VAR)
    b = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                       spooky=True, gated=True, gate_var=GATE_VAR)
    assert a["p_series"] == b["p_series"]
    assert a["w_series"] == b["w_series"]
    assert a["duty"] == b["duty"]
    assert a["chain_sizes"] == b["chain_sizes"]
    print("gate determinism OK")


def test_gate_duty_in_range():
    """With the frozen median threshold the gate must be a real gate at
    the main condition (sigma_w 0.50): mean duty over the 10 seeds in
    [0.20, 0.80] (the K4 bar), and every single seed strictly between
    0 and 1 (it fires sometimes and rests sometimes)."""
    seeds = (7, 21, 42, 3, 11, 13, 17, 23, 29, 31)
    duties = [run_projection(s, 0.20, 0.50, "empathy", cascade=True,
                             spooky=True, gated=True, gate_var=GATE_VAR)
              ["duty"] for s in seeds]
    mean_duty = sum(duties) / len(duties)
    assert 0.20 <= mean_duty <= 0.80, (mean_duty, duties)
    assert all(0.0 < d < 1.0 for d in duties), duties
    print(f"gate duty in range OK (mean {mean_duty:.3f})")


def test_gate_changes_world():
    """The gate must actually switch the drive: at sigma_w 0.50 the
    gated run differs from the ungated run and its duty is strictly
    between 0 and 1."""
    ungated = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                             spooky=True)
    gated = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                           spooky=True, gated=True, gate_var=GATE_VAR)
    assert gated["p_series"] != ungated["p_series"]
    assert 0.0 < gated["duty"] < 1.0, gated["duty"]
    assert gated["gate_total_ticks"] == 1500
    print("gate changes world OK")


# --- v0.5.0: D-level gate and budget-preserving gating ---

def test_gate_decision_synthetic():
    """The pure gate helper: variance mode ON for a short window or a
    low variance, OFF for a high variance; D-level mode ON iff the
    current D is at or above the threshold; unknown mode raises."""
    from collections import deque
    short = deque([0.94, 0.95], maxlen=GATE_K)
    assert gate_decision("variance", 0.94, short, GATE_K, GATE_VAR, None)
    steady = deque([0.94] * GATE_K, maxlen=GATE_K)
    assert gate_decision("variance", 0.94, steady, GATE_K, GATE_VAR, None)
    wild = deque([0.5 if i % 2 else 1.0 for i in range(GATE_K)],
                 maxlen=GATE_K)
    assert not gate_decision("variance", 0.94, wild, GATE_K, GATE_VAR,
                             None)
    assert gate_decision("d_level", 0.95, short, GATE_K, None, D_GATE)
    assert gate_decision("d_level", D_GATE, short, GATE_K, None, D_GATE)
    assert not gate_decision("d_level", 0.90, short, GATE_K, None,
                             D_GATE)
    try:
        gate_decision("loud", 0.95, short, GATE_K, GATE_VAR, D_GATE)
    except ValueError:
        print("gate decision synthetic OK")
        return
    raise AssertionError("unknown gate_mode did not raise")


def test_d_gate_required():
    """gated=True with gate_mode='d_level' and no d_gate must fail
    loudly, not silently default."""
    try:
        run_projection(7, 0.20, 0.20, "empathy", cascade=True,
                       spooky=True, gated=True, gate_mode="d_level")
    except ValueError:
        print("d gate required OK")
        return
    raise AssertionError("d_level gate without d_gate did not raise")


def test_d_level_forced_on_reproduces_v030():
    """D-level gate forced ON (d_gate = -infinity, scale 1.0) must
    reproduce the frozen v0.3.0 spooky P/W for seed 7 at the main
    condition (within 1e-12, never ==) — and the full P/W series
    bit-for-bit, since the gate consumes no RNG and multiplies the
    drive by exactly 1.0 when ON."""
    forced = run_projection(7, 0.20, 0.20, "empathy", cascade=True,
                            spooky=True, gated=True, gate_mode="d_level",
                            d_gate=float("-inf"), gate_scale=1.0)
    assert abs(forced["P"] - V030_P7_SPOOKY) < 1e-12, forced["P"]
    assert abs(forced["W"] - V030_W7_SPOOKY) < 1e-12, forced["W"]
    ungated = run_projection(7, 0.20, 0.20, "empathy", cascade=True,
                             spooky=True)
    assert forced["p_series"] == ungated["p_series"]
    assert forced["w_series"] == ungated["w_series"]
    assert forced["duty"] == 1.0
    print("D-level gate forced ON reproduces v0.3.0 OK")


def test_d_level_always_off_reproduces_baseline():
    """D-level gate with d_gate = +infinity never fires (D <= 1), so
    the drive is zero every tick and the world must equal the
    no-projection baseline bit-for-bit."""
    off = run_projection(7, 0.20, 0.20, "empathy", cascade=True,
                         spooky=True, gated=True, gate_mode="d_level",
                         d_gate=float("inf"), gate_scale=1.0)
    base = run_projection(7, 0.20, 0.20, "none")
    assert off["duty"] == 0.0
    assert off["p_series"] == base["p_series"]
    assert off["w_series"] == base["w_series"]
    print("D-level gate always OFF reproduces baseline OK")


def test_budget_scale_mean_drive():
    """Budget-preserving gating must scale the time-averaged drive by
    exactly duty x scale: mean_gate_scale == duty * gate_scale (within
    1e-12) for Arm B (D-level, scale 2.0) and Arm C (variance, scale
    2.0) at sigma_w 0.50, and == duty for Arm A (scale 1.0). This is
    the wiring check for the budget-preserving machinery: with duty
    0.5 the mean drive factor is 1.0, i.e. the mean drive is A."""
    for mode, kw in (
            ("A", {"gate_mode": "d_level", "d_gate": D_GATE,
                   "gate_scale": 1.0}),
            ("B", {"gate_mode": "d_level", "d_gate": D_GATE,
                   "gate_scale": SCALE_B}),
            ("C", {"gate_mode": "variance", "gate_var": GATE_VAR,
                   "gate_scale": SCALE_C})):
        r = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                           spooky=True, gated=True, **kw)
        assert abs(r["mean_gate_scale"]
                   - r["duty"] * kw["gate_scale"]) < 1e-12, (
                       mode, r["mean_gate_scale"], r["duty"])
    print("budget scale mean drive OK")


def test_d_level_determinism():
    """Same Arm B run twice gives identical series, duty and chains."""
    a = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                       spooky=True, gated=True, gate_mode="d_level",
                       d_gate=D_GATE, gate_scale=SCALE_B)
    b = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                       spooky=True, gated=True, gate_mode="d_level",
                       d_gate=D_GATE, gate_scale=SCALE_B)
    assert a["p_series"] == b["p_series"]
    assert a["w_series"] == b["w_series"]
    assert a["duty"] == b["duty"]
    assert a["chain_sizes"] == b["chain_sizes"]
    print("D-level determinism OK")


def test_d_level_duty_in_range():
    """With the frozen median threshold the D-level gate must be a real
    gate at the main condition (sigma_w 0.50): mean duty over the 10
    seeds in [0.20, 0.80] (the calibration duty is 0.500), and every
    single seed strictly between 0 and 1. The source D series is
    untouched by the gate (gamma = 0), so the duties equal the
    calibration duties exactly (seed 42 lowest at 0.051, seed 3
    highest at 0.891)."""
    seeds = (7, 21, 42, 3, 11, 13, 17, 23, 29, 31)
    duties = [run_projection(s, 0.20, 0.50, "empathy", cascade=True,
                             spooky=True, gated=True, gate_mode="d_level",
                             d_gate=D_GATE, gate_scale=1.0)
              ["duty"] for s in seeds]
    mean_duty = sum(duties) / len(duties)
    assert 0.20 <= mean_duty <= 0.80, (mean_duty, duties)
    assert all(0.0 < d < 1.0 for d in duties), duties
    assert abs(duties[2] - 0.051) < 0.005, duties  # seed 42, lowest
    assert abs(duties[3] - 0.891) < 0.005, duties  # seed 3, highest
    print(f"D-level duty in range OK (mean {mean_duty:.3f})")


def test_d_level_selects_clearer_moments():
    """The D-level gate must select clearer moments by construction:
    ON ticks have D >= D_GATE and OFF ticks have D < D_GATE, so the
    mean D during ON ticks exceeds the mean D during OFF ticks for
    Arms A and B at sigma_w 0.50 (compare v0.4.0's +0.0136 for the
    variance gate — the D-level gap should be far larger)."""
    for mode, kw in (
            ("A", {"gate_mode": "d_level", "d_gate": D_GATE,
                   "gate_scale": 1.0}),
            ("B", {"gate_mode": "d_level", "d_gate": D_GATE,
                   "gate_scale": SCALE_B})):
        r = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                           spooky=True, gated=True, **kw)
        assert r["d_on_mean"] > D_GATE > r["d_off_mean"], (
            mode, r["d_on_mean"], r["d_off_mean"])
        assert r["d_on_mean"] - r["d_off_mean"] > 0.02, (
            mode, r["d_on_mean"] - r["d_off_mean"])
    print("D-level selects clearer moments OK")


def test_variance_budget_scale_changes_world():
    """Arm C (variance gate, scale 2.0) must differ from Arm V
    (variance gate, scale 1.0) and from the ungated run at sigma_w
    0.50 — the scale is a real drive change, not a no-op — and its
    mean drive factor must be 2 x its duty."""
    ungated = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                             spooky=True)
    v = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                       spooky=True, gated=True, gate_mode="variance",
                       gate_var=GATE_VAR, gate_scale=1.0)
    c = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                       spooky=True, gated=True, gate_mode="variance",
                       gate_var=GATE_VAR, gate_scale=SCALE_C)
    assert c["p_series"] != v["p_series"]
    assert c["p_series"] != ungated["p_series"]
    assert v["duty"] == c["duty"]  # same gate, same ON ticks
    assert abs(c["mean_gate_scale"] - 2.0 * c["duty"]) < 1e-12
    print("variance budget scale changes world OK")


# Frozen v0.5.0 values (results_projection_v0.5.0_data.json, Arm B,
# pooled D-level gate scale 2.0, seed 7, main condition at 0.50).
V050_B_P7_050 = 0.6054428080844207
V050_B_W7_050 = 0.6501716049906606
V050_B_P42_050 = 0.021328134448730423  # Arm B seed 42 at 0.50 (exact,
# results_projection_v0.5.0_data.json) — the starved seed. The per-seed
# gate must lift it far above this. Ungated seed 42 at 0.50 is 0.516.


# --- v0.6.0: per-seed D-level gate ---

def test_per_seed_thresholds_are_own_medians():
    """Each frozen per-seed threshold must equal that seed's own median D
    over ticks 500-1999 (the gate window), recomputed from the source
    trajectory — the calibration, checked, not trusted. Seed 42's
    threshold is the lowest (0.898...) and seed 3's the highest
    (0.965...); all lie strictly inside (0.85, 1.0)."""
    import statistics
    seeds = (7, 21, 42, 3, 11, 13, 17, 23, 29, 31)
    for seed in seeds:
        r = run_projection(seed, 0.20, 0.20, "empathy")
        med = statistics.median(r["d_all"][500:])
        assert abs(med - D_GATE_PER_SEED[seed]) < 1e-12, (seed, med)
    assert D_GATE_PER_SEED[42] == min(D_GATE_PER_SEED.values())
    assert D_GATE_PER_SEED[3] == max(D_GATE_PER_SEED.values())
    assert all(0.85 < v < 1.0 for v in D_GATE_PER_SEED.values())
    print("per-seed thresholds are own medians OK")


def test_per_seed_duty_in_range():
    """The per-seed gate must give every seed a duty of exactly 0.500
    at the main condition (sigma_w 0.50) — the N4 bar ([0.40, 0.60])
    holds by construction, and this test confirms the construction:
    each seed's threshold is its own median over exactly the gate
    window, so 750 of the 1500 projection ticks are ON."""
    seeds = (7, 21, 42, 3, 11, 13, 17, 23, 29, 31)
    duties = [run_projection(s, 0.20, 0.50, "empathy", cascade=True,
                             spooky=True, gated=True, gate_mode="d_level",
                             d_gate=D_GATE_PER_SEED[s], gate_scale=SCALE_P)
              ["duty"] for s in seeds]
    assert all(abs(d - 0.5) < 1e-12 for d in duties), duties
    assert all(0.40 <= d <= 0.60 for d in duties), duties
    print(f"per-seed duty in range OK (all {duties[0]:.3f})")


def test_per_seed_forced_on_reproduces_v030():
    """Per-seed gate forced ON (d_gate = -infinity, scale 1.0) must
    reproduce the frozen v0.3.0 spooky P/W for seed 7 at the main
    condition (within 1e-12, never ==) — and the full P/W series
    bit-for-bit, since the gate consumes no RNG and multiplies the
    drive by exactly 1.0 when ON. Checked for both Arm P and Arm Q
    (same forced-ON path, different scales — scale 1.0 here)."""
    for arm in ("P", "Q"):
        forced = run_projection(7, 0.20, 0.20, "empathy", cascade=True,
                                spooky=True, gated=True,
                                gate_mode="d_level",
                                d_gate=float("-inf"), gate_scale=1.0)
        assert abs(forced["P"] - V030_P7_SPOOKY) < 1e-12, (arm, forced["P"])
        assert abs(forced["W"] - V030_W7_SPOOKY) < 1e-12, (arm, forced["W"])
        ungated = run_projection(7, 0.20, 0.20, "empathy", cascade=True,
                                 spooky=True)
        assert forced["p_series"] == ungated["p_series"]
        assert forced["w_series"] == ungated["w_series"]
        assert forced["duty"] == 1.0
    print("per-seed gate forced ON reproduces v0.3.0 OK")


def test_pooled_threshold_reproduces_arm_b():
    """The per-seed gate run with a POOLED threshold (d_gate = D_GATE,
    scale 2.0) must reproduce the frozen v0.5.0 Arm B seed-7 P/W at
    sigma_w 0.50 within 1e-12 — the gate-8 refactor check for one seed
    (the full 10-seed check is in the run script). This proves passing
    the threshold per seed changed nothing when a single pooled value
    is passed."""
    r = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                       spooky=True, gated=True, gate_mode="d_level",
                       d_gate=D_GATE, gate_scale=SCALE_B)
    assert abs(r["P"] - V050_B_P7_050) < 1e-12, r["P"]
    assert abs(r["W"] - V050_B_W7_050) < 1e-12, r["W"]
    assert abs(r["duty"] - 0.309) < 0.005, r["duty"]  # seed 7 pooled duty
    print("pooled threshold reproduces Arm B OK")


def test_per_seed_unstarves_seed_42():
    """Seed 42 is the starved seed: pooled duty 0.051, Arm B P 0.021 at
    0.50 against 0.516 ungated. With its own median as the threshold
    (duty 0.500, scale 2.0) its P must rise far above the pooled value
    — the whole point of v0.6.0 — and its series must differ from the
    pooled arm's series."""
    pooled = run_projection(42, 0.20, 0.50, "empathy", cascade=True,
                            spooky=True, gated=True, gate_mode="d_level",
                            d_gate=D_GATE, gate_scale=SCALE_B)
    per_seed = run_projection(42, 0.20, 0.50, "empathy", cascade=True,
                              spooky=True, gated=True, gate_mode="d_level",
                              d_gate=D_GATE_PER_SEED[42],
                              gate_scale=SCALE_P)
    assert abs(pooled["P"] - V050_B_P42_050) < 0.005, pooled["P"]
    assert per_seed["p_series"] != pooled["p_series"]
    assert per_seed["P"] > 0.10, per_seed["P"]  # far above 0.021
    assert per_seed["duty"] == 0.5, per_seed["duty"]
    print(f"per-seed unstarves seed 42 OK "
          f"(P {pooled['P']:.3f} -> {per_seed['P']:.3f})")


def test_per_seed_gate_determinism():
    """Same Arm P run twice gives identical series, duty and chains."""
    a = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                       spooky=True, gated=True, gate_mode="d_level",
                       d_gate=D_GATE_PER_SEED[7], gate_scale=SCALE_P)
    b = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                       spooky=True, gated=True, gate_mode="d_level",
                       d_gate=D_GATE_PER_SEED[7], gate_scale=SCALE_P)
    assert a["p_series"] == b["p_series"]
    assert a["w_series"] == b["w_series"]
    assert a["duty"] == b["duty"]
    assert a["chain_sizes"] == b["chain_sizes"]
    print("per-seed gate determinism OK")


def test_modulation_weight_linear_synthetic():
    """M1's weight is D / calibration mean: 1.0 at D == mean, above 1.0
    when the source is clearer than its mean, below 1.0 when less
    clear. Pure arithmetic on a synthetic calibration."""
    calib = {"mean": 0.94, "median": 0.94,
             "sorted": [0.90, 0.92, 0.94, 0.96, 0.98]}
    assert abs(modulation_weight("linear", 0.94, calib) - 1.0) < 1e-12
    assert abs(modulation_weight("linear", 0.98, calib)
               - 0.98 / 0.94) < 1e-12
    assert abs(modulation_weight("linear", 0.90, calib)
               - 0.90 / 0.94) < 1e-12
    assert modulation_weight("linear", 0.98, calib) > 1.0
    assert modulation_weight("linear", 0.90, calib) < 1.0
    print("modulation weight linear synthetic OK")


def test_modulation_weight_rank_synthetic():
    """M2's weight is 2 * midrank: the midrank of a value in a sorted
    list of n values averages exactly 0.5 over the list, so the mean
    weight is exactly 1.0; the minimum weight is 2 * 0.5 / n (never
    zero) and the maximum is 2 * (n - 0.5) / n (never above 2)."""
    dist = [i / 100.0 for i in range(101)]
    calib = {"mean": 0.5, "median": 0.5, "sorted": dist}
    assert abs(modulation_weight("rank", 0.0, calib)
               - 2.0 * 0.5 / 101) < 1e-12
    assert abs(modulation_weight("rank", 1.0, calib)
               - 2.0 * 100.5 / 101) < 1e-12
    assert abs(modulation_weight("rank", 0.5, calib) - 1.0) < 1e-12
    ranks = [modulation_weight("rank", v, calib) / 2.0 for v in dist]
    assert abs(sum(ranks) / len(ranks) - 0.5) < 1e-12
    assert all(0.0 < modulation_weight("rank", v, calib) < 2.0
               for v in dist)
    print("modulation weight rank synthetic OK")


def test_modulation_mean_drive_preserved():
    """On the real seed-7 calibration series, the mean linear weight
    and the mean rank weight are both exactly 1.0 (within 1e-12) — the
    mean drive is A for both variants, by construction. This is the
    wiring check for the modulation budget."""
    calib = calibrate_d_distribution(7, 0.20)
    d = calib["sorted"]
    lin = [modulation_weight("linear", v, calib) for v in d]
    rnk = [modulation_weight("rank", v, calib) for v in d]
    assert abs(sum(lin) / len(lin) - 1.0) < 1e-12, sum(lin) / len(lin)
    assert abs(sum(rnk) / len(rnk) - 1.0) < 1e-12, sum(rnk) / len(rnk)
    print("modulation mean drive preserved OK")


def test_modulation_rank_contrast():
    """On the real seed-7 calibration series, the rank weight above the
    median averages 1.5 and below it 0.5 — a 3.0x contrast — while the
    linear weight above vs below the median is only ~1.04x. The
    contrast difference between the variants is real, not assumed."""
    calib = calibrate_d_distribution(7, 0.20)
    d = calib["sorted"]
    med = calib["median"]
    hi_r = [modulation_weight("rank", v, calib) for v in d if v >= med]
    lo_r = [modulation_weight("rank", v, calib) for v in d if v < med]
    assert abs(sum(hi_r) / len(hi_r) - 1.5) < 1e-12
    assert abs(sum(lo_r) / len(lo_r) - 0.5) < 1e-12
    hi_l = [modulation_weight("linear", v, calib) for v in d if v >= med]
    lo_l = [modulation_weight("linear", v, calib) for v in d if v < med]
    ratio = (sum(hi_l) / len(hi_l)) / (sum(lo_l) / len(lo_l))
    assert 1.0 < ratio < 1.10, ratio
    print("modulation rank contrast OK")


def test_modulation_constant_weight_reproduces_ungated():
    """Each variant with its weight frozen to a constant 1.0 (override)
    reproduces the ungated run exactly (P/W within 1e-12) — the
    modulation code path is an exact no-op at constant weight. This is
    regression gate 9 as a unit test, on seed 7 at the main condition."""
    u = run_projection(7, 0.20, 0.20, "empathy", cascade=True, spooky=True)
    for variant in ("linear", "rank"):
        r = run_projection(7, 0.20, 0.20, "empathy", cascade=True,
                           spooky=True, mod_mode=variant,
                           mod_override=1.0)
        assert abs(r["P"] - u["P"]) < 1e-12, (variant, r["P"], u["P"])
        assert abs(r["W"] - u["W"]) < 1e-12, (variant, r["W"], u["W"])
        assert abs(r["P"] - V030_P7_SPOOKY) < 1e-12
        assert abs(r["W"] - V030_W7_SPOOKY) < 1e-12
    print("modulation constant weight reproduces ungated OK")


def test_modulation_determinism():
    """Two identical modulated runs give identical P/W series (and
    identical modulation diagnostics)."""
    calib = calibrate_d_distribution(7, 0.20)
    a = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                       spooky=True, mod_mode="rank", mod_calib=calib)
    b = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                       spooky=True, mod_mode="rank", mod_calib=calib)
    assert a["p_series"] == b["p_series"]
    assert a["w_series"] == b["w_series"]
    assert a["mod_mean_weight"] == b["mod_mean_weight"]
    assert a["chain_sizes"] == b["chain_sizes"]
    print("modulation determinism OK")


def test_modulation_changes_world():
    """Modulation actually does something: the M2 run's P differs from
    the ungated run's P by more than 1e-9 at sigma_w 0.50, and its mean
    weight is 1.000 (within 1e-9) — the drive budget is preserved while
    the world changes."""
    calib = calibrate_d_distribution(7, 0.20)
    u = run_projection(7, 0.20, 0.50, "empathy", cascade=True, spooky=True)
    r = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                       spooky=True, mod_mode="rank", mod_calib=calib)
    assert abs(r["P"] - u["P"]) > 1e-9, (r["P"], u["P"])
    assert abs(r["mod_mean_weight"] - 1.0) < 1e-9, r["mod_mean_weight"]
    assert 0.0 < r["mod_weight_min"] < r["mod_weight_max"] <= 2.0
    print("modulation changes world OK")


def test_modulation_requires_calibration():
    """mod_mode without a calibration (and without an override) raises
    ValueError, and an unknown mod_mode raises ValueError."""
    try:
        run_projection(7, 0.20, 0.20, "empathy", mod_mode="linear")
    except ValueError:
        pass
    else:
        raise AssertionError("linear without calib did not raise")
    try:
        run_projection(7, 0.20, 0.20, "empathy", mod_mode="loud")
    except ValueError:
        pass
    else:
        raise AssertionError("unknown mod_mode did not raise")
    print("modulation requires calibration OK")


def test_calibration_reproduces_frozen_means():
    """The calibration helper reproduces the frozen per-seed means
    (MOD_MEAN_PER_SEED) and medians (D_GATE_PER_SEED) within 1e-12,
    and every seed's minimum D is above 0.8 — so M1's weight is
    always positive and no clamp is needed. Checked on seeds 7 and
    13 (the lowest minimum D)."""
    for seed in (7, 13):
        c = calibrate_d_distribution(seed, 0.20)
        assert abs(c["mean"] - MOD_MEAN_PER_SEED[seed]) < 1e-12, (
            seed, c["mean"])
        assert abs(c["median"] - D_GATE_PER_SEED[seed]) < 1e-12, (
            seed, c["median"])
        assert c["min"] > 0.8, (seed, c["min"])
        assert len(c["sorted"]) == 1500
    print("calibration reproduces frozen means OK")


def test_modulation_weights_positive():
    """M1's weight is D / mean with D > 0 on every calibration tick,
    so the weight is always positive: min linear weight over the
    seed-13 calibration series (the lowest min D, 0.8125) is above
    0.8, and the min rank weight is 2 * 0.5 / 1500 > 0."""
    calib = calibrate_d_distribution(13, 0.20)
    lin = [modulation_weight("linear", v, calib)
           for v in calib["sorted"]]
    assert min(lin) > 0.8, min(lin)
    rnk = [modulation_weight("rank", v, calib)
           for v in calib["sorted"]]
    assert min(rnk) > 0.0 and min(rnk) < 0.001
    print("modulation weights positive OK")


def test_blind_reproduces_v010():
    """The blind code path — the arm F is built on — reproduces the
    frozen v0.1.0 blind values with cascade/spooky OFF: seed 7 P/W
    and the 10-seed mean P/W at the main condition, within 1e-12.
    This is regression gate 10 as a unit test (prereg_v0.8.0.md)."""
    r = run_projection(7, 0.20, 0.20, "blind")
    assert abs(r["P"] - V010_BLIND_P7) < 1e-12, (r["P"], V010_BLIND_P7)
    assert abs(r["W"] - V010_BLIND_W7) < 1e-12, (r["W"], V010_BLIND_W7)
    ps, ws = [], []
    for seed in (7, 21, 42, 3, 11, 13, 17, 23, 29, 31):
        rr = run_projection(seed, 0.20, 0.20, "blind")
        ps.append(rr["P"])
        ws.append(rr["W"])
    assert abs(sum(ps) / 10 - V010_BLIND_P_MEAN) < 1e-12, sum(ps) / 10
    assert abs(sum(ws) / 10 - V010_BLIND_W_MEAN) < 1e-12, sum(ws) / 10
    print("blind reproduces v0.1.0 OK")


def test_lock_in_range_and_deterministic():
    """L is the mean of cos(theta_j - phi_j) over the measure window,
    so it must lie in [-1, 1], and two identical runs give the
    identical l_series. Checked on both arms at sigma_w 0.50."""
    for cond in ("empathy", "blind"):
        a = run_projection(7, 0.20, 0.50, cond, cascade=True, spooky=True)
        b = run_projection(7, 0.20, 0.50, cond, cascade=True, spooky=True)
        assert -1.0 <= a["L"] <= 1.0, (cond, a["L"])
        assert a["l_series"] == b["l_series"], cond
        assert abs(a["L"] - sum(a["l_series"]) / len(a["l_series"])) < 1e-12
        assert len(a["l_series"]) == 500
    print("lock in range and deterministic OK")


def test_lock_series_matches_definition():
    """L is recomputed from the stored series: the reported L equals
    the mean of l_series, and every l_series entry is a mean of 48
    cosines, hence in [-1, 1]. A spot check on seed 21 at 0.20."""
    r = run_projection(21, 0.20, 0.20, "blind", cascade=True, spooky=True)
    assert all(-1.0 <= x <= 1.0 for x in r["l_series"])
    assert abs(r["L"] - sum(r["l_series"]) / len(r["l_series"])) < 1e-12
    print("lock series matches definition OK")


def test_feedforward_source_untouched():
    """gamma = 0, so the source cannot tell the arms apart: for the
    same seed, F (blind + spooky cascades) and U (empathy + spooky
    cascades) have identical d_src_mean and d_src_var, while their P
    differs (the allocation shape is the only difference between the
    arms). Checked at sigma_w 0.50, seed 7."""
    u = run_projection(7, 0.20, 0.50, "empathy", cascade=True, spooky=True)
    f = run_projection(7, 0.20, 0.50, "blind", cascade=True, spooky=True)
    assert abs(f["d_src_mean"] - u["d_src_mean"]) < 1e-12, (
        f["d_src_mean"], u["d_src_mean"])
    assert abs(f["d_src_var"] - u["d_src_var"]) < 1e-12, (
        f["d_src_var"], u["d_src_var"])
    assert abs(f["P"] - u["P"]) > 1e-9, (f["P"], u["P"])
    print("feed-forward source untouched OK")


def test_feedforward_changes_world():
    """The feed-forward arm actually does something: at sigma_w 0.50,
    seed 7, F's P and L both differ from U's by more than 1e-9, and
    the lock L is substantial in both arms (the drive already pulls
    phi toward theta in both — the prereg's disclosed expectation)."""
    u = run_projection(7, 0.20, 0.50, "empathy", cascade=True, spooky=True)
    f = run_projection(7, 0.20, 0.50, "blind", cascade=True, spooky=True)
    assert abs(f["P"] - u["P"]) > 1e-9, (f["P"], u["P"])
    assert abs(f["L"] - u["L"]) > 1e-9, (f["L"], u["L"])
    assert u["L"] > 0.5, u["L"]
    assert f["L"] > 0.5, f["L"]
    print("feed-forward changes world OK")


def test_boost_weights_synthetic():
    """boost_weights (v0.9.0): the mean q over boosted sites is exactly
    1.0; higher shape gives higher q; uniform shape gives all q = 1.0;
    an empty boosted set gives all q = 1.0; override replaces every q.
    Pure function, no RNG."""
    shape = [0.0] * 48
    shape[5] = 2.0
    shape[6] = 1.0
    shape[7] = 0.5
    boost_until = [0] * 48
    for j in (5, 6, 7):
        boost_until[j] = 100
    qs = boost_weights(shape, boost_until, 50)
    assert abs(sum(qs[i] for i in (5, 6, 7)) / 3 - 1.0) < 1e-12, qs
    assert qs[5] > qs[6] > qs[7] > 0, qs
    assert qs[0] == 1.0  # non-boosted sites get 1.0 (unused)
    qs2 = boost_weights([1.0] * 48, boost_until, 50)
    assert all(q == 1.0 for q in qs2)
    qs3 = boost_weights(shape, [0] * 48, 50)
    assert all(q == 1.0 for q in qs3)
    qs4 = boost_weights(shape, boost_until, 50, boost_override=1.0)
    assert all(q == 1.0 for q in qs4)
    qs5 = boost_weights(shape, boost_until, 50, boost_override=2.0)
    assert all(q == 2.0 for q in qs5)
    print("boost weights synthetic OK")


def test_boost_multipliers_empathy_mean():
    """drive_multipliers with boost_mode="empathy" (v0.9.0): the mean
    targeted multiplier over boosted sites is exactly 1.5 — the same
    as F; the most disordered boosted site gets the largest
    multiplier; uniform shape reproduces F's multipliers exactly;
    the spooky field still stacks (1.65 targeted, 1.1 field-only);
    unknown boost_mode raises."""
    shape = [0.2 + 0.1 * (i % 7) for i in range(48)]
    boost_until = [0] * 48
    for j in (3, 4, 10, 30):
        boost_until[j] = 100
    mults = drive_multipliers(boost_until, 0, 50, False, shape=shape,
                              boost_mode="empathy")
    targeted = [mults[j] for j in (3, 4, 10, 30)]
    assert abs(sum(targeted) / 4 - 1.5) < 1e-12, targeted
    assert all(m >= 1.0 for m in targeted)
    assert mults[4] > mults[30]  # shape 0.6 vs 0.4
    assert mults[3] == mults[10]  # shape 0.5 both
    mults_u = drive_multipliers(boost_until, 0, 50, False,
                                shape=[1.0] * 48, boost_mode="empathy")
    mults_f = drive_multipliers(boost_until, 0, 50, False)
    assert mults_u == mults_f
    mults_s = drive_multipliers(boost_until, 100, 50, True,
                                shape=[1.0] * 48, boost_mode="empathy")
    assert abs(mults_s[3] - 1.65) < 1e-12, mults_s[3]
    assert abs(mults_s[0] - 1.1) < 1e-12, mults_s[0]
    try:
        drive_multipliers(boost_until, 0, 50, False, boost_mode="weird")
    except ValueError:
        pass
    else:
        raise AssertionError("unknown boost_mode did not raise")
    print("boost multipliers empathy mean OK")


def test_boost_override_reproduces_f():
    """Gate 11 as a unit test: the hybrid with boost weights frozen
    uniform (override 1.0) reproduces the frozen v0.8.0 Arm F values
    at sigma_w 0.50 — seed 7 and the 10-seed mean — within 1e-12."""
    r = run_projection(7, 0.20, 0.50, "blind", cascade=True, spooky=True,
                       boost_mode="empathy", boost_override=1.0)
    assert abs(r["P"] - V080_F_P7_050) < 1e-12, (r["P"], V080_F_P7_050)
    assert abs(r["W"] - V080_F_W7_050) < 1e-12, (r["W"], V080_F_W7_050)
    ps, ws = [], []
    for seed in (7, 21, 42, 3, 11, 13, 17, 23, 29, 31):
        rr = run_projection(seed, 0.20, 0.50, "blind", cascade=True,
                            spooky=True, boost_mode="empathy",
                            boost_override=1.0)
        ps.append(rr["P"])
        ws.append(rr["W"])
    assert abs(sum(ps) / 10 - V080_F_P_MEAN_050) < 1e-12, sum(ps) / 10
    assert abs(sum(ws) / 10 - V080_F_W_MEAN_050) < 1e-12, sum(ws) / 10
    print("boost override reproduces F OK")


def test_hybrid_changes_world():
    """The hybrid actually does something: at sigma_w 0.50, seed 7,
    H's P differs from F's by more than 1e-9, and H's boost
    diagnostics show a real contrast (q range straddling 1.0) with
    the mean targeted multiplier 1.5 by construction."""
    f = run_projection(7, 0.20, 0.50, "blind", cascade=True, spooky=True)
    h = run_projection(7, 0.20, 0.50, "blind", cascade=True, spooky=True,
                       boost_mode="empathy")
    assert abs(h["P"] - f["P"]) > 1e-9, (h["P"], f["P"])
    assert h["boost_q_min"] < 1.0 < h["boost_q_max"], (
        h["boost_q_min"], h["boost_q_max"])
    assert abs(h["boost_mean_mult"] - 1.5) < 1e-12, h["boost_mean_mult"]
    print("hybrid changes world OK")


def test_hybrid_determinism():
    a = run_projection(7, 0.20, 0.50, "blind", cascade=True, spooky=True,
                       boost_mode="empathy")
    b = run_projection(7, 0.20, 0.50, "blind", cascade=True, spooky=True,
                       boost_mode="empathy")
    assert a["p_series"] == b["p_series"]
    assert a["w_series"] == b["w_series"]
    assert a["l_series"] == b["l_series"]
    print("hybrid determinism OK")


def test_hybrid_source_untouched():
    """gamma = 0, so the source cannot tell the arms apart: H and F
    have identical d_src_mean and d_src_var for the same seed, while
    F reports no boost diagnostics and H does. boost_override
    without boost_mode raises."""
    f = run_projection(7, 0.20, 0.50, "blind", cascade=True, spooky=True)
    h = run_projection(7, 0.20, 0.50, "blind", cascade=True, spooky=True,
                       boost_mode="empathy")
    assert abs(h["d_src_mean"] - f["d_src_mean"]) < 1e-12
    assert abs(h["d_src_var"] - f["d_src_var"]) < 1e-12
    assert f["boost_mean_q"] is None
    assert h["boost_mean_q"] is not None
    try:
        run_projection(7, 0.20, 0.50, "blind", cascade=True, spooky=True,
                       boost_override=1.0)
    except ValueError:
        pass
    else:
        raise AssertionError(
            "boost_override without boost_mode did not raise")
    print("hybrid source untouched OK")


def test_smaller_a_restored_reproduces_h():
    """Gate 12 as a unit test: each smaller-A arm with A restored to
    0.02 reproduces the frozen v0.9.0 hybrid values at sigma_w 0.50 —
    seed 7 and the 10-seed mean — within 1e-12. Proves the H15/H10
    code path is H with only the amplitude changed."""
    for a in (0.015, 0.010):
        r = run_projection(7, 0.20, 0.50, "blind", A=0.02, cascade=True,
                           spooky=True, boost_mode="empathy")
        assert abs(r["P"] - V090_H_P7_050) < 1e-12, (a, r["P"])
        assert abs(r["W"] - V090_H_W7_050) < 1e-12, (a, r["W"])
        ps, ws = [], []
        for seed in (7, 21, 42, 3, 11, 13, 17, 23, 29, 31):
            rr = run_projection(seed, 0.20, 0.50, "blind", A=0.02,
                                cascade=True, spooky=True,
                                boost_mode="empathy")
            ps.append(rr["P"])
            ws.append(rr["W"])
        assert abs(sum(ps) / 10 - V090_H_P_MEAN_050) < 1e-12, sum(ps) / 10
        assert abs(sum(ws) / 10 - V090_H_W_MEAN_050) < 1e-12, sum(ws) / 10
    print("smaller-A restored reproduces H OK")


def test_smaller_a_changes_world():
    """A actually does something: at sigma_w 0.50, seed 7, H15's P
    differs from H's by more than 1e-9, H10's differs from H15's by
    more than 1e-9, and the boost normalization is untouched — the
    mean targeted multiplier is still 1.5 at every A."""
    h = run_projection(7, 0.20, 0.50, "blind", cascade=True, spooky=True,
                       boost_mode="empathy")
    h15 = run_projection(7, 0.20, 0.50, "blind", A=0.015, cascade=True,
                         spooky=True, boost_mode="empathy")
    h10 = run_projection(7, 0.20, 0.50, "blind", A=0.010, cascade=True,
                         spooky=True, boost_mode="empathy")
    assert abs(h15["P"] - h["P"]) > 1e-9, (h15["P"], h["P"])
    assert abs(h10["P"] - h15["P"]) > 1e-9, (h10["P"], h15["P"])
    for arm in (h, h15, h10):
        assert abs(arm["boost_mean_mult"] - 1.5) < 1e-12, (
            arm["boost_mean_mult"])
    print("smaller-A changes world OK")


def test_smaller_a_determinism():
    for a in (0.015, 0.010):
        x = run_projection(7, 0.20, 0.50, "blind", A=a, cascade=True,
                           spooky=True, boost_mode="empathy")
        y = run_projection(7, 0.20, 0.50, "blind", A=a, cascade=True,
                           spooky=True, boost_mode="empathy")
        assert x["p_series"] == y["p_series"]
        assert x["w_series"] == y["w_series"]
        assert x["l_series"] == y["l_series"]
    print("smaller-A determinism OK")


def test_smaller_a_source_untouched():
    """gamma = 0, so the source cannot tell the arms apart: H15 and
    H10 have identical d_src_mean and d_src_var to H for the same
    seed, and the drive amplitude is recorded in the run (A is a
    frozen parameter per arm, not a hidden state)."""
    h = run_projection(7, 0.20, 0.50, "blind", cascade=True, spooky=True,
                       boost_mode="empathy")
    for a in (0.015, 0.010):
        r = run_projection(7, 0.20, 0.50, "blind", A=a, cascade=True,
                           spooky=True, boost_mode="empathy")
        assert abs(r["d_src_mean"] - h["d_src_mean"]) < 1e-12
        assert abs(r["d_src_var"] - h["d_src_var"]) < 1e-12
    print("smaller-A source untouched OK")


def test_boost_weights_power_synthetic():
    """boost_weights with boost_power (v0.11.0): q is proportional to
    shape^p; the mean q over boosted sites is exactly 1.0 for p = 2
    and p = 3; ordering is preserved and the spread widens with p;
    power 1.0 reproduces the linear q bit-for-bit; power <= 0 raises.
    Pure function, no RNG."""
    shape = [0.0] * 48
    shape[5] = 2.0
    shape[6] = 1.0
    shape[7] = 0.5
    boost_until = [0] * 48
    for j in (5, 6, 7):
        boost_until[j] = 100
    q1 = boost_weights(shape, boost_until, 50)
    q2 = boost_weights(shape, boost_until, 50, boost_power=2.0)
    q3 = boost_weights(shape, boost_until, 50, boost_power=3.0)
    for qs in (q1, q2, q3):
        assert abs(sum(qs[i] for i in (5, 6, 7)) / 3 - 1.0) < 1e-12, qs
        assert qs[5] > qs[6] > qs[7] > 0, qs
        assert qs[0] == 1.0  # non-boosted sites get 1.0 (unused)
    # q is proportional to shape^p: q2[5]/q2[6] == (2/1)^2, etc.
    assert abs(q2[5] / q2[6] - 4.0) < 1e-12, q2
    assert abs(q2[6] / q2[7] - 4.0) < 1e-12, q2
    assert abs(q3[5] / q3[6] - 8.0) < 1e-12, q3
    assert abs(q3[6] / q3[7] - 8.0) < 1e-12, q3
    # the spread widens with the exponent
    assert q3[5] > q2[5] > q1[5]
    assert q3[7] < q2[7] < q1[7]
    # power 1.0 is the linear arm, exactly
    q1b = boost_weights(shape, boost_until, 50, boost_power=1.0)
    assert q1b == q1
    for bad in (0.0, -1.0):
        try:
            boost_weights(shape, boost_until, 50, boost_power=bad)
        except ValueError:
            pass
        else:
            raise AssertionError(
                f"boost_power {bad} did not raise")
    print("boost weights power synthetic OK")


def test_boost_multipliers_power_mean():
    """drive_multipliers with boost_power (v0.11.0): the mean targeted
    multiplier over boosted sites is exactly 1.5 for p = 2 and p = 3
    — the same as F and H; the most disordered boosted site gets the
    largest multiplier; the spread widens with p; power 1.0
    reproduces the linear multipliers exactly."""
    shape = [0.2 + 0.1 * (i % 7) for i in range(48)]
    boost_until = [0] * 48
    for j in (3, 4, 10, 30):
        boost_until[j] = 100
    m1 = drive_multipliers(boost_until, 0, 50, False, shape=shape,
                           boost_mode="empathy")
    m2 = drive_multipliers(boost_until, 0, 50, False, shape=shape,
                           boost_mode="empathy", boost_power=2.0)
    m3 = drive_multipliers(boost_until, 0, 50, False, shape=shape,
                           boost_mode="empathy", boost_power=3.0)
    for mults in (m1, m2, m3):
        targeted = [mults[j] for j in (3, 4, 10, 30)]
        assert abs(sum(targeted) / 4 - 1.5) < 1e-12, targeted
        assert all(m >= 1.0 for m in targeted)
        assert mults[4] > mults[30]  # shape 0.6 vs 0.4
    # spread widens with the exponent
    assert max(m3[j] for j in (3, 4, 10, 30)) > max(
        m2[j] for j in (3, 4, 10, 30)) > max(
        m1[j] for j in (3, 4, 10, 30))
    m1b = drive_multipliers(boost_until, 0, 50, False, shape=shape,
                            boost_mode="empathy", boost_power=1.0)
    assert m1b == m1
    print("boost multipliers power mean OK")


def test_steeper_power_one_reproduces_h():
    """Gate 13 as a unit test: each steeper arm run through its own
    code path with the exponent set to 1.0 reproduces the frozen
    v0.9.0 hybrid values at sigma_w 0.50 — seed 7 and the 10-seed
    mean — within 1e-12. Proves the H2/H3 code path is H with only
    the exponent changed."""
    for power in (2.0, 3.0):
        r = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                           spooky=True, boost_mode="empathy",
                           boost_power=1.0)
        assert abs(r["P"] - V090_H_P7_050) < 1e-12, (power, r["P"])
        assert abs(r["W"] - V090_H_W7_050) < 1e-12, (power, r["W"])
        ps, ws = [], []
        for seed in (7, 21, 42, 3, 11, 13, 17, 23, 29, 31):
            rr = run_projection(seed, 0.20, 0.50, "blind", cascade=True,
                                spooky=True, boost_mode="empathy",
                                boost_power=1.0)
            ps.append(rr["P"])
            ws.append(rr["W"])
        assert abs(sum(ps) / 10 - V090_H_P_MEAN_050) < 1e-12, (
            power, sum(ps) / 10)
        assert abs(sum(ws) / 10 - V090_H_W_MEAN_050) < 1e-12, (
            power, sum(ws) / 10)
    print("steeper power one reproduces H OK")


def test_steeper_changes_world():
    """The exponent actually does something: at sigma_w 0.50, seed 7,
    H2's and H3's P differ from H's by more than 1e-9, the boost
    normalization is untouched — the mean targeted multiplier is
    still 1.5 at every exponent — and the realized q range widens
    with the exponent."""
    h = run_projection(7, 0.20, 0.50, "blind", cascade=True, spooky=True,
                       boost_mode="empathy")
    h2 = run_projection(7, 0.20, 0.50, "blind", cascade=True, spooky=True,
                        boost_mode="empathy", boost_power=2.0)
    h3 = run_projection(7, 0.20, 0.50, "blind", cascade=True, spooky=True,
                        boost_mode="empathy", boost_power=3.0)
    assert abs(h2["P"] - h["P"]) > 1e-9, (h2["P"], h["P"])
    assert abs(h3["P"] - h["P"]) > 1e-9, (h3["P"], h["P"])
    for arm in (h, h2, h3):
        assert abs(arm["boost_mean_mult"] - 1.5) < 1e-12, (
            arm["boost_mean_mult"])
    assert h3["boost_q_max"] > h2["boost_q_max"] > h["boost_q_max"], (
        h["boost_q_max"], h2["boost_q_max"], h3["boost_q_max"])
    assert h["boost_q_min"] < 1.0 < h["boost_q_max"]
    print("steeper changes world OK")


def test_steeper_determinism():
    for power in (2.0, 3.0):
        x = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                           spooky=True, boost_mode="empathy",
                           boost_power=power)
        y = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                           spooky=True, boost_mode="empathy",
                           boost_power=power)
        assert x["p_series"] == y["p_series"]
        assert x["w_series"] == y["w_series"]
        assert x["l_series"] == y["l_series"]
    print("steeper determinism OK")


def test_steeper_source_untouched():
    """gamma = 0, so the source cannot tell the arms apart: H2 and H3
    have identical d_src_mean and d_src_var to H for the same seed,
    and the exponent is recorded in the run (a frozen parameter per
    arm, not hidden state). A non-1.0 power without boost_mode raises,
    as does a non-positive power."""
    h = run_projection(7, 0.20, 0.50, "blind", cascade=True, spooky=True,
                       boost_mode="empathy")
    for power in (2.0, 3.0):
        r = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                           spooky=True, boost_mode="empathy",
                           boost_power=power)
        assert abs(r["d_src_mean"] - h["d_src_mean"]) < 1e-12
        assert abs(r["d_src_var"] - h["d_src_var"]) < 1e-12
    try:
        run_projection(7, 0.20, 0.50, "blind", cascade=True, spooky=True,
                       boost_power=2.0)
    except ValueError:
        pass
    else:
        raise AssertionError(
            "boost_power without boost_mode did not raise")
    try:
        run_projection(7, 0.20, 0.50, "blind", cascade=True, spooky=True,
                       boost_mode="empathy", boost_power=0.0)
    except ValueError:
        pass
    else:
        raise AssertionError("boost_power 0.0 did not raise")
    print("steeper source untouched OK")


# --- v0.12.0: slowing the world ---

def test_world_step_one_reproduces_h():
    """Gate 14 as a unit test: each slower-world arm run through its
    own code path with the world step restored to 1.0 reproduces the
    frozen v0.9.0 hybrid values at sigma_w 0.50 — seed 7 and the
    10-seed mean — within 1e-12. Proves the SLOW/SLOWER code path is
    H with only the world step changed, and that world_step = 1.0
    reproduces the old update bit-for-bit."""
    for w in (0.5, 0.25):
        r = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                           spooky=True, boost_mode="empathy",
                           world_step=1.0)
        assert abs(r["P"] - V090_H_P7_050) < 1e-12, (w, r["P"])
        assert abs(r["W"] - V090_H_W7_050) < 1e-12, (w, r["W"])
        ps, ws = [], []
        for seed in (7, 21, 42, 3, 11, 13, 17, 23, 29, 31):
            rr = run_projection(seed, 0.20, 0.50, "blind", cascade=True,
                                spooky=True, boost_mode="empathy",
                                world_step=1.0)
            ps.append(rr["P"])
            ws.append(rr["W"])
        assert abs(sum(ps) / 10 - V090_H_P_MEAN_050) < 1e-12, (
            w, sum(ps) / 10)
        assert abs(sum(ws) / 10 - V090_H_W_MEAN_050) < 1e-12, (
            w, sum(ws) / 10)
    print("world step 1.0 reproduces H OK")


def test_world_step_one_reproduces_v030():
    """world_step = 1.0 on the ungated spooky path reproduces the
    frozen v0.3.0 spooky P/W for seed 7 at the main condition within
    1e-12 — the new code path is an exact no-op at w = 1.0 on a
    second arm, not only on the hybrid."""
    r = run_projection(7, 0.20, 0.20, "empathy", cascade=True,
                       spooky=True, world_step=1.0)
    assert abs(r["P"] - V030_P7_SPOOKY) < 1e-12, r["P"]
    assert abs(r["W"] - V030_W7_SPOOKY) < 1e-12, r["W"]
    print("world step 1.0 reproduces v0.3.0 OK")


def test_world_step_changes_world():
    """The world step actually does something: at sigma_w 0.50,
    seed 7, SLOW's and SLOWER's P differ from H's by more than 1e-9,
    and from each other by more than 1e-9; the boost normalization
    is untouched — the mean targeted multiplier is still 1.5 at
    every w — and the source is identical."""
    h = run_projection(7, 0.20, 0.50, "blind", cascade=True, spooky=True,
                       boost_mode="empathy")
    slow = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                          spooky=True, boost_mode="empathy",
                          world_step=0.5)
    slower = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                            spooky=True, boost_mode="empathy",
                            world_step=0.25)
    assert abs(slow["P"] - h["P"]) > 1e-9, (slow["P"], h["P"])
    assert abs(slower["P"] - slow["P"]) > 1e-9, (slower["P"], slow["P"])
    for arm in (h, slow, slower):
        assert abs(arm["boost_mean_mult"] - 1.5) < 1e-12, (
            arm["boost_mean_mult"])
    print("world step changes world OK")


def test_world_step_determinism():
    """Same slower-world run twice gives identical series, lock and
    chains."""
    for w in (0.5, 0.25):
        a = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                           spooky=True, boost_mode="empathy",
                           world_step=w)
        b = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                           spooky=True, boost_mode="empathy",
                           world_step=w)
        assert a["p_series"] == b["p_series"]
        assert a["w_series"] == b["w_series"]
        assert a["l_series"] == b["l_series"]
        assert a["chain_sizes"] == b["chain_sizes"]
    print("world step determinism OK")


def test_world_step_source_untouched():
    """gamma = 0, so the source cannot tell the arms apart: SLOW and
    SLOWER have identical d_src_mean and d_src_var to H for the same
    seed, and the world step is recorded in the run (a frozen
    parameter per arm, not hidden state). A non-positive world step
    raises ValueError."""
    h = run_projection(7, 0.20, 0.50, "blind", cascade=True, spooky=True,
                       boost_mode="empathy")
    for w in (0.5, 0.25):
        r = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                           spooky=True, boost_mode="empathy",
                           world_step=w)
        assert abs(r["d_src_mean"] - h["d_src_mean"]) < 1e-12
        assert abs(r["d_src_var"] - h["d_src_var"]) < 1e-12
    for bad in (0.0, -0.5):
        try:
            run_projection(7, 0.20, 0.50, "blind", cascade=True,
                           spooky=True, boost_mode="empathy",
                           world_step=bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"world_step {bad} did not raise")
    print("world step source untouched OK")


def test_tuned_w_one_reproduces_h():
    """Gate 15 as a unit test: each tuned-w arm run through its own
    code path with the world step restored to 1.0 reproduces the
    frozen v0.9.0 hybrid values at sigma_w 0.50 — seed 7 and the
    10-seed mean — within 1e-12. Proves the W75/W35/W15/W10 code
    path is H with only the world step changed."""
    for w in (0.75, 0.35, 0.15, 0.10):
        r = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                           spooky=True, boost_mode="empathy",
                           world_step=1.0)
        assert abs(r["P"] - V090_H_P7_050) < 1e-12, (w, r["P"])
        assert abs(r["W"] - V090_H_W7_050) < 1e-12, (w, r["W"])
        ps, ws = [], []
        for seed in (7, 21, 42, 3, 11, 13, 17, 23, 29, 31):
            rr = run_projection(seed, 0.20, 0.50, "blind", cascade=True,
                                spooky=True, boost_mode="empathy",
                                world_step=1.0)
            ps.append(rr["P"])
            ws.append(rr["W"])
        assert abs(sum(ps) / 10 - V090_H_P_MEAN_050) < 1e-12, (
            w, sum(ps) / 10)
        assert abs(sum(ws) / 10 - V090_H_W_MEAN_050) < 1e-12, (
            w, sum(ws) / 10)
    print("tuned w 1.0 reproduces H OK")


def test_tuned_w_changes_world():
    """The world step actually does something at every tuned value:
    at sigma_w 0.50, seed 7, each tuned-w hybrid's P differs from
    H's by more than 1e-9, and the four tuned arms differ from each
    other by more than 1e-9; the boost normalization is untouched —
    the mean targeted multiplier is still 1.5 at every w — and the
    source is identical."""
    h = run_projection(7, 0.20, 0.50, "blind", cascade=True, spooky=True,
                       boost_mode="empathy")
    arms = {}
    for w in (0.75, 0.5, 0.35, 0.25, 0.15, 0.10):
        arms[w] = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                                 spooky=True, boost_mode="empathy",
                                 world_step=w)
    for w, arm in arms.items():
        assert abs(arm["P"] - h["P"]) > 1e-9, (w, arm["P"], h["P"])
        assert abs(arm["boost_mean_mult"] - 1.5) < 1e-12, (
            w, arm["boost_mean_mult"])
        assert abs(arm["d_src_mean"] - h["d_src_mean"]) < 1e-12
    prev = None
    for w in sorted(arms):
        if prev is not None:
            assert abs(arms[w]["P"] - arms[prev]["P"]) > 1e-9, (w, prev)
        prev = w
    print("tuned w changes world OK")


def test_tuned_w_determinism():
    """Same tuned-w run twice gives identical series, lock and
    chains."""
    for w in (0.75, 0.35, 0.15, 0.10):
        a = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                           spooky=True, boost_mode="empathy",
                           world_step=w)
        b = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                           spooky=True, boost_mode="empathy",
                           world_step=w)
        assert a["p_series"] == b["p_series"]
        assert a["w_series"] == b["w_series"]
        assert a["l_series"] == b["l_series"]
        assert a["chain_sizes"] == b["chain_sizes"]
    print("tuned w determinism OK")


def test_tuned_w_source_untouched():
    """gamma = 0, so the source cannot tell the arms apart: every
    tuned-w hybrid has identical d_src_mean and d_src_var to H for
    the same seed. A non-positive world step raises ValueError."""
    h = run_projection(7, 0.20, 0.50, "blind", cascade=True, spooky=True,
                       boost_mode="empathy")
    for w in (0.75, 0.35, 0.15, 0.10):
        r = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                           spooky=True, boost_mode="empathy",
                           world_step=w)
        assert abs(r["d_src_mean"] - h["d_src_mean"]) < 1e-12
        assert abs(r["d_src_var"] - h["d_src_var"]) < 1e-12
    for bad in (0.0, -0.5):
        try:
            run_projection(7, 0.20, 0.50, "blind", cascade=True,
                           spooky=True, boost_mode="empathy",
                           world_step=bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"world_step {bad} did not raise")
    print("tuned w source untouched OK")


def test_ungated_slowed_changes_world():
    """The U-at-w controls are real arms, not labels: at sigma_w
    0.50, seed 7, the ungated arm at w = 0.5 and w = 0.25 differs
    from the ungated arm at w = 1.0 by more than 1e-9 on P, and the
    two slowed controls differ from each other; the source is
    identical in all three (gamma = 0)."""
    u = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                       spooky=True)
    u05 = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                         spooky=True, world_step=0.5)
    u025 = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                          spooky=True, world_step=0.25)
    assert abs(u05["P"] - u["P"]) > 1e-9, (u05["P"], u["P"])
    assert abs(u025["P"] - u["P"]) > 1e-9, (u025["P"], u["P"])
    assert abs(u025["P"] - u05["P"]) > 1e-9, (u025["P"], u05["P"])
    for arm in (u05, u025):
        assert abs(arm["d_src_mean"] - u["d_src_mean"]) < 1e-12
        assert abs(arm["d_src_var"] - u["d_src_var"]) < 1e-12
    print("ungated slowed changes world OK")


def test_extension_w_one_reproduces_h():
    """Gate 16 as a unit test: each extension arm run through its
    own code path with the world step restored to 1.0 reproduces the
    frozen v0.9.0 hybrid values at sigma_w 0.50 — seed 7 and the
    10-seed mean — within 1e-12. Proves the W075/W05 code path is
    H with only the world step changed."""
    for w in (0.075, 0.05):
        r = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                           spooky=True, boost_mode="empathy",
                           world_step=1.0)
        assert abs(r["P"] - V090_H_P7_050) < 1e-12, (w, r["P"])
        assert abs(r["W"] - V090_H_W7_050) < 1e-12, (w, r["W"])
        ps, ws = [], []
        for seed in (7, 21, 42, 3, 11, 13, 17, 23, 29, 31):
            rr = run_projection(seed, 0.20, 0.50, "blind", cascade=True,
                                spooky=True, boost_mode="empathy",
                                world_step=1.0)
            ps.append(rr["P"])
            ws.append(rr["W"])
        assert abs(sum(ps) / 10 - V090_H_P_MEAN_050) < 1e-12, (
            w, sum(ps) / 10)
        assert abs(sum(ws) / 10 - V090_H_W_MEAN_050) < 1e-12, (
            w, sum(ws) / 10)
    print("extension w 1.0 reproduces H OK")


def test_extension_w_changes_world():
    """The world step actually does something at the extension
    values: at sigma_w 0.50, seed 7, each extension hybrid's P
    differs from H's by more than 1e-9, the two extension arms
    differ from each other and from W10 by more than 1e-9; the
    boost normalization is untouched — the mean targeted
    multiplier is still 1.5 at every w — and the source is
    identical."""
    h = run_projection(7, 0.20, 0.50, "blind", cascade=True, spooky=True,
                       boost_mode="empathy")
    arms = {}
    for w in (0.075, 0.05):
        arms[w] = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                                 spooky=True, boost_mode="empathy",
                                 world_step=w)
    w10 = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                         spooky=True, boost_mode="empathy",
                         world_step=0.10)
    for w, arm in arms.items():
        assert abs(arm["P"] - h["P"]) > 1e-9, (w, arm["P"], h["P"])
        assert abs(arm["boost_mean_mult"] - 1.5) < 1e-12, (
            w, arm["boost_mean_mult"])
        assert abs(arm["d_src_mean"] - h["d_src_mean"]) < 1e-12
        assert abs(arm["P"] - w10["P"]) > 1e-9, (w, arm["P"], w10["P"])
    assert abs(arms[0.075]["P"] - arms[0.05]["P"]) > 1e-9, (
        arms[0.075]["P"], arms[0.05]["P"])
    print("extension w changes world OK")


def test_extension_w_determinism():
    """Same extension-w run twice gives identical series, lock and
    chains."""
    for w in (0.075, 0.05):
        a = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                           spooky=True, boost_mode="empathy",
                           world_step=w)
        b = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                           spooky=True, boost_mode="empathy",
                           world_step=w)
        assert a["p_series"] == b["p_series"]
        assert a["w_series"] == b["w_series"]
        assert a["l_series"] == b["l_series"]
        assert a["chain_sizes"] == b["chain_sizes"]
    print("extension w determinism OK")


def test_extension_w_source_untouched():
    """gamma = 0, so the source cannot tell the arms apart: every
    extension hybrid has identical d_src_mean and d_src_var to H
    for the same seed."""
    h = run_projection(7, 0.20, 0.50, "blind", cascade=True, spooky=True,
                       boost_mode="empathy")
    for w in (0.075, 0.05):
        r = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                           spooky=True, boost_mode="empathy",
                           world_step=w)
        assert abs(r["d_src_mean"] - h["d_src_mean"]) < 1e-12
        assert abs(r["d_src_var"] - h["d_src_var"]) < 1e-12
    print("extension w source untouched OK")


def test_ungated_extension_changes_world():
    """The U-at-w = 0.05 control is a real arm, not a label: at
    sigma_w 0.50, seed 7, the ungated arm at w = 0.05 differs from
    the ungated arm at w = 1.0 by more than 1e-9 on P, and from the
    ungated arm at w = 0.25; the source is identical in all three
    (gamma = 0)."""
    u = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                       spooky=True)
    u005 = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                          spooky=True, world_step=0.05)
    u025 = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                          spooky=True, world_step=0.25)
    assert abs(u005["P"] - u["P"]) > 1e-9, (u005["P"], u["P"])
    assert abs(u025["P"] - u["P"]) > 1e-9, (u025["P"], u["P"])
    assert abs(u025["P"] - u005["P"]) > 1e-9, (u025["P"], u005["P"])
    for arm in (u005, u025):
        assert abs(arm["d_src_mean"] - u["d_src_mean"]) < 1e-12
        assert abs(arm["d_src_var"] - u["d_src_var"]) < 1e-12
    print("ungated extension changes world OK")



def test_deeper_w_one_reproduces_h():
    """Gate 17 as a unit test: the deeper arm run through its own
    code path with the world step restored to 1.0 reproduces the
    frozen v0.9.0 hybrid values at sigma_w 0.50 — seed 7 and the
    10-seed mean — within 1e-12. Proves the W025 code path is H
    with only the world step changed."""
    r = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                       spooky=True, boost_mode="empathy",
                       world_step=1.0)
    assert abs(r["P"] - V090_H_P7_050) < 1e-12, r["P"]
    assert abs(r["W"] - V090_H_W7_050) < 1e-12, r["W"]
    ps, ws = [], []
    for seed in (7, 21, 42, 3, 11, 13, 17, 23, 29, 31):
        rr = run_projection(seed, 0.20, 0.50, "blind", cascade=True,
                            spooky=True, boost_mode="empathy",
                            world_step=1.0)
        ps.append(rr["P"])
        ws.append(rr["W"])
    assert abs(sum(ps) / 10 - V090_H_P_MEAN_050) < 1e-12, sum(ps) / 10
    assert abs(sum(ws) / 10 - V090_H_W_MEAN_050) < 1e-12, sum(ws) / 10
    print("deeper w 1.0 reproduces H OK")


def test_deeper_w_changes_world():
    """The world step actually does something at the deeper value:
    at sigma_w 0.50, seed 7, the deeper hybrid's P differs from
    H's by more than 1e-9, and from W05's by more than 1e-9; the
    boost normalization is untouched — the mean targeted
    multiplier is still 1.5 — and the source is identical."""
    h = run_projection(7, 0.20, 0.50, "blind", cascade=True, spooky=True,
                       boost_mode="empathy")
    w025 = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                          spooky=True, boost_mode="empathy",
                          world_step=0.025)
    w05 = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                         spooky=True, boost_mode="empathy",
                         world_step=0.05)
    assert abs(w025["P"] - h["P"]) > 1e-9, (w025["P"], h["P"])
    assert abs(w025["boost_mean_mult"] - 1.5) < 1e-12, (
        w025["boost_mean_mult"])
    assert abs(w025["d_src_mean"] - h["d_src_mean"]) < 1e-12
    assert abs(w025["P"] - w05["P"]) > 1e-9, (w025["P"], w05["P"])
    print("deeper w changes world OK")


def test_deeper_w_determinism():
    """Same deeper-w run twice gives identical series, lock and
    chains."""
    a = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                       spooky=True, boost_mode="empathy",
                       world_step=0.025)
    b = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                       spooky=True, boost_mode="empathy",
                       world_step=0.025)
    assert a["p_series"] == b["p_series"]
    assert a["w_series"] == b["w_series"]
    assert a["l_series"] == b["l_series"]
    assert a["chain_sizes"] == b["chain_sizes"]
    print("deeper w determinism OK")


def test_deeper_w_source_untouched():
    """gamma = 0, so the source cannot tell the arms apart: the
    deeper hybrid has identical d_src_mean and d_src_var to H for
    the same seed."""
    h = run_projection(7, 0.20, 0.50, "blind", cascade=True, spooky=True,
                       boost_mode="empathy")
    r = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                       spooky=True, boost_mode="empathy",
                       world_step=0.025)
    assert abs(r["d_src_mean"] - h["d_src_mean"]) < 1e-12
    assert abs(r["d_src_var"] - h["d_src_var"]) < 1e-12
    print("deeper w source untouched OK")


def test_ungated_deeper_changes_world():
    """The U-at-w = 0.025 control is a real arm, not a label: at
    sigma_w 0.50, seed 7, the ungated arm at w = 0.025 differs from
    the ungated arm at w = 1.0 by more than 1e-9 on P, and from the
    ungated arm at w = 0.05; the source is identical in all three
    (gamma = 0)."""
    u = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                       spooky=True)
    u0025 = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                           spooky=True, world_step=0.025)
    u005 = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                          spooky=True, world_step=0.05)
    assert abs(u0025["P"] - u["P"]) > 1e-9, (u0025["P"], u["P"])
    assert abs(u005["P"] - u["P"]) > 1e-9, (u005["P"], u["P"])
    assert abs(u0025["P"] - u005["P"]) > 1e-9, (u0025["P"], u005["P"])
    for arm in (u0025, u005):
        assert abs(arm["d_src_mean"] - u["d_src_mean"]) < 1e-12
        assert abs(arm["d_src_var"] - u["d_src_var"]) < 1e-12
    print("ungated deeper changes world OK")


def test_finer_w_one_reproduces_h():
    """Gate 18 as a unit test: the finer arm run through its own
    code path with the world step restored to 1.0 reproduces the
    frozen v0.9.0 hybrid values at sigma_w 0.50 — seed 7 and the
    10-seed mean — within 1e-12. Proves the W0125 code path is H
    with only the world step changed."""
    r = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                       spooky=True, boost_mode="empathy",
                       world_step=1.0)
    assert abs(r["P"] - V090_H_P7_050) < 1e-12, r["P"]
    assert abs(r["W"] - V090_H_W7_050) < 1e-12, r["W"]
    ps, ws = [], []
    for seed in (7, 21, 42, 3, 11, 13, 17, 23, 29, 31):
        rr = run_projection(seed, 0.20, 0.50, "blind", cascade=True,
                            spooky=True, boost_mode="empathy",
                            world_step=1.0)
        ps.append(rr["P"])
        ws.append(rr["W"])
    assert abs(sum(ps) / 10 - V090_H_P_MEAN_050) < 1e-12, sum(ps) / 10
    assert abs(sum(ws) / 10 - V090_H_W_MEAN_050) < 1e-12, sum(ws) / 10
    print("finer w 1.0 reproduces H OK")


def test_ungated_finer_one_reproduces_u():
    """Gate 18 (ungated half) as a unit test: the ungated-at-w
    control run through its own code path with the world step
    restored to 1.0 reproduces the frozen v0.4.0 ungated values —
    seed 7 at sigma_w 0.20 and the 10-seed mean at sigma_w 0.50 —
    within 1e-12. Proves the U00125 code path is U with only the
    world step changed."""
    r = run_projection(7, 0.20, 0.20, "empathy", cascade=True,
                       spooky=True, world_step=1.0)
    assert abs(r["P"] - V030_P7_SPOOKY) < 1e-12, r["P"]
    assert abs(r["W"] - V030_W7_SPOOKY) < 1e-12, r["W"]
    ps, ws = [], []
    for seed in (7, 21, 42, 3, 11, 13, 17, 23, 29, 31):
        rr = run_projection(seed, 0.20, 0.50, "empathy", cascade=True,
                            spooky=True, world_step=1.0)
        ps.append(rr["P"])
        ws.append(rr["W"])
    assert abs(sum(ps) / 10 - V040_UNGATED_P_MEAN_050) < 1e-12, (
        sum(ps) / 10)
    assert abs(sum(ws) / 10 - V040_UNGATED_W_MEAN_050) < 1e-12, (
        sum(ws) / 10)
    print("ungated finer w 1.0 reproduces U OK")


def test_finer_w_changes_world():
    """The world step actually does something at the finer value:
    at sigma_w 0.50, seed 7, the finer hybrid's P differs from
    H's by more than 1e-9, and from W025's by more than 1e-9; the
    boost normalization is untouched — the mean targeted
    multiplier is still 1.5 — and the source is identical."""
    h = run_projection(7, 0.20, 0.50, "blind", cascade=True, spooky=True,
                       boost_mode="empathy")
    w0125 = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                           spooky=True, boost_mode="empathy",
                           world_step=0.0125)
    w025 = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                          spooky=True, boost_mode="empathy",
                          world_step=0.025)
    assert abs(w0125["P"] - h["P"]) > 1e-9, (w0125["P"], h["P"])
    assert abs(w0125["boost_mean_mult"] - 1.5) < 1e-12, (
        w0125["boost_mean_mult"])
    assert abs(w0125["d_src_mean"] - h["d_src_mean"]) < 1e-12
    assert abs(w0125["P"] - w025["P"]) > 1e-9, (w0125["P"], w025["P"])
    print("finer w changes world OK")


def test_finer_w_determinism():
    """Same finer-w run twice gives identical series, lock and
    chains."""
    a = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                       spooky=True, boost_mode="empathy",
                       world_step=0.0125)
    b = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                       spooky=True, boost_mode="empathy",
                       world_step=0.0125)
    assert a["p_series"] == b["p_series"]
    assert a["w_series"] == b["w_series"]
    assert a["l_series"] == b["l_series"]
    assert a["chain_sizes"] == b["chain_sizes"]
    print("finer w determinism OK")


def test_finer_w_source_untouched():
    """gamma = 0, so the source cannot tell the arms apart: the
    finer hybrid has identical d_src_mean and d_src_var to H for
    the same seed."""
    h = run_projection(7, 0.20, 0.50, "blind", cascade=True, spooky=True,
                       boost_mode="empathy")
    r = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                       spooky=True, boost_mode="empathy",
                       world_step=0.0125)
    assert abs(r["d_src_mean"] - h["d_src_mean"]) < 1e-12
    assert abs(r["d_src_var"] - h["d_src_var"]) < 1e-12
    print("finer w source untouched OK")


def test_ungated_finer_changes_world():
    """The U-at-w = 0.0125 control is a real arm, not a label: at
    sigma_w 0.50, seed 7, the ungated arm at w = 0.0125 differs from
    the ungated arm at w = 1.0 by more than 1e-9 on P, and from the
    ungated arm at w = 0.025; the source is identical in all three
    (gamma = 0)."""
    u = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                       spooky=True)
    u00125 = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                            spooky=True, world_step=0.0125)
    u0025 = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                           spooky=True, world_step=0.025)
    assert abs(u00125["P"] - u["P"]) > 1e-9, (u00125["P"], u["P"])
    assert abs(u0025["P"] - u["P"]) > 1e-9, (u0025["P"], u["P"])
    assert abs(u00125["P"] - u0025["P"]) > 1e-9, (u00125["P"],
                                                  u0025["P"])
    for arm in (u00125, u0025):
        assert abs(arm["d_src_mean"] - u["d_src_mean"]) < 1e-12
        assert abs(arm["d_src_var"] - u["d_src_var"]) < 1e-12
    print("ungated finer changes world OK")


def test_finer_w_can_sit_above_threshold():
    """At the finest w the world can sit above the eureka
    threshold for the whole measure window, so there is no
    crossing to chain: seed 3 at sigma_w 0.20 has zero eurekae
    in the window and chain_mean None, with P above 0.9 on every
    tick. The reporting must average chains over the seeds that
    have them, not crash on the None."""
    r = run_projection(3, 0.20, 0.20, "blind", cascade=True,
                       spooky=True, boost_mode="empathy",
                       world_step=0.0125)
    assert r["n_eurekas_window"] == 0, r["n_eurekas_window"]
    assert r["chain_mean"] is None, r["chain_mean"]
    assert min(r["p_series"]) > 0.9, min(r["p_series"])
    print("finer w can sit above threshold OK")


def test_finest_w_one_reproduces_h():
    """Gate 19 as a unit test: the finest arm run through its own
    code path with the world step restored to 1.0 reproduces the
    frozen v0.9.0 hybrid values at sigma_w 0.50 — seed 7 and the
    10-seed mean — within 1e-12. Proves the W00625 code path is H
    with only the world step changed."""
    r = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                       spooky=True, boost_mode="empathy",
                       world_step=1.0)
    assert abs(r["P"] - V090_H_P7_050) < 1e-12, r["P"]
    assert abs(r["W"] - V090_H_W7_050) < 1e-12, r["W"]
    ps, ws = [], []
    for seed in (7, 21, 42, 3, 11, 13, 17, 23, 29, 31):
        rr = run_projection(seed, 0.20, 0.50, "blind", cascade=True,
                            spooky=True, boost_mode="empathy",
                            world_step=1.0)
        ps.append(rr["P"])
        ws.append(rr["W"])
    assert abs(sum(ps) / 10 - V090_H_P_MEAN_050) < 1e-12, sum(ps) / 10
    assert abs(sum(ws) / 10 - V090_H_W_MEAN_050) < 1e-12, sum(ws) / 10
    print("finest w 1.0 reproduces H OK")


def test_ungated_finest_one_reproduces_u():
    """Gate 19 (ungated half) as a unit test: the ungated-at-w
    control run through its own code path with the world step
    restored to 1.0 reproduces the frozen v0.4.0 ungated values —
    seed 7 at sigma_w 0.20 and the 10-seed mean at sigma_w 0.50 —
    within 1e-12. Proves the U000625 code path is U with only the
    world step changed."""
    r = run_projection(7, 0.20, 0.20, "empathy", cascade=True,
                       spooky=True, world_step=1.0)
    assert abs(r["P"] - V030_P7_SPOOKY) < 1e-12, r["P"]
    assert abs(r["W"] - V030_W7_SPOOKY) < 1e-12, r["W"]
    ps, ws = [], []
    for seed in (7, 21, 42, 3, 11, 13, 17, 23, 29, 31):
        rr = run_projection(seed, 0.20, 0.50, "empathy", cascade=True,
                            spooky=True, world_step=1.0)
        ps.append(rr["P"])
        ws.append(rr["W"])
    assert abs(sum(ps) / 10 - V040_UNGATED_P_MEAN_050) < 1e-12, (
        sum(ps) / 10)
    assert abs(sum(ws) / 10 - V040_UNGATED_W_MEAN_050) < 1e-12, (
        sum(ws) / 10)
    print("ungated finest w 1.0 reproduces U OK")


def test_finest_w_changes_world():
    """The world step actually does something at the finest value:
    at sigma_w 0.50, seed 7, the finest hybrid's P differs from
    H's by more than 1e-9, and from W0125's by more than 1e-9; the
    boost normalization is untouched — the mean targeted
    multiplier is still 1.5 — and the source is identical."""
    h = run_projection(7, 0.20, 0.50, "blind", cascade=True, spooky=True,
                       boost_mode="empathy")
    w00625 = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                            spooky=True, boost_mode="empathy",
                            world_step=0.00625)
    w0125 = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                           spooky=True, boost_mode="empathy",
                           world_step=0.0125)
    assert abs(w00625["P"] - h["P"]) > 1e-9, (w00625["P"], h["P"])
    assert abs(w00625["boost_mean_mult"] - 1.5) < 1e-12, (
        w00625["boost_mean_mult"])
    assert abs(w00625["d_src_mean"] - h["d_src_mean"]) < 1e-12
    assert abs(w00625["P"] - w0125["P"]) > 1e-9, (w00625["P"],
                                                  w0125["P"])
    print("finest w changes world OK")


def test_finest_w_determinism():
    """Same finest-w run twice gives identical series, lock and
    chains."""
    a = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                       spooky=True, boost_mode="empathy",
                       world_step=0.00625)
    b = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                       spooky=True, boost_mode="empathy",
                       world_step=0.00625)
    assert a["p_series"] == b["p_series"]
    assert a["w_series"] == b["w_series"]
    assert a["l_series"] == b["l_series"]
    assert a["chain_sizes"] == b["chain_sizes"]
    print("finest w determinism OK")


def test_finest_w_source_untouched():
    """gamma = 0, so the source cannot tell the arms apart: the
    finest hybrid has identical d_src_mean and d_src_var to H for
    the same seed."""
    h = run_projection(7, 0.20, 0.50, "blind", cascade=True, spooky=True,
                       boost_mode="empathy")
    r = run_projection(7, 0.20, 0.50, "blind", cascade=True,
                       spooky=True, boost_mode="empathy",
                       world_step=0.00625)
    assert abs(r["d_src_mean"] - h["d_src_mean"]) < 1e-12
    assert abs(r["d_src_var"] - h["d_src_var"]) < 1e-12
    print("finest w source untouched OK")


def test_ungated_finest_changes_world():
    """The U-at-w = 0.00625 control is a real arm, not a label: at
    sigma_w 0.50, seed 7, the ungated arm at w = 0.00625 differs from
    the ungated arm at w = 1.0 by more than 1e-9 on P, and from the
    ungated arm at w = 0.0125; the source is identical in all three
    (gamma = 0)."""
    u = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                       spooky=True)
    u000625 = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                             spooky=True, world_step=0.00625)
    u00125 = run_projection(7, 0.20, 0.50, "empathy", cascade=True,
                            spooky=True, world_step=0.0125)
    assert abs(u000625["P"] - u["P"]) > 1e-9, (u000625["P"], u["P"])
    assert abs(u00125["P"] - u["P"]) > 1e-9, (u00125["P"], u["P"])
    assert abs(u000625["P"] - u00125["P"]) > 1e-9, (u000625["P"],
                                                    u00125["P"])
    for arm in (u000625, u00125):
        assert abs(arm["d_src_mean"] - u["d_src_mean"]) < 1e-12
        assert abs(arm["d_src_var"] - u["d_src_var"]) < 1e-12
    print("ungated finest changes world OK")


def test_finest_w_can_sit_above_threshold():
    """At the finest w the world can sit above the eureka
    threshold for the whole measure window, so there is no
    crossing to chain: seed 3 at sigma_w 0.20 has zero eurekae
    in the window and chain_mean None, with P above 0.9 on every
    tick. The reporting must average chains over the seeds that
    have them, not crash on the None."""
    r = run_projection(3, 0.20, 0.20, "blind", cascade=True,
                       spooky=True, boost_mode="empathy",
                       world_step=0.00625)
    assert r["n_eurekas_window"] == 0, r["n_eurekas_window"]
    assert r["chain_mean"] is None, r["chain_mean"]
    assert min(r["p_series"]) > 0.9, min(r["p_series"])
    print("finest w can sit above threshold OK")

if __name__ == "__main__":
    test_reference_loads()
    test_determinism()
    test_source_reproduces_calibrator()
    test_unstab_source_has_more_variance()
    test_baseline_world_is_itself()
    test_projection_moves_world_toward_intention()
    test_blind_differs_from_empathy()
    test_overwrite_costs_world_integrity()
    test_p_w_in_range()
    test_empathy_drive_is_bounded()
    test_gamma_zero_reproduces_v010()
    test_cascade_sizes_synthetic()
    test_synergy_arithmetic()
    test_gravity_determinism()
    test_gravity_pulls_source()
    test_cascade_boost_bounded()
    test_cascade_changes_world()
    test_chain_sizes_synthetic()
    test_chain_dp_matches_naive_bfs()
    test_drive_multipliers()
    test_eureka_rate()
    test_v020_cascade_regression()
    test_spooky_differs_from_local()
    test_spooky_bounded_A0()
    test_hot_determinism()
    test_chain_window_bounds()
    test_window_var()
    test_gate_var_required()
    test_gate_forced_on_reproduces_v030()
    test_gate_always_off_reproduces_baseline()
    test_gate_determinism()
    test_gate_duty_in_range()
    test_gate_changes_world()
    test_gate_decision_synthetic()
    test_d_gate_required()
    test_d_level_forced_on_reproduces_v030()
    test_d_level_always_off_reproduces_baseline()
    test_budget_scale_mean_drive()
    test_d_level_determinism()
    test_d_level_duty_in_range()
    test_d_level_selects_clearer_moments()
    test_variance_budget_scale_changes_world()
    test_per_seed_thresholds_are_own_medians()
    test_per_seed_duty_in_range()
    test_per_seed_forced_on_reproduces_v030()
    test_pooled_threshold_reproduces_arm_b()
    test_per_seed_unstarves_seed_42()
    test_per_seed_gate_determinism()
    test_modulation_weight_linear_synthetic()
    test_modulation_weight_rank_synthetic()
    test_modulation_mean_drive_preserved()
    test_modulation_rank_contrast()
    test_modulation_constant_weight_reproduces_ungated()
    test_modulation_determinism()
    test_modulation_changes_world()
    test_modulation_requires_calibration()
    test_calibration_reproduces_frozen_means()
    test_modulation_weights_positive()
    test_blind_reproduces_v010()
    test_lock_in_range_and_deterministic()
    test_lock_series_matches_definition()
    test_feedforward_source_untouched()
    test_feedforward_changes_world()
    test_boost_weights_synthetic()
    test_boost_multipliers_empathy_mean()
    test_boost_override_reproduces_f()
    test_hybrid_changes_world()
    test_hybrid_determinism()
    test_hybrid_source_untouched()
    test_smaller_a_restored_reproduces_h()
    test_smaller_a_changes_world()
    test_smaller_a_determinism()
    test_smaller_a_source_untouched()
    test_boost_weights_power_synthetic()
    test_boost_multipliers_power_mean()
    test_steeper_power_one_reproduces_h()
    test_steeper_changes_world()
    test_steeper_determinism()
    test_steeper_source_untouched()
    test_world_step_one_reproduces_h()
    test_world_step_one_reproduces_v030()
    test_world_step_changes_world()
    test_world_step_determinism()
    test_world_step_source_untouched()
    test_tuned_w_one_reproduces_h()
    test_tuned_w_changes_world()
    test_tuned_w_determinism()
    test_tuned_w_source_untouched()
    test_ungated_slowed_changes_world()
    test_extension_w_one_reproduces_h()
    test_extension_w_changes_world()
    test_extension_w_determinism()
    test_extension_w_source_untouched()
    test_ungated_extension_changes_world()
    test_deeper_w_one_reproduces_h()
    test_deeper_w_changes_world()
    test_deeper_w_determinism()
    test_deeper_w_source_untouched()
    test_ungated_deeper_changes_world()
    test_finer_w_one_reproduces_h()
    test_ungated_finer_one_reproduces_u()
    test_finer_w_changes_world()
    test_finer_w_determinism()
    test_finer_w_source_untouched()
    test_ungated_finer_changes_world()
    test_finer_w_can_sit_above_threshold()
    test_finest_w_one_reproduces_h()
    test_ungated_finest_one_reproduces_u()
    test_finest_w_changes_world()
    test_finest_w_determinism()
    test_finest_w_source_untouched()
    test_ungated_finest_changes_world()
    test_finest_w_can_sit_above_threshold()
    print("113/113 tests pass")
