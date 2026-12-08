# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Run the coherence-gated projection experiment, v0.4.0
(see prereg_v0.4.0.md). Extends v0.3.0; v0.1.0's, v0.2.0's and v0.3.0's
preregs, results and run scripts are untouched.

Gate: the drive is ON only while the source is steady — the variance of
D over the last 50 ticks is below GATE_VAR = 4.8905517883035454e-05
(the pooled median short-window variance from a source-only
calibration; see prereg). The world receives the intention in clear
bursts, not as a time average. Contrast: gated vs ungated, same
spooky+empathy+blend configuration, cascades ON, gamma 0, A = 0.02.
Cliff sweep: sigma_w in {0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70},
plus 0.20 for K6.

Main condition: source sigma 0.20, empathy+blend, drive A = 0.02,
gamma = 0, cascades ON, spooky ON. Regression gates (run aborts before
judging if any fails):
  1. source BOTH mean var ratio == frozen v0.2.0 calibrator value
     0.9158506620072608 within 1e-9 (gamma 0, cascade off, gate off).
  2. gamma 0, cascade off, gate off reproduces frozen v0.1.0 empathy
     P/W for seed 7 at the main condition within 1e-12.
  3. gamma 0, cascade ON, spooky OFF, gate off reproduces frozen v0.2.0
     empathy P/W for seed 7 at the main condition within 1e-12.
  4. gate forced ON (gated=True, gate_var=inf), cascade ON, spooky ON
     reproduces frozen v0.3.0 spooky empathy P/W for seed 7 at the main
     condition within 1e-12.
Judges K1-K6. Stdlib only.

Usage: python3 run_projection_v0.4.0.py (writes
results_projection_v0.4.0_data.json; redirect stdout to
results_projection_v0.4.0_raw.txt)
"""
import json
import sys

from projection import (DRIVE_A, GATE_K, GATE_VAR, load_reference,
                        run_projection)

SEEDS = (7, 21, 42, 3, 11, 13, 17, 23, 29, 31)
SIGMAS = (0.00, 0.05, 0.10, 0.15, 0.20, 0.30, 0.40)
SIGMAS_POS = tuple(s for s in SIGMAS if s > 0.0)
MAIN_SRC = 0.20
MAIN_WORLD = 0.20
FINE_GRID = (0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70)
FROZEN_RATIO_BOTH = 0.9158506620072608
FROZEN_P7 = 0.7308253922269918  # v0.1.0 empathy, seed 7, main condition
FROZEN_W7 = 0.841957478658132
FROZEN_P7_CASC = 0.742710110077931  # v0.2.0 empathy cascade ON, seed 7
FROZEN_W7_CASC = 0.8282418247383567
FROZEN_P7_SPOOKY = 0.7538153190229306  # v0.3.0 spooky, seed 7, main cond.
FROZEN_W7_SPOOKY = 0.8205925202488346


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
    print(f"Gate: K={GATE_K} ticks, GATE_VAR={GATE_VAR:.6e} (frozen median).")
    data = {}

    def store(cond, seed, s_src, s_w, r, gamma=0.0, cascade=False,
              spooky=False, gated=False, drive=None):
        key = (f"{cond}|{seed}|{s_src}|{s_w}|g{gamma}|c{int(cascade)}"
               f"|s{int(spooky)}|gt{int(gated)}")
        if drive is not None:
            key += f"|{drive}"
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
                     "gate_total_ticks": r["gate_total_ticks"]}

    def get(cond, s_src, s_w, field, gamma=0.0, cascade=False,
            spooky=False, gated=False, drive=None):
        vals = []
        for seed in SEEDS:
            key = (f"{cond}|{seed}|{s_src}|{s_w}|g{gamma}"
                   f"|c{int(cascade)}|s{int(spooky)}|gt{int(gated)}")
            if drive is not None:
                key += f"|{drive}"
            vals.append(data[key][field])
        return mean(vals)

    # --- Phase 0: regression gates (gamma 0, cascade off = v0.1.0). ---
    for seed in SEEDS:
        for s_src in SIGMAS:
            r = run_projection(seed, s_src, MAIN_WORLD, "empathy")
            store("empathy", seed, s_src, MAIN_WORLD, r)
    ratios = []
    for s in SIGMAS_POS:
        vb = mean([data[f"empathy|{seed}|{s}|{MAIN_WORLD}|g0.0|c0|s0|gt0"]
                   ["d_src_var"] for seed in SEEDS])
        vo = mean([ref[f"{seed}|{s}"]["var"] for seed in SEEDS])
        ratios.append(vb / vo)
    mean_ratio = mean(ratios)
    if abs(mean_ratio - FROZEN_RATIO_BOTH) > 1e-9:
        print(f"REGRESSION GATE 1 FAILED: source BOTH ratio {mean_ratio:.6f}"
              f" != frozen v0.2.0 {FROZEN_RATIO_BOTH}. Aborting before"
              " judging.", file=sys.stderr)
        sys.exit(1)
    print(f"Regression gate 1 OK: source BOTH ratio {mean_ratio:.4f} =="
          f" frozen v0.2.0 {FROZEN_RATIO_BOTH}.")
    p7 = data[f"empathy|7|{MAIN_SRC}|{MAIN_WORLD}|g0.0|c0|s0|gt0"]["P"]
    w7 = data[f"empathy|7|{MAIN_SRC}|{MAIN_WORLD}|g0.0|c0|s0|gt0"]["W"]
    if abs(p7 - FROZEN_P7) > 1e-12 or abs(w7 - FROZEN_W7) > 1e-12:
        print(f"REGRESSION GATE 2 FAILED: gamma 0, cascade off gives"
              f" P={p7:.15f} W={w7:.15f}, frozen v0.1.0 P={FROZEN_P7:.15f}"
              f" W={FROZEN_W7:.15f}. Aborting before judging.",
              file=sys.stderr)
        sys.exit(1)
    print(f"Regression gate 2 OK: gamma 0, cascade off reproduces frozen"
          f" v0.1.0 (seed 7 P={p7:.6f} W={w7:.6f}).")
    r = run_projection(7, MAIN_SRC, MAIN_WORLD, "empathy", cascade=True)
    store("empathy", 7, MAIN_SRC, MAIN_WORLD, r, cascade=True)
    p7c = data[f"empathy|7|{MAIN_SRC}|{MAIN_WORLD}|g0.0|c1|s0|gt0"]["P"]
    w7c = data[f"empathy|7|{MAIN_SRC}|{MAIN_WORLD}|g0.0|c1|s0|gt0"]["W"]
    if abs(p7c - FROZEN_P7_CASC) > 1e-12 or abs(w7c - FROZEN_W7_CASC) > 1e-12:
        print(f"REGRESSION GATE 3 FAILED: gamma 0, cascade ON, spooky OFF"
              f" gives P={p7c:.15f} W={w7c:.15f}, frozen v0.2.0"
              f" P={FROZEN_P7_CASC:.15f} W={FROZEN_W7_CASC:.15f}."
              " Aborting before judging.", file=sys.stderr)
        sys.exit(1)
    print(f"Regression gate 3 OK: gamma 0, cascade ON, spooky OFF"
          f" reproduces frozen v0.2.0 (seed 7 P={p7c:.6f} W={w7c:.6f}).")
    r = run_projection(7, MAIN_SRC, MAIN_WORLD, "empathy", cascade=True,
                       spooky=True, gated=True, gate_var=float("inf"))
    if (abs(r["P"] - FROZEN_P7_SPOOKY) > 1e-12
            or abs(r["W"] - FROZEN_W7_SPOOKY) > 1e-12):
        print(f"REGRESSION GATE 4 FAILED: gate forced ON gives"
              f" P={r['P']:.15f} W={r['W']:.15f}, frozen v0.3.0 spooky"
              f" P={FROZEN_P7_SPOOKY:.15f} W={FROZEN_W7_SPOOKY:.15f}."
              " Aborting before judging.", file=sys.stderr)
        sys.exit(1)
    print(f"Regression gate 4 OK: gate forced ON reproduces frozen v0.3.0"
          f" spooky (seed 7 P={r['P']:.6f} W={r['W']:.6f}).")

    # --- Phase 1: fine cliff sweep, gated vs ungated (spooky). ---
    for s_w in list(FINE_GRID) + [0.20]:
        for gated in (False, True):
            for seed in SEEDS:
                r = run_projection(seed, MAIN_SRC, s_w, "empathy",
                                   cascade=True, spooky=True, gated=gated,
                                   gate_var=GATE_VAR if gated else None)
                store("empathy", seed, MAIN_SRC, s_w, r,
                      cascade=True, spooky=True, gated=gated)

    with open("results_projection_v0.4.0_data.json", "w") as f:
        json.dump(data, f, indent=1, sort_keys=True)
    print(f"Projection v0.4.0 run done: {len(data)} runs.")

    # --- Helpers. ---
    def p_mean(gated, s_w):
        return get("empathy", MAIN_SRC, s_w, "P", cascade=True,
                   spooky=True, gated=gated)

    def pw(gated, s_w):
        return get("empathy", MAIN_SRC, s_w, "P+W", cascade=True,
                   spooky=True, gated=gated)

    def w_mean(gated, s_w):
        return get("empathy", MAIN_SRC, s_w, "W", cascade=True,
                   spooky=True, gated=gated)

    def duty_mean(s_w):
        return get("empathy", MAIN_SRC, s_w, "duty", cascade=True,
                   spooky=True, gated=True)

    def p_seeds(gated, s_w):
        return [data[f"empathy|{seed}|{MAIN_SRC}|{s_w}|g0.0|c1|s1"
                     f"|gt{1 if gated else 0}"]["P"] for seed in SEEDS]

    def duty_seeds(s_w):
        return [data[f"empathy|{seed}|{MAIN_SRC}|{s_w}|g0.0|c1|s1|gt1"]
                ["duty"] for seed in SEEDS]

    # --- Judged claims. ---
    k1 = p_mean(True, 0.50) - p_mean(False, 0.50) >= 0.10
    k2 = pw(True, 0.50) - pw(False, 0.50) >= 0.05
    p_g = {s: p_mean(True, s) for s in FINE_GRID}
    p_u = {s: p_mean(False, s) for s in FINE_GRID}
    cliff_g, br_g = cliff_of(p_g, FINE_GRID)
    cliff_u, br_u = cliff_of(p_u, FINE_GRID)
    k3 = cliff_g - cliff_u >= 0.05
    d_050 = duty_mean(0.50)
    k4 = 0.20 <= d_050 <= 0.80
    k5 = w_mean(True, 0.50) >= 0.70
    k6 = ((p_mean(True, 0.50) - p_mean(False, 0.50))
          - (p_mean(True, 0.20) - p_mean(False, 0.20)) >= 0.05)

    print("\nP/W/P+W/duty per sigma_w (empathy+blend+spooky, cascades ON):")
    print("sigma_w | mode | P | W | P+W | D_src | duty | chain | rate")
    for s_w in list(FINE_GRID) + [0.20]:
        for gated in (False, True):
            mode = "gated" if gated else "ungated"
            cm = get("empathy", MAIN_SRC, s_w, "chain_mean", cascade=True,
                     spooky=True, gated=gated)
            cm_s = f"{cm:.3f}" if cm is not None else "none"
            du = get("empathy", MAIN_SRC, s_w, "duty", cascade=True,
                     spooky=True, gated=gated)
            print(f"{s_w:.2f} | {mode:7s} | "
                  f"{p_mean(gated, s_w):.3f} | "
                  f"{w_mean(gated, s_w):.3f} | "
                  f"{pw(gated, s_w):.3f} | "
                  f"{get('empathy', MAIN_SRC, s_w, 'd_src_mean', cascade=True, spooky=True, gated=gated):.4f} | "
                  f"{du:.3f} | {cm_s} | "
                  f"{get('empathy', MAIN_SRC, s_w, 'eureka_rate', cascade=True, spooky=True, gated=gated):.2f}")
    print("\nK1/K6 per-seed P:")
    print(f"sigma_w 0.50 ungated: {[round(x, 3) for x in p_seeds(False, 0.50)]}")
    print(f"sigma_w 0.50 gated:   {[round(x, 3) for x in p_seeds(True, 0.50)]}")
    print(f"sigma_w 0.20 ungated: {[round(x, 3) for x in p_seeds(False, 0.20)]}")
    print(f"sigma_w 0.20 gated:   {[round(x, 3) for x in p_seeds(True, 0.20)]}")
    print(f"\nDuty per seed at 0.50 (gated): "
          f"{[round(x, 3) for x in duty_seeds(0.50)]} "
          f"(mean {d_050:.3f}, range {min(duty_seeds(0.50)):.3f}-"
          f"{max(duty_seeds(0.50)):.3f})")
    print(f"Duty at 0.20 (gated): {duty_mean(0.20):.3f}; "
          f"at 0.70 (gated): {duty_mean(0.70):.3f}.")
    print(f"\nCliffs (P crosses 0.60 downward, interpolated): "
          f"ungated {cliff_u:.3f} {br_u}, gated {cliff_g:.3f} {br_g}.")

    print("\nScoreboard (bars frozen in prereg_v0.4.0.md):")
    print(f"K1 gated-ungated P at 0.50 >= +0.10: "
          f"{p_mean(True, 0.50):.3f} - {p_mean(False, 0.50):.3f} = "
          f"{p_mean(True, 0.50) - p_mean(False, 0.50):+.3f}"
          f" -> {'PASS' if k1 else 'FAIL'}")
    print(f"K2 gated-ungated P+W at 0.50 >= +0.05: "
          f"{pw(True, 0.50):.3f} - {pw(False, 0.50):.3f} = "
          f"{pw(True, 0.50) - pw(False, 0.50):+.3f}"
          f" -> {'PASS' if k2 else 'FAIL'}")
    print(f"K3 cliff gated - ungated >= +0.05: "
          f"{cliff_g:.3f} - {cliff_u:.3f} = {cliff_g - cliff_u:+.3f}"
          f" -> {'PASS' if k3 else 'FAIL'}")
    print(f"K4 mean duty at 0.50 in [0.20, 0.80]: {d_050:.3f}"
          f" -> {'PASS' if k4 else 'FAIL'}")
    print(f"K5 W gated at 0.50 >= 0.70: {w_mean(True, 0.50):.3f}"
          f" -> {'PASS' if k5 else 'FAIL'}")
    print(f"K6 gate gain 0.50 - 0.20 >= +0.05: "
          f"{(p_mean(True, 0.50) - p_mean(False, 0.50)):+.3f} - "
          f"{(p_mean(True, 0.20) - p_mean(False, 0.20)):+.3f} = "
          f"{(p_mean(True, 0.50) - p_mean(False, 0.50)) - (p_mean(True, 0.20) - p_mean(False, 0.20)):+.3f}"
          f" -> {'PASS' if k6 else 'FAIL'}")
    n_pass = sum([k1, k2, k3, k4, k5, k6])
    print(f"\nScore: {n_pass}/6 claims PASS.")


if __name__ == "__main__":
    main()
