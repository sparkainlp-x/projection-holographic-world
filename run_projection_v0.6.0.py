# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Run the per-seed D-level gate experiment, v0.6.0
(see prereg_v0.6.0.md). Extends v0.5.0; v0.1.0's, v0.2.0's, v0.3.0's,
v0.4.0's and v0.5.0's preregs, results and run scripts are untouched.

Two arms, same spooky+empathy+blend configuration, cascades ON,
gamma 0, A = 0.02 (mean), source sigma 0.20:
  U (ungated) - no gate.
  P (per-seed D-level, scale 2.0) - drive ON only while the source's
      current D is above the seed's OWN median D (D_GATE_PER_SEED),
      scaled 1/0.500 when ON, so the time-averaged drive equals A.
  Q (per-seed D-level, scale 1.0) - Arm P with the drive halved.
Cliff sweep: sigma_w in {0.20, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70}.

Main condition: source sigma 0.20, empathy+blend, drive A = 0.02,
gamma = 0, cascades ON, spooky ON. Regression gates (the run aborts
before judging if any fails):
  1. source BOTH mean var ratio == frozen v0.2.0 calibrator value
     0.9158506620072608 within 1e-9 (gamma 0, cascade off, gate off).
  2. gamma 0, cascade off, gate off reproduces frozen v0.1.0 empathy
     P/W for seed 7 at the main condition within 1e-12.
  3. gamma 0, cascade ON, spooky OFF, gate off reproduces frozen v0.2.0
     empathy P/W for seed 7 at the main condition within 1e-12.
  4. gate forced ON (gated=True, gate_var=inf), cascade ON, spooky ON
     reproduces frozen v0.3.0 spooky empathy P/W for seed 7 at the main
     condition within 1e-12.
  5. NEW: EACH gated arm forced ON with scale 1.0 reproduces the frozen
     v0.3.0 spooky empathy P/W for seed 7 within 1e-12 (A/B as in
     v0.5.0 with d_gate=-inf, C with gate_var=inf, and the new arms
     P/Q with d_gate=-inf).
  6. the ungated arm reproduces the frozen v0.4.0 ungated values
     (seed 7 at 0.20; 10-seed mean P/W at 0.50) within 1e-12.
  7. arm V reproduces the frozen v0.4.0 gated seed-7 P/W at 0.50
     within 1e-12.
  8. NEW: the per-seed gate run with a POOLED threshold (d_gate =
     D_GATE, scale 2.0) reproduces the frozen v0.5.0 Arm B values
     within 1e-12 (10-seed mean P/W at 0.50 and seed-7 P/W at 0.50).
Judges N1-N6. Stdlib only.

Usage: python3 run_projection_v0.6.0.py (writes
results_projection_v0.6.0_data.json; redirect stdout to
results_projection_v0.6.0_raw.txt)
"""
import json
import sys

from projection import (D_GATE, D_GATE_PER_SEED, DRIVE_A, GATE_K,
                        GATE_VAR, SCALE_B, SCALE_C, SCALE_P,
                        load_reference, run_projection)

SEEDS = (7, 21, 42, 3, 11, 13, 17, 23, 29, 31)
SIGMAS = (0.00, 0.05, 0.10, 0.15, 0.20, 0.30, 0.40)
SIGMAS_POS = tuple(s for s in SIGMAS if s > 0.0)
MAIN_SRC = 0.20
MAIN_WORLD = 0.20
FINE_GRID = (0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70)
GRID = (0.20,) + FINE_GRID
FROZEN_RATIO_BOTH = 0.9158506620072608
FROZEN_P7 = 0.7308253922269918  # v0.1.0 empathy, seed 7, main condition
FROZEN_W7 = 0.841957478658132
FROZEN_P7_CASC = 0.742710110077931  # v0.2.0 empathy cascade ON, seed 7
FROZEN_W7_CASC = 0.8282418247383567
FROZEN_P7_SPOOKY = 0.7538153190229306  # v0.3.0 spooky, seed 7, main cond.
FROZEN_W7_SPOOKY = 0.8205925202488346
FROZEN_V40_GATED_P7_050 = 0.5634020008844468  # v0.4.0 gated, seed 7, 0.50
FROZEN_V40_GATED_W7_050 = 0.6145902788068484
FROZEN_V40_UNGATED_P50 = 0.5836208909470241  # v0.4.0 ungated mean, 0.50
FROZEN_V40_UNGATED_W50 = 0.7618079028877462
FROZEN_V40_GATED_P50 = 0.493  # v0.4.0 gated mean P at 0.50 (exact
# 0.4929578831808314 from the v0.4.0 data file; the task freezes 0.493)
FROZEN_V40_CLIFF_U = 0.478  # v0.4.0/v0.5.0 ungated cliff (interpolated)
FROZEN_V50_B_P50 = 0.5220163015309199  # v0.5.0 Arm B mean P at 0.50
FROZEN_V50_B_W50 = 0.7174194153809561  # (exact values from the v0.5.0
FROZEN_V50_B_P7_050 = 0.6054428080844207  # data file; the task freezes
FROZEN_V50_B_W7_050 = 0.6501716049906606  # Arm B mean P as 0.522)
FROZEN_V50_A_P50 = 0.459640825006667  # v0.5.0 Arm A mean P at 0.50


def mode_kwargs(mode, seed):
    """run_projection kwargs for a mode (and seed, for the per-seed
    arms). All empathy+blend+spooky, cascades ON. The per-seed arms
    pass a different frozen d_gate per seed; the gate code is
    unchanged (see prereg_v0.6.0.md)."""
    if mode == "U":
        return {"gated": False}
    if mode == "P":
        return {"gated": True, "gate_mode": "d_level",
                "d_gate": D_GATE_PER_SEED[seed], "gate_scale": SCALE_P}
    if mode == "Q":
        return {"gated": True, "gate_mode": "d_level",
                "d_gate": D_GATE_PER_SEED[seed], "gate_scale": 1.0}
    raise ValueError(f"unknown mode {mode!r}")


def mean(xs):
    return sum(xs) / len(xs)


def cliff_of(p_by_s, grid):
    """Sigma_w where the 10-seed mean P crosses 0.60 downward, linearly
    interpolated on the grid (frozen rule, prereg_v0.4.0.md). Returns
    (cliff, bracket) where bracket is the bracketing (s_lo, s_hi) pair
    or None at an edge (cliff = grid edge, conservative)."""
    for i in range(len(grid) - 1):
        s_lo, s_hi = grid[i], grid[i + 1]
        p_lo, p_hi = p_by_s[s_lo], p_by_s[s_hi]
        if p_lo >= 0.60 > p_hi:
            c = s_lo + (p_lo - 0.60) / (p_lo - p_hi) * (s_hi - s_lo)
            return c, (s_lo, s_hi)
    if p_by_s[grid[0]] < 0.60:
        return grid[0], None
    return grid[-1], None


def main():
    ref = load_reference()
    print(f"Reference loaded: {len(ref)} frozen D* values (v0.1.0 Phase 1).")
    print(f"Per-seed D-level gate: D_GATE_PER_SEED={D_GATE_PER_SEED!r}; "
          f"SCALE_P={SCALE_P} (pooled D_GATE={D_GATE!r} for gate 8).")
    data = {}

    def store(cond, seed, s_src, s_w, r, gamma=0.0, cascade=False,
              spooky=False, mode="U"):
        key = (f"{cond}|{seed}|{s_src}|{s_w}|g{gamma}|c{int(cascade)}"
               f"|s{int(spooky)}|m{mode}")
        data[key] = {"P": r["P"], "W": r["W"], "P+W": r["P+W"],
                     "varP": r["varP"], "varW": r["varW"],
                     "d_src_mean": r["d_src_mean"],
                     "d_src_var": r["d_src_var"],
                     "offset": r["offset"],
                     "cascade_mean": r["cascade_mean"],
                     "cascade_n": r["cascade_n"],
                     "chain_mean": r["chain_mean"],
                     "chain_n": r["chain_n"],
                     "eureka_rate": r["eureka_rate"],
                     "n_eurekas_window": r["n_eurekas_window"],
                     "duty": r["duty"],
                     "gate_on_ticks": r["gate_on_ticks"],
                     "gate_total_ticks": r["gate_total_ticks"],
                     "mean_gate_scale": r["mean_gate_scale"],
                     "d_on_mean": r["d_on_mean"],
                     "d_off_mean": r["d_off_mean"],
                     "var_on_mean": r["var_on_mean"],
                     "var_off_mean": r["var_off_mean"]}

    def get(cond, s_src, s_w, field, gamma=0.0, cascade=False,
            spooky=False, mode="U"):
        vals = []
        for seed in SEEDS:
            key = (f"{cond}|{seed}|{s_src}|{s_w}|g{gamma}"
                   f"|c{int(cascade)}|s{int(spooky)}|m{mode}")
            vals.append(data[key][field])
        return mean(vals)

    def fail(msg):
        print(f"REGRESSION GATE FAILED: {msg} Aborting before judging.",
              file=sys.stderr)
        sys.exit(1)

    # --- Phase 0: regression gates 1-4 (gamma 0, cascade off = v0.1.0). ---
    for seed in SEEDS:
        for s_src in SIGMAS:
            r = run_projection(seed, s_src, MAIN_WORLD, "empathy")
            store("empathy", seed, s_src, MAIN_WORLD, r)
    ratios = []
    for s in SIGMAS_POS:
        vb = mean([data[f"empathy|{seed}|{s}|{MAIN_WORLD}|g0.0|c0|s0|mU"]
                   ["d_src_var"] for seed in SEEDS])
        vo = mean([ref[f"{seed}|{s}"]["var"] for seed in SEEDS])
        ratios.append(vb / vo)
    mean_ratio = mean(ratios)
    if abs(mean_ratio - FROZEN_RATIO_BOTH) > 1e-9:
        fail(f"gate 1: source BOTH ratio {mean_ratio:.6f} != frozen "
             f"v0.2.0 {FROZEN_RATIO_BOTH}.")
    print(f"Regression gate 1 OK: source BOTH ratio {mean_ratio:.4f} =="
          f" frozen v0.2.0 {FROZEN_RATIO_BOTH}.")
    p7 = data[f"empathy|7|{MAIN_SRC}|{MAIN_WORLD}|g0.0|c0|s0|mU"]["P"]
    w7 = data[f"empathy|7|{MAIN_SRC}|{MAIN_WORLD}|g0.0|c0|s0|mU"]["W"]
    if abs(p7 - FROZEN_P7) > 1e-12 or abs(w7 - FROZEN_W7) > 1e-12:
        fail(f"gate 2: gamma 0, cascade off gives P={p7:.15f} "
             f"W={w7:.15f}, frozen v0.1.0 P={FROZEN_P7:.15f} "
             f"W={FROZEN_W7:.15f}.")
    print(f"Regression gate 2 OK: gamma 0, cascade off reproduces frozen"
          f" v0.1.0 (seed 7 P={p7:.6f} W={w7:.6f}).")
    r = run_projection(7, MAIN_SRC, MAIN_WORLD, "empathy", cascade=True)
    store("empathy", 7, MAIN_SRC, MAIN_WORLD, r, cascade=True)
    p7c = data[f"empathy|7|{MAIN_SRC}|{MAIN_WORLD}|g0.0|c1|s0|mU"]["P"]
    w7c = data[f"empathy|7|{MAIN_SRC}|{MAIN_WORLD}|g0.0|c1|s0|mU"]["W"]
    if abs(p7c - FROZEN_P7_CASC) > 1e-12 or abs(w7c - FROZEN_W7_CASC) > 1e-12:
        fail(f"gate 3: gamma 0, cascade ON, spooky OFF gives "
             f"P={p7c:.15f} W={w7c:.15f}, frozen v0.2.0 "
             f"P={FROZEN_P7_CASC:.15f} W={FROZEN_W7_CASC:.15f}.")
    print(f"Regression gate 3 OK: gamma 0, cascade ON, spooky OFF"
          f" reproduces frozen v0.2.0 (seed 7 P={p7c:.6f} W={w7c:.6f}).")
    r = run_projection(7, MAIN_SRC, MAIN_WORLD, "empathy", cascade=True,
                       spooky=True, gated=True, gate_var=float("inf"))
    if (abs(r["P"] - FROZEN_P7_SPOOKY) > 1e-12
            or abs(r["W"] - FROZEN_W7_SPOOKY) > 1e-12):
        fail(f"gate 4: gate forced ON gives P={r['P']:.15f} "
             f"W={r['W']:.15f}, frozen v0.3.0 spooky "
             f"P={FROZEN_P7_SPOOKY:.15f} W={FROZEN_W7_SPOOKY:.15f}.")
    print(f"Regression gate 4 OK: gate forced ON reproduces frozen v0.3.0"
          f" spooky (seed 7 P={r['P']:.6f} W={r['W']:.6f}).")

    # --- Phase 0b: regression gate 5 — each gated arm forced ON, scale 1.0. ---
    forced = {
        "A": {"gated": True, "gate_mode": "d_level",
              "d_gate": float("-inf"), "gate_scale": 1.0},
        "B": {"gated": True, "gate_mode": "d_level",
              "d_gate": float("-inf"), "gate_scale": 1.0},
        "C": {"gated": True, "gate_mode": "variance",
              "gate_var": float("inf"), "gate_scale": 1.0},
        "P": {"gated": True, "gate_mode": "d_level",
              "d_gate": float("-inf"), "gate_scale": 1.0},
        "Q": {"gated": True, "gate_mode": "d_level",
              "d_gate": float("-inf"), "gate_scale": 1.0},
    }
    for arm, kw in forced.items():
        r = run_projection(7, MAIN_SRC, MAIN_WORLD, "empathy",
                           cascade=True, spooky=True, **kw)
        if (abs(r["P"] - FROZEN_P7_SPOOKY) > 1e-12
                or abs(r["W"] - FROZEN_W7_SPOOKY) > 1e-12):
            fail(f"gate 5 (arm {arm}): forced ON gives P={r['P']:.15f} "
                 f"W={r['W']:.15f}, frozen v0.3.0 spooky "
                 f"P={FROZEN_P7_SPOOKY:.15f} W={FROZEN_W7_SPOOKY:.15f}.")
        print(f"Regression gate 5 OK (arm {arm}): forced ON reproduces "
              f"frozen v0.3.0 spooky (seed 7 P={r['P']:.6f} "
              f"W={r['W']:.6f}).")

    # --- Phase 1: grid sweep, all three modes. ---
    for s_w in GRID:
        for mode in ("U", "P", "Q"):
            for seed in SEEDS:
                r = run_projection(seed, MAIN_SRC, s_w, "empathy",
                                   cascade=True, spooky=True,
                                   **mode_kwargs(mode, seed))
                store("empathy", seed, MAIN_SRC, s_w, r,
                      cascade=True, spooky=True, mode=mode)

    # --- Phase 0c: regression gates 7-8 (single runs, stored for record). ---
    r = run_projection(7, MAIN_SRC, 0.50, "empathy", cascade=True,
                       spooky=True, gated=True, gate_mode="variance",
                       gate_var=GATE_VAR, gate_scale=1.0)
    store("empathy", 7, MAIN_SRC, 0.50, r, cascade=True, spooky=True,
          mode="V")
    if (abs(r["P"] - FROZEN_V40_GATED_P7_050) > 1e-12
            or abs(r["W"] - FROZEN_V40_GATED_W7_050) > 1e-12):
        fail(f"gate 7: arm V seed 7 at 0.50 gives P={r['P']:.15f} "
             f"W={r['W']:.15f}, frozen v0.4.0 gated "
             f"P={FROZEN_V40_GATED_P7_050:.15f} "
             f"W={FROZEN_V40_GATED_W7_050:.15f}.")
    print(f"Regression gate 7 OK: arm V seed 7 at 0.50 reproduces frozen "
          f"v0.4.0 gated (P={r['P']:.6f} W={r['W']:.6f}).")
    for seed in SEEDS:
        r = run_projection(seed, MAIN_SRC, 0.50, "empathy", cascade=True,
                           spooky=True, gated=True, gate_mode="d_level",
                           d_gate=D_GATE, gate_scale=SCALE_B)
        store("empathy", seed, MAIN_SRC, 0.50, r, cascade=True,
              spooky=True, mode="Bpool")
    p8 = get("empathy", MAIN_SRC, 0.50, "P", cascade=True, spooky=True,
             mode="Bpool")
    w8 = get("empathy", MAIN_SRC, 0.50, "W", cascade=True, spooky=True,
             mode="Bpool")
    p8_7 = data[f"empathy|7|{MAIN_SRC}|{0.50}|g0.0|c1|s1|mBpool"]["P"]
    w8_7 = data[f"empathy|7|{MAIN_SRC}|{0.50}|g0.0|c1|s1|mBpool"]["W"]
    if (abs(p8 - FROZEN_V50_B_P50) > 1e-12
            or abs(w8 - FROZEN_V50_B_W50) > 1e-12
            or abs(p8_7 - FROZEN_V50_B_P7_050) > 1e-12
            or abs(w8_7 - FROZEN_V50_B_W7_050) > 1e-12):
        fail(f"gate 8: pooled-threshold Arm B reproduction gives mean "
             f"P={p8:.15f} W={w8:.15f}, seed 7 P={p8_7:.15f} "
             f"W={w8_7:.15f}; frozen v0.5.0 Arm B mean "
             f"P={FROZEN_V50_B_P50:.15f} W={FROZEN_V50_B_W50:.15f}, "
             f"seed 7 P={FROZEN_V50_B_P7_050:.15f} "
             f"W={FROZEN_V50_B_W7_050:.15f}.")
    print(f"Regression gate 8 OK: pooled-threshold run reproduces frozen "
          f"v0.5.0 Arm B (mean P={p8:.6f} W={w8:.6f}; seed 7 "
          f"P={p8_7:.6f} W={w8_7:.6f}).")

    with open("results_projection_v0.6.0_data.json", "w") as f:
        json.dump(data, f, indent=1, sort_keys=True)
    print(f"Projection v0.6.0 run done: {len(data)} runs.")

    # --- Regression gate 6, on the Phase 1 data. ---
    p7u = data[f"empathy|7|{MAIN_SRC}|{0.20}|g0.0|c1|s1|mU"]["P"]
    w7u = data[f"empathy|7|{MAIN_SRC}|{0.20}|g0.0|c1|s1|mU"]["W"]
    if (abs(p7u - FROZEN_P7_SPOOKY) > 1e-12
            or abs(w7u - FROZEN_W7_SPOOKY) > 1e-12):
        fail(f"gate 6a: ungated seed 7 at 0.20 gives P={p7u:.15f} "
             f"W={w7u:.15f}, frozen v0.4.0 ungated "
             f"P={FROZEN_P7_SPOOKY:.15f} W={FROZEN_W7_SPOOKY:.15f}.")
    print(f"Regression gate 6a OK: ungated seed 7 at 0.20 reproduces "
          f"frozen v0.4.0 ungated (P={p7u:.6f} W={w7u:.6f}).")
    p50u = get("empathy", MAIN_SRC, 0.50, "P", cascade=True, spooky=True,
               mode="U")
    w50u = get("empathy", MAIN_SRC, 0.50, "W", cascade=True, spooky=True,
               mode="U")
    if (abs(p50u - FROZEN_V40_UNGATED_P50) > 1e-12
            or abs(w50u - FROZEN_V40_UNGATED_W50) > 1e-12):
        fail(f"gate 6b: ungated 10-seed mean at 0.50 gives "
             f"P={p50u:.15f} W={w50u:.15f}, frozen v0.4.0 "
             f"P={FROZEN_V40_UNGATED_P50:.15f} "
             f"W={FROZEN_V40_UNGATED_W50:.15f}.")
    print(f"Regression gate 6b OK: ungated 10-seed mean at 0.50 reproduces "
          f"frozen v0.4.0 (P={p50u:.6f} W={w50u:.6f}).")

    # --- Helpers. ---
    def p_mean(mode, s_w):
        return get("empathy", MAIN_SRC, s_w, "P", cascade=True,
                   spooky=True, mode=mode)

    def pw(mode, s_w):
        return get("empathy", MAIN_SRC, s_w, "P+W", cascade=True,
                   spooky=True, mode=mode)

    def w_mean(mode, s_w):
        return get("empathy", MAIN_SRC, s_w, "W", cascade=True,
                   spooky=True, mode=mode)

    def duty_mean(mode, s_w):
        return get("empathy", MAIN_SRC, s_w, "duty", cascade=True,
                   spooky=True, mode=mode)

    def mgs_mean(mode, s_w):
        return get("empathy", MAIN_SRC, s_w, "mean_gate_scale",
                   cascade=True, spooky=True, mode=mode)

    def p_seeds(mode, s_w):
        return [data[f"empathy|{seed}|{MAIN_SRC}|{s_w}|g0.0|c1|s1"
                     f"|m{mode}"]["P"] for seed in SEEDS]

    def duty_seeds(mode, s_w):
        return [data[f"empathy|{seed}|{MAIN_SRC}|{s_w}|g0.0|c1|s1"
                     f"|m{mode}"]["duty"] for seed in SEEDS]

    def don_mean(mode, s_w):
        return get("empathy", MAIN_SRC, s_w, "d_on_mean", cascade=True,
                   spooky=True, mode=mode)

    def doff_mean(mode, s_w):
        return get("empathy", MAIN_SRC, s_w, "d_off_mean", cascade=True,
                   spooky=True, mode=mode)

    # --- Judged claims. ---
    n1 = p_mean("P", 0.50) - p_mean("U", 0.50) >= 0.05
    n2 = p_mean("P", 0.50) - FROZEN_V50_B_P50 >= 0.05
    n3 = pw("P", 0.50) - pw("U", 0.50) >= 0.03
    duties_p_050 = duty_seeds("P", 0.50)
    n4 = all(0.40 <= d <= 0.60 for d in duties_p_050)
    p_u = {s: p_mean("U", s) for s in FINE_GRID}
    p_p = {s: p_mean("P", s) for s in FINE_GRID}
    p_q = {s: p_mean("Q", s) for s in FINE_GRID}
    cliff_u, br_u = cliff_of(p_u, FINE_GRID)
    cliff_p, br_p = cliff_of(p_p, FINE_GRID)
    cliff_q, br_q = cliff_of(p_q, FINE_GRID)
    n5 = cliff_p - cliff_u >= 0.05
    n6 = ((p_mean("P", 0.50) - p_mean("U", 0.50))
          - (p_mean("P", 0.20) - p_mean("U", 0.20)) >= 0.05)

    print("\nP/W/P+W/duty/mean-drive per sigma_w "
          "(empathy+blend+spooky, cascades ON):")
    print("sigma_w | mode | P | W | P+W | D_src | duty | mgs | chain | rate")
    for s_w in GRID:
        for mode in ("U", "P", "Q"):
            cm = get("empathy", MAIN_SRC, s_w, "chain_mean", cascade=True,
                     spooky=True, mode=mode)
            cm_s = f"{cm:.3f}" if cm is not None else "none"
            print(f"{s_w:.2f} | {mode:4s} | "
                  f"{p_mean(mode, s_w):.3f} | "
                  f"{w_mean(mode, s_w):.3f} | "
                  f"{pw(mode, s_w):.3f} | "
                  f"{get('empathy', MAIN_SRC, s_w, 'd_src_mean', cascade=True, spooky=True, mode=mode):.4f} | "
                  f"{duty_mean(mode, s_w):.3f} | "
                  f"{mgs_mean(mode, s_w):.3f} | {cm_s} | "
                  f"{get('empathy', MAIN_SRC, s_w, 'eureka_rate', cascade=True, spooky=True, mode=mode):.2f}")
    print("\nPer-seed P at 0.50 (seed order 7, 21, 42, 3, 11, 13, 17, "
          "23, 29, 31):")
    for mode in ("U", "P", "Q"):
        ps = p_seeds(mode, 0.50)
        print(f"  {mode}: {[round(x, 3) for x in ps]} "
              f"({sum(1 for x in ps if x >= 0.60)}/10 >= 0.60)")
    print("  Frozen v0.5.0 Arm B per-seed P at 0.50: "
          "[0.605, 0.566, 0.021, 0.627, 0.311, 0.694, 0.588, 0.663, "
          "0.661, 0.484] (seed 42: 0.021).")
    print("\nPer-seed duty at 0.50:")
    for mode in ("P", "Q"):
        ds = duty_seeds(mode, 0.50)
        print(f"  {mode}: {[round(x, 3) for x in ds]} "
              f"(mean {sum(ds)/len(ds):.3f}, range {min(ds):.3f}-"
              f"{max(ds):.3f})")
    print(f"Duty at 0.20: P {duty_mean('P', 0.20):.3f}, "
          f"Q {duty_mean('Q', 0.20):.3f}; "
          f"at 0.70: P {duty_mean('P', 0.70):.3f}, "
          f"Q {duty_mean('Q', 0.70):.3f}.")
    print("\nMean D ON vs OFF at 0.50 (10-seed means):")
    for mode in ("P", "Q"):
        print(f"  {mode}: ON {don_mean(mode, 0.50):.4f}, "
              f"OFF {doff_mean(mode, 0.50):.4f}, "
              f"gap {don_mean(mode, 0.50) - doff_mean(mode, 0.50):+.4f}")
    print(f"\nCliffs (P crosses 0.60 downward, interpolated): "
          f"U {cliff_u:.3f} {br_u}, P {cliff_p:.3f} {br_p}, "
          f"Q {cliff_q:.3f} {br_q}. "
          f"Frozen ungated cliff {FROZEN_V40_CLIFF_U:.3f}.")

    print("\nScoreboard (bars frozen in prereg_v0.6.0.md):")
    print(f"N1 P-ungated P at 0.50 >= +0.05: "
          f"{p_mean('P', 0.50):.3f} - {p_mean('U', 0.50):.3f} = "
          f"{p_mean('P', 0.50) - p_mean('U', 0.50):+.3f}"
          f" -> {'PASS' if n1 else 'FAIL'}")
    print(f"N2 P - frozen v0.5.0 Arm B P at 0.50 >= +0.05: "
          f"{p_mean('P', 0.50):.3f} - {FROZEN_V50_B_P50:.3f} = "
          f"{p_mean('P', 0.50) - FROZEN_V50_B_P50:+.3f}"
          f" -> {'PASS' if n2 else 'FAIL'}")
    print(f"N3 P-ungated P+W at 0.50 >= +0.03: "
          f"{pw('P', 0.50):.3f} - {pw('U', 0.50):.3f} = "
          f"{pw('P', 0.50) - pw('U', 0.50):+.3f}"
          f" -> {'PASS' if n3 else 'FAIL'}")
    print(f"N4 per-seed duties P at 0.50 all in [0.40, 0.60]: "
          f"{[round(x, 3) for x in duties_p_050]}"
          f" -> {'PASS' if n4 else 'FAIL'}")
    print(f"N5 cliff P - U >= +0.05: "
          f"{cliff_p:.3f} - {cliff_u:.3f} = {cliff_p - cliff_u:+.3f}"
          f" -> {'PASS' if n5 else 'FAIL'}")
    print(f"N6 P gain 0.50 - 0.20 >= +0.05: "
          f"{(p_mean('P', 0.50) - p_mean('U', 0.50)):+.3f} - "
          f"{(p_mean('P', 0.20) - p_mean('U', 0.20)):+.3f} = "
          f"{(p_mean('P', 0.50) - p_mean('U', 0.50)) - (p_mean('P', 0.20) - p_mean('U', 0.20)):+.3f}"
          f" -> {'PASS' if n6 else 'FAIL'}")
    n_pass = sum([n1, n2, n3, n4, n5, n6])
    print(f"\nScore: {n_pass}/6 claims PASS.")


if __name__ == "__main__":
    main()
