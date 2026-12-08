# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Run the D-level gate and budget-preserving gating experiment, v0.5.0
(see prereg_v0.5.0.md). Extends v0.4.0; v0.1.0's, v0.2.0's, v0.3.0's
and v0.4.0's preregs, results and run scripts are untouched.

Three arms, same spooky+empathy+blend configuration, cascades ON,
gamma 0, A = 0.02 (mean), source sigma 0.20:
  U (ungated) - no gate.
  A (D-level, scale 1.0) - drive ON only while the source's current D
      is above D_GATE = 0.9463587583991173 (pooled median D, source-only
      calibration; see prereg).
  B (D-level, scale 2.0) - Arm A with the drive scaled 1/0.500 when ON,
      so the time-averaged drive equals A at the calibration duty.
  C (variance, scale 2.0) - the v0.4.0 variance gate (GATE_VAR) with
      the drive scaled 2.0 when ON.
  V (variance, scale 1.0) - the v0.4.0 gate unchanged, re-measured as a
      refactor-reproduction check (diagnostic arm, not judged).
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
     v0.3.0 spooky empathy P/W for seed 7 within 1e-12 (A/B with
     d_gate=-inf, C with gate_var=inf).
  6. NEW: the ungated arm reproduces the frozen v0.4.0 ungated values
     (seed 7 at 0.20; 10-seed mean P/W at 0.50) within 1e-12.
  7. NEW: arm V reproduces the frozen v0.4.0 gated seed-7 P/W at 0.50
     within 1e-12.
Judges M1-M6. Stdlib only.

Usage: python3 run_projection_v0.5.0.py (writes
results_projection_v0.5.0_data.json; redirect stdout to
results_projection_v0.5.0_raw.txt)
"""
import json
import sys

from projection import (D_GATE, DRIVE_A, GATE_K, GATE_VAR, SCALE_B,
                        SCALE_C, load_reference, run_projection)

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
FROZEN_V40_CLIFF_U = 0.478  # v0.4.0 ungated cliff (interpolated)

# mode -> kwargs for run_projection (all empathy+blend+spooky, cascades ON)
MODES = {
    "U": {"gated": False},
    "A": {"gated": True, "gate_mode": "d_level", "d_gate": D_GATE,
          "gate_scale": 1.0},
    "B": {"gated": True, "gate_mode": "d_level", "d_gate": D_GATE,
          "gate_scale": SCALE_B},
    "C": {"gated": True, "gate_mode": "variance", "gate_var": GATE_VAR,
          "gate_scale": SCALE_C},
    "V": {"gated": True, "gate_mode": "variance", "gate_var": GATE_VAR,
          "gate_scale": 1.0},
}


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
    print(f"D-level gate: D_GATE={D_GATE!r} (frozen pooled median D); "
          f"SCALE_B={SCALE_B}, SCALE_C={SCALE_C}.")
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

    # --- Phase 1: grid sweep, all five modes. ---
    for s_w in GRID:
        for mode, kw in MODES.items():
            for seed in SEEDS:
                r = run_projection(seed, MAIN_SRC, s_w, "empathy",
                                   cascade=True, spooky=True, **kw)
                store("empathy", seed, MAIN_SRC, s_w, r,
                      cascade=True, spooky=True, mode=mode)

    with open("results_projection_v0.5.0_data.json", "w") as f:
        json.dump(data, f, indent=1, sort_keys=True)
    print(f"Projection v0.5.0 run done: {len(data)} runs.")

    # --- Phase 0c: regression gates 6-7, on the Phase 1 data. ---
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
    p7v = data[f"empathy|7|{MAIN_SRC}|{0.50}|g0.0|c1|s1|mV"]["P"]
    w7v = data[f"empathy|7|{MAIN_SRC}|{0.50}|g0.0|c1|s1|mV"]["W"]
    if (abs(p7v - FROZEN_V40_GATED_P7_050) > 1e-12
            or abs(w7v - FROZEN_V40_GATED_W7_050) > 1e-12):
        fail(f"gate 7: arm V seed 7 at 0.50 gives P={p7v:.15f} "
             f"W={w7v:.15f}, frozen v0.4.0 gated "
             f"P={FROZEN_V40_GATED_P7_050:.15f} "
             f"W={FROZEN_V40_GATED_W7_050:.15f}.")
    print(f"Regression gate 7 OK: arm V seed 7 at 0.50 reproduces frozen "
          f"v0.4.0 gated (P={p7v:.6f} W={w7v:.6f}).")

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
    m1 = p_mean("B", 0.50) - p_mean("U", 0.50) >= 0.05
    m2 = pw("B", 0.50) - pw("U", 0.50) >= 0.03
    m3 = p_mean("A", 0.50) - FROZEN_V40_GATED_P50 >= 0.05
    m4 = p_mean("C", 0.50) - FROZEN_V40_GATED_P50 >= 0.05
    p_u = {s: p_mean("U", s) for s in FINE_GRID}
    p_b = {s: p_mean("B", s) for s in FINE_GRID}
    p_a = {s: p_mean("A", s) for s in FINE_GRID}
    p_c = {s: p_mean("C", s) for s in FINE_GRID}
    cliff_u, br_u = cliff_of(p_u, FINE_GRID)
    cliff_b, br_b = cliff_of(p_b, FINE_GRID)
    cliff_a, br_a = cliff_of(p_a, FINE_GRID)
    cliff_c, br_c = cliff_of(p_c, FINE_GRID)
    m5 = cliff_b - cliff_u >= 0.05
    m6 = ((p_mean("B", 0.50) - p_mean("U", 0.50))
          - (p_mean("B", 0.20) - p_mean("U", 0.20)) >= 0.05)

    print("\nP/W/P+W/duty/mean-drive per sigma_w "
          "(empathy+blend+spooky, cascades ON):")
    print("sigma_w | mode | P | W | P+W | D_src | duty | mgs | chain | rate")
    for s_w in GRID:
        for mode in ("U", "A", "B", "C", "V"):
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
    print("\nPer-seed P at 0.50:")
    for mode in ("U", "A", "B", "C"):
        ps = p_seeds(mode, 0.50)
        print(f"  {mode}: {[round(x, 3) for x in ps]} "
              f"({sum(1 for x in ps if x >= 0.60)}/10 >= 0.60)")
    print("\nPer-seed duty at 0.50:")
    for mode in ("A", "B", "C"):
        ds = duty_seeds(mode, 0.50)
        print(f"  {mode}: {[round(x, 3) for x in ds]} "
              f"(mean {sum(ds)/len(ds):.3f}, range {min(ds):.3f}-"
              f"{max(ds):.3f})")
    print(f"Duty at 0.20: A {duty_mean('A', 0.20):.3f}, "
          f"B {duty_mean('B', 0.20):.3f}, C {duty_mean('C', 0.20):.3f}; "
          f"at 0.70: A {duty_mean('A', 0.70):.3f}, "
          f"B {duty_mean('B', 0.70):.3f}, C {duty_mean('C', 0.70):.3f}.")
    print("\nMean D ON vs OFF at 0.50 (10-seed means):")
    for mode in ("A", "B", "C"):
        print(f"  {mode}: ON {don_mean(mode, 0.50):.4f}, "
              f"OFF {doff_mean(mode, 0.50):.4f}, "
              f"gap {don_mean(mode, 0.50) - doff_mean(mode, 0.50):+.4f}")
    print(f"\nCliffs (P crosses 0.60 downward, interpolated): "
          f"U {cliff_u:.3f} {br_u}, A {cliff_a:.3f} {br_a}, "
          f"B {cliff_b:.3f} {br_b}, C {cliff_c:.3f} {br_c}. "
          f"Frozen ungated cliff {FROZEN_V40_CLIFF_U:.3f}.")

    print("\nScoreboard (bars frozen in prereg_v0.5.0.md):")
    print(f"M1 B-ungated P at 0.50 >= +0.05: "
          f"{p_mean('B', 0.50):.3f} - {p_mean('U', 0.50):.3f} = "
          f"{p_mean('B', 0.50) - p_mean('U', 0.50):+.3f}"
          f" -> {'PASS' if m1 else 'FAIL'}")
    print(f"M2 B-ungated P+W at 0.50 >= +0.03: "
          f"{pw('B', 0.50):.3f} - {pw('U', 0.50):.3f} = "
          f"{pw('B', 0.50) - pw('U', 0.50):+.3f}"
          f" -> {'PASS' if m2 else 'FAIL'}")
    print(f"M3 A - frozen v0.4.0 gated P at 0.50 >= +0.05: "
          f"{p_mean('A', 0.50):.3f} - {FROZEN_V40_GATED_P50:.3f} = "
          f"{p_mean('A', 0.50) - FROZEN_V40_GATED_P50:+.3f}"
          f" -> {'PASS' if m3 else 'FAIL'}")
    print(f"M4 C - frozen v0.4.0 gated P at 0.50 >= +0.05: "
          f"{p_mean('C', 0.50):.3f} - {FROZEN_V40_GATED_P50:.3f} = "
          f"{p_mean('C', 0.50) - FROZEN_V40_GATED_P50:+.3f}"
          f" -> {'PASS' if m4 else 'FAIL'}")
    print(f"M5 cliff B - U >= +0.05: "
          f"{cliff_b:.3f} - {cliff_u:.3f} = {cliff_b - cliff_u:+.3f}"
          f" -> {'PASS' if m5 else 'FAIL'}")
    print(f"M6 B gain 0.50 - 0.20 >= +0.05: "
          f"{(p_mean('B', 0.50) - p_mean('U', 0.50)):+.3f} - "
          f"{(p_mean('B', 0.20) - p_mean('U', 0.20)):+.3f} = "
          f"{(p_mean('B', 0.50) - p_mean('U', 0.50)) - (p_mean('B', 0.20) - p_mean('U', 0.20)):+.3f}"
          f" -> {'PASS' if m6 else 'FAIL'}")
    n_pass = sum([m1, m2, m3, m4, m5, m6])
    print(f"\nScore: {n_pass}/6 claims PASS.")


if __name__ == "__main__":
    main()
