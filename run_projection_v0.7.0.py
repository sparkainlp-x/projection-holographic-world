# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Run the continuous amplitude modulation experiment, v0.7.0
(see prereg_v0.7.0.md). Extends v0.6.0; v0.1.0's, v0.2.0's, v0.3.0's,
v0.4.0's, v0.5.0's and v0.6.0's preregs, results and run scripts are
untouched.

Two variants, same spooky+empathy+blend configuration, cascades ON,
gamma 0, A = 0.02 (mean), source sigma 0.20. NO gate in any arm:
  U (ungated) - no modulation.
  M1 (drive proportional to D) - final per-site drive multiplied by
      D(t) / MOD_MEAN_PER_SEED[seed] (linear, weak contrast ~1.04x).
  M2 (drive proportional to rank of D) - final per-site drive
      multiplied by 2 * midrank of D(t) within the seed's own
      calibration distribution (full contrast, 3.0x above vs below
      the median).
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
  5. EACH gated arm forced ON with scale 1.0 reproduces the frozen
     v0.3.0 spooky empathy P/W for seed 7 within 1e-12 (A/B as in
     v0.5.0 with d_gate=-inf, C with gate_var=inf, and arms P/Q with
     d_gate=-inf).
  6. the ungated arm reproduces the frozen v0.4.0 ungated values
     (seed 7 at 0.20; 10-seed mean P/W at 0.50) within 1e-12.
  7. arm V reproduces the frozen v0.4.0 gated seed-7 P/W at 0.50
     within 1e-12.
  8. the per-seed gate run with a POOLED threshold (d_gate = D_GATE,
     scale 2.0) reproduces the frozen v0.5.0 Arm B values within 1e-12
     (10-seed mean P/W at 0.50 and seed-7 P/W at 0.50).
  9. NEW: each modulation variant with its weight frozen to a constant
     (override 1.0) reproduces the frozen v0.3.0 spooky empathy P/W
     for seed 7 at the main condition within 1e-12.
  Calibration verification (before judging): the recomputed
  calibration reproduces the frozen per-seed medians
  (D_GATE_PER_SEED), per-seed means (MOD_MEAN_PER_SEED) and the
  pooled median (D_GATE).
Judges O1-O6. Stdlib only.

Usage: python3 run_projection_v0.7.0.py (writes
results_projection_v0.7.0_data.json; redirect stdout to
results_projection_v0.7.0_raw.txt)
"""
import json
import sys

from projection import (D_GATE, D_GATE_PER_SEED, DRIVE_A, GATE_K,
                        GATE_VAR, MOD_MEAN_PER_SEED, SCALE_B, SCALE_C,
                        SCALE_P, calibrate_d_distribution, load_reference,
                        run_projection)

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
FROZEN_V40_CLIFF_U = 0.478  # v0.4.0/v0.5.0/v0.6.0 ungated cliff
FROZEN_V50_B_P50 = 0.5220163015309199  # v0.5.0 Arm B mean P at 0.50
FROZEN_V50_B_W50 = 0.7174194153809561
FROZEN_V50_B_P7_050 = 0.6054428080844207
FROZEN_V50_B_W7_050 = 0.6501716049906606
FROZEN_V60_P_P50 = 0.5708618945040917  # v0.6.0 Arm P mean P at 0.50
FROZEN_V60_P_P42_050 = 0.5173999050593043  # v0.6.0 Arm P, seed 42, 0.50
FROZEN_V60_U_P42_050 = 0.5164610264118957  # v0.6.0 ungated, seed 42, 0.50


def mean(xs):
    return sum(xs) / len(xs)


def median(xs):
    s = sorted(xs)
    n = len(s)
    return (s[n // 2 - 1] + s[n // 2]) / 2.0 if n % 2 == 0 else s[n // 2]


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

    # --- Phase -1: calibration (source-only; no P/W consulted). ---
    calib = {}
    pooled = []
    for seed in SEEDS:
        calib[seed] = calibrate_d_distribution(seed, MAIN_SRC)
        pooled.extend(calib[seed]["sorted"])
    for seed in SEEDS:
        if abs(calib[seed]["median"] - D_GATE_PER_SEED[seed]) > 1e-12:
            print(f"CALIBRATION FAILED: seed {seed} median "
                  f"{calib[seed]['median']:.16f} != frozen "
                  f"{D_GATE_PER_SEED[seed]:.16f}. Aborting.",
                  file=sys.stderr)
            sys.exit(1)
        if abs(calib[seed]["mean"] - MOD_MEAN_PER_SEED[seed]) > 1e-12:
            print(f"CALIBRATION FAILED: seed {seed} mean "
                  f"{calib[seed]['mean']:.16f} != frozen "
                  f"{MOD_MEAN_PER_SEED[seed]:.16f}. Aborting.",
                  file=sys.stderr)
            sys.exit(1)
    if abs(median(pooled) - D_GATE) > 1e-12:
        print(f"CALIBRATION FAILED: pooled median {median(pooled):.16f} "
              f"!= frozen D_GATE {D_GATE:.16f}. Aborting.",
              file=sys.stderr)
        sys.exit(1)
    print("Calibration verified: per-seed medians reproduce "
          "D_GATE_PER_SEED, per-seed means reproduce MOD_MEAN_PER_SEED, "
          f"pooled median reproduces D_GATE ({D_GATE:.16f}).")
    print("Per-seed mean D: "
          + ", ".join(f"{s}:{calib[s]['mean']:.4f}" for s in SEEDS) + ".")
    print("Per-seed min D: "
          + ", ".join(f"{s}:{calib[s]['min']:.4f}" for s in SEEDS) + ".")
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
                     "var_off_mean": r["var_off_mean"],
                     "mod_mean_weight": r["mod_mean_weight"],
                     "mod_weight_hi": r["mod_weight_hi"],
                     "mod_weight_lo": r["mod_weight_lo"],
                     "mod_contrast": r["mod_contrast"],
                     "mod_weight_min": r["mod_weight_min"],
                     "mod_weight_max": r["mod_weight_max"]}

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

    def mode_kwargs(mode, seed):
        """run_projection kwargs for a mode. All empathy+blend+spooky,
        cascades ON. The modulated arms pass this seed's calibration."""
        if mode == "U":
            return {}
        if mode == "M1":
            return {"mod_mode": "linear", "mod_calib": calib[seed]}
        if mode == "M2":
            return {"mod_mode": "rank", "mod_calib": calib[seed]}
        raise ValueError(f"unknown mode {mode!r}")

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

    # --- Phase 0c: regression gate 9 — each variant, weight frozen to 1.0. ---
    for variant in ("linear", "rank"):
        r = run_projection(7, MAIN_SRC, MAIN_WORLD, "empathy",
                           cascade=True, spooky=True, mod_mode=variant,
                           mod_override=1.0)
        if (abs(r["P"] - FROZEN_P7_SPOOKY) > 1e-12
                or abs(r["W"] - FROZEN_W7_SPOOKY) > 1e-12):
            fail(f"gate 9 ({variant}): constant weight 1.0 gives "
                 f"P={r['P']:.15f} W={r['W']:.15f}, frozen v0.3.0 "
                 f"spooky P={FROZEN_P7_SPOOKY:.15f} "
                 f"W={FROZEN_W7_SPOOKY:.15f}.")
        print(f"Regression gate 9 OK ({variant}): constant weight 1.0 "
              f"reproduces frozen v0.3.0 spooky (seed 7 P={r['P']:.6f} "
              f"W={r['W']:.6f}).")

    # --- Phase 1: grid sweep, all three modes. ---
    for s_w in GRID:
        for mode in ("U", "M1", "M2"):
            for seed in SEEDS:
                r = run_projection(seed, MAIN_SRC, s_w, "empathy",
                                   cascade=True, spooky=True,
                                   **mode_kwargs(mode, seed))
                store("empathy", seed, MAIN_SRC, s_w, r,
                      cascade=True, spooky=True, mode=mode)

    # --- Phase 0d: regression gates 7-8 (single runs, stored for record). ---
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

    with open("results_projection_v0.7.0_data.json", "w") as f:
        json.dump(data, f, indent=1, sort_keys=True)
    print(f"Projection v0.7.0 run done: {len(data)} runs.")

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

    def mw_mean(mode, s_w):
        if mode == "U":
            return None  # ungated runs carry no modulation diagnostics
        return get("empathy", MAIN_SRC, s_w, "mod_mean_weight",
                   cascade=True, spooky=True, mode=mode)

    def contrast_mean(mode, s_w):
        if mode == "U":
            return None  # ungated runs carry no modulation diagnostics
        return get("empathy", MAIN_SRC, s_w, "mod_contrast",
                   cascade=True, spooky=True, mode=mode)

    def p_seeds(mode, s_w):
        return [data[f"empathy|{seed}|{MAIN_SRC}|{s_w}|g0.0|c1|s1"
                     f"|m{mode}"]["P"] for seed in SEEDS]

    # --- Better variant (frozen by the O1/O2 outcome at 0.50). ---
    better = ("M1" if p_mean("M1", 0.50) >= p_mean("M2", 0.50) else "M2")

    # --- Judged claims. ---
    o1 = p_mean("M1", 0.50) - p_mean("U", 0.50) >= 0.05
    o2 = p_mean("M2", 0.50) - p_mean("U", 0.50) >= 0.05
    o3 = p_mean("M2", 0.50) - p_mean("M1", 0.50) >= 0.02
    o4 = pw(better, 0.50) - pw("U", 0.50) >= 0.03
    p_u = {s: p_mean("U", s) for s in FINE_GRID}
    p_m1 = {s: p_mean("M1", s) for s in FINE_GRID}
    p_m2 = {s: p_mean("M2", s) for s in FINE_GRID}
    cliff_u, br_u = cliff_of(p_u, FINE_GRID)
    cliff_m1, br_m1 = cliff_of(p_m1, FINE_GRID)
    cliff_m2, br_m2 = cliff_of(p_m2, FINE_GRID)
    cliff_b = cliff_m1 if better == "M1" else cliff_m2
    o5 = cliff_b - cliff_u >= 0.05
    o6 = ((p_mean(better, 0.50) - p_mean("U", 0.50))
          - (p_mean(better, 0.20) - p_mean("U", 0.20)) >= 0.05)

    print("\nP/W/P+W/mean-weight/contrast per sigma_w "
          "(empathy+blend+spooky, cascades ON):")
    print("sigma_w | mode | P | W | P+W | D_src | meanW | contrast | "
          "chain | rate")
    for s_w in GRID:
        for mode in ("U", "M1", "M2"):
            cm = get("empathy", MAIN_SRC, s_w, "chain_mean", cascade=True,
                     spooky=True, mode=mode)
            cm_s = f"{cm:.3f}" if cm is not None else "none"
            mw = mw_mean(mode, s_w)
            mw_s = f"{mw:.4f}" if mw is not None else "none"
            ct = contrast_mean(mode, s_w)
            ct_s = f"{ct:.3f}" if ct is not None else "none"
            print(f"{s_w:.2f} | {mode:4s} | "
                  f"{p_mean(mode, s_w):.3f} | "
                  f"{w_mean(mode, s_w):.3f} | "
                  f"{pw(mode, s_w):.3f} | "
                  f"{get('empathy', MAIN_SRC, s_w, 'd_src_mean', cascade=True, spooky=True, mode=mode):.4f} | "
                  f"{mw_s} | {ct_s} | {cm_s} | "
                  f"{get('empathy', MAIN_SRC, s_w, 'eureka_rate', cascade=True, spooky=True, mode=mode):.2f}")
    print("\nPer-seed P at 0.50 (seed order 7, 21, 42, 3, 11, 13, 17, "
          "23, 29, 31):")
    for mode in ("U", "M1", "M2"):
        ps = p_seeds(mode, 0.50)
        print(f"  {mode}: {[round(x, 3) for x in ps]} "
              f"({sum(1 for x in ps if x >= 0.60)}/10 >= 0.60)")
    print(f"  Frozen v0.6.0 Arm P per-seed P at 0.50 is not stored "
          f"per-seed here; Arm P mean 0.571, seed 42 "
          f"{FROZEN_V60_P_P42_050:.3f} (ungated seed 42 "
          f"{FROZEN_V60_U_P42_050:.3f}).")
    print("\nRealized contrast at 0.50 (mean weight above vs below the "
          "calibration median):")
    for mode in ("M1", "M2"):
        hi = get("empathy", MAIN_SRC, 0.50, "mod_weight_hi", cascade=True,
                 spooky=True, mode=mode)
        lo = get("empathy", MAIN_SRC, 0.50, "mod_weight_lo", cascade=True,
                 spooky=True, mode=mode)
        wmin = min(data[f"empathy|{seed}|{MAIN_SRC}|{0.50}|g0.0|c1|s1"
                        f"|m{mode}"]["mod_weight_min"] for seed in SEEDS)
        wmax = max(data[f"empathy|{seed}|{MAIN_SRC}|{0.50}|g0.0|c1|s1"
                        f"|m{mode}"]["mod_weight_max"] for seed in SEEDS)
        print(f"  {mode}: hi {hi:.4f}, lo {lo:.4f}, ratio "
              f"{contrast_mean(mode, 0.50):.3f}, weight range over seeds "
              f"{wmin:.4f}-{wmax:.4f}")
    print(f"\nMean weight (must be 1.000) at 0.50: M1 "
          f"{mw_mean('M1', 0.50):.6f}, M2 {mw_mean('M2', 0.50):.6f}; "
          f"at 0.20: M1 {mw_mean('M1', 0.20):.6f}, M2 "
          f"{mw_mean('M2', 0.20):.6f}; at 0.70: M1 "
          f"{mw_mean('M1', 0.70):.6f}, M2 {mw_mean('M2', 0.70):.6f}.")
    print(f"\nCliffs (P crosses 0.60 downward, interpolated): "
          f"U {cliff_u:.3f} {br_u}, M1 {cliff_m1:.3f} {br_m1}, "
          f"M2 {cliff_m2:.3f} {br_m2}. "
          f"Frozen ungated cliff {FROZEN_V40_CLIFF_U:.3f}. "
          f"Better variant: {better}.")
    print(f"\nMean D during high-weight vs low-weight ticks for M2 at "
          f"0.50 (construction check):")
    print(f"  M2 weight tracks D by construction (rank of D); "
          f"D_src mean {get('empathy', MAIN_SRC, 0.50, 'd_src_mean', cascade=True, spooky=True, mode='M2'):.4f}.")

    print("\nScoreboard (bars frozen in prereg_v0.7.0.md):")
    print(f"O1 M1-ungated P at 0.50 >= +0.05: "
          f"{p_mean('M1', 0.50):.3f} - {p_mean('U', 0.50):.3f} = "
          f"{p_mean('M1', 0.50) - p_mean('U', 0.50):+.3f}"
          f" -> {'PASS' if o1 else 'FAIL'}")
    print(f"O2 M2-ungated P at 0.50 >= +0.05: "
          f"{p_mean('M2', 0.50):.3f} - {p_mean('U', 0.50):.3f} = "
          f"{p_mean('M2', 0.50) - p_mean('U', 0.50):+.3f}"
          f" -> {'PASS' if o2 else 'FAIL'}")
    print(f"O3 M2-M1 P at 0.50 >= +0.02: "
          f"{p_mean('M2', 0.50):.3f} - {p_mean('M1', 0.50):.3f} = "
          f"{p_mean('M2', 0.50) - p_mean('M1', 0.50):+.3f}"
          f" -> {'PASS' if o3 else 'FAIL'}")
    print(f"O4 better({better})-ungated P+W at 0.50 >= +0.03: "
          f"{pw(better, 0.50):.3f} - {pw('U', 0.50):.3f} = "
          f"{pw(better, 0.50) - pw('U', 0.50):+.3f}"
          f" -> {'PASS' if o4 else 'FAIL'}")
    print(f"O5 cliff better({better}) - U >= +0.05: "
          f"{cliff_b:.3f} - {cliff_u:.3f} = {cliff_b - cliff_u:+.3f}"
          f" -> {'PASS' if o5 else 'FAIL'}")
    print(f"O6 better({better}) gain 0.50 - 0.20 >= +0.05: "
          f"{(p_mean(better, 0.50) - p_mean('U', 0.50)):+.3f} - "
          f"{(p_mean(better, 0.20) - p_mean('U', 0.20)):+.3f} = "
          f"{(p_mean(better, 0.50) - p_mean('U', 0.50)) - (p_mean(better, 0.20) - p_mean('U', 0.20)):+.3f}"
          f" -> {'PASS' if o6 else 'FAIL'}")
    n_pass = sum([o1, o2, o3, o4, o5, o6])
    print(f"\nScore: {n_pass}/6 claims PASS.")


if __name__ == "__main__":
    main()
