# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Run the extend-w-to-0.00625 experiment, v0.17.0 (see
prereg_v0.17.0.md). Extends v0.16.0; v0.1.0's, v0.2.0's, v0.3.0's,
v0.4.0's, v0.5.0's, v0.6.0's, v0.7.0's, v0.8.0's, v0.9.0's, v0.10.0's,
v0.11.0's, v0.12.0's, v0.13.0's, v0.14.0's, v0.15.0's and v0.16.0's preregs,
results and run scripts are untouched.

Six modes, same spooky+blend configuration, cascades ON, gamma 0,
source sigma 0.20. NO gate, NO weight in any arm; the full A = 0.02
in every arm:
  U (ungated) - empathy allocation: betas[i] = A * s_i, s_i = w_i / mw
      (drive weighted by the world's local disorder), A = 0.02,
      world step w = 1.0.
  F (phase-locked broadcast) - blind allocation: betas[i] = A at every
      site (uniform drive toward the source's live phase theta_j),
      A = 0.02, w = 1.0. Re-measured only so gate 6c still passes;
      diagnostic.
  H (hybrid, linear) - blind base (betas[i] = A) with empathy-weighted
      cascade boosts: a boosted site i gets a targeted multiplier
      1 + 0.5 * q_i, q_i = s_i / mean(s over boosted sites at that
      tick); the global field stays uniform x1.1. A = 0.02, w = 1.0.
  W00625 (finest hybrid) - exactly H with the world's own dynamics
      slowed one more halving: world_step w = 0.00625 — the
      intrinsic drift (detuning, ring coupling, anchor) is
      multiplied by w, the drive enters at full per-tick strength,
      and sigma_w is per-unit-time (noise increment sigma_w *
      sqrt(w * DT)).
  W0125 - exactly H with world_step w = 0.0125 (v0.16.0 arm,
      re-measured, so the finest step is judged in-run).
  U000625 (ungated-at-w control) - exactly U with world_step
      w = 0.00625: does slowing help the ungated arm too at the
      finest extension, or only the hybrid? Keeps the v0.13.0/
      v0.14.0/v0.15.0/v0.16.0 decomposition honest at w = 0.00625.
The drive in all arms is A * sin(theta_j - phi_j) per site after
allocation and cascade/spooky multipliers; the mean targeted
multiplier is exactly 1.5 over boosted sites in every hybrid arm,
so the ONLY difference between the finest arm (W00625) and W0125
is the world-step factor. The lock L = mean over the measure window of
mean_j cos(theta_j - phi_j) is measured for all arms. Cliff sweep:
sigma_w in {0.20, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70}. The
measure window is fixed in ticks (last 500 ticks) for every arm, so
every arm gets the same number of drive ticks.

Main condition: source sigma 0.20, drive A = 0.02 in every arm,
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
     (seed 7 at 0.20; 10-seed mean P/W at 0.50) within 1e-12; the
     re-measured F arm reproduces the frozen v0.8.0 Arm F 10-seed
     mean P/W at 0.50 within 1e-12 (gate 6c).
  7. arm V reproduces the frozen v0.4.0 gated seed-7 P/W at 0.50
     within 1e-12.
  8. the per-seed gate run with a POOLED threshold (d_gate = D_GATE,
     scale 2.0) reproduces the frozen v0.5.0 Arm B values within 1e-12
     (10-seed mean P/W at 0.50 and seed-7 P/W at 0.50).
  9. each modulation variant with its weight frozen to a constant
     (override 1.0) reproduces the frozen v0.3.0 spooky empathy P/W
     for seed 7 at the main condition within 1e-12.
  10. the feed-forward arm F (condition "blind") with cascade OFF and
      spooky OFF reproduces the frozen v0.1.0 blind values within
      1e-12 — seed 7 at the main condition and the 10-seed mean P/W
      at sigma_w 0.20.
  11. the hybrid arm H with its boost weights frozen uniform
      (boost_mode="empathy", boost_override=1.0) reproduces the
      frozen v0.8.0 Arm F values within 1e-12 — the 10-seed mean P/W
      at sigma_w 0.50 and the seed-7 P/W at sigma_w 0.50.
  12. the re-measured H arm reproduces the frozen v0.9.0 hybrid
      values within 1e-12 — the 10-seed mean P/W at sigma_w 0.50 and
      the seed-7 P/W at sigma_w 0.50. (v0.10.0's gate 12 checked the
      smaller-A arms with A restored; v0.11.0 has no smaller-A arms,
      so the gate now proves the boost_power plumbing did not change
      the linear arm at A = 0.02.)
  13. each steeper arm with its exponent set to 1.0 (linear)
      reproduces the frozen v0.9.0 hybrid values within 1e-12 — the
      10-seed mean P/W at sigma_w 0.50 and the seed-7 P/W at sigma_w
      0.50. (Proves the H2/H3 code path is H with only the exponent
      changed.)
  14. each slower-world arm with its world step restored to 1.0
      reproduces the frozen v0.9.0 hybrid values within 1e-12 —
      the 10-seed mean P/W at sigma_w 0.50 and the seed-7 P/W at
      sigma_w 0.50. (Proves the SLOW/SLOWER code path is H with only
      the world step changed, and that world_step = 1.0 reproduces
      the old update bit-for-bit.)
  15. each tuned-w arm (W75, W35, W15, W10) with its world
      step restored to 1.0 reproduces the frozen v0.9.0 hybrid
      values within 1e-12 — the 10-seed mean P/W at sigma_w 0.50
      and the seed-7 P/W at sigma_w 0.50. (Proves the tuned-w code
      path is H with only the world step changed.)
  16. each extension arm (W075, W05) with its world step restored
      to 1.0 reproduces the frozen v0.9.0 hybrid values within
      1e-12 — the 10-seed mean P/W at sigma_w 0.50 and the seed-7
      P/W at sigma_w 0.50. (Proves the extension code path is H
      with only the world step changed.)
  17. the deeper arm (W025) with its world step restored to
      1.0 reproduces the frozen v0.9.0 hybrid values within 1e-12
      — the 10-seed mean P/W at sigma_w 0.50 and the seed-7 P/W
      at sigma_w 0.50. (Proves the deeper code path is H with only
      the world step changed.)
  18. the finer arm (W0125) with its world step restored to
      1.0 reproduces the frozen v0.9.0 hybrid values within 1e-12
      — the 10-seed mean P/W at sigma_w 0.50 and the seed-7 P/W
      at sigma_w 0.50. (Proves the finer code path is H with only
      the world step changed.) The ungated-at-w control (U00125)
      with its world step restored to 1.0 reproduces the frozen
      v0.4.0 ungated values within 1e-12 — the 10-seed mean P/W
      at sigma_w 0.50 and the seed-7 P/W at sigma_w 0.20.
      (Proves the finer ungated code path is U with only the
      world step changed.)
  19. NEW: the finest arm (W00625) with its world step restored to
      1.0 reproduces the frozen v0.9.0 hybrid values within 1e-12
      — the 10-seed mean P/W at sigma_w 0.50 and the seed-7 P/W
      at sigma_w 0.50. (Proves the finest code path is H with only
      the world step changed.) The ungated-at-w control (U000625)
      with its world step restored to 1.0 reproduces the frozen
      v0.4.0 ungated values within 1e-12 — the 10-seed mean P/W
      at sigma_w 0.50 and the seed-7 P/W at sigma_w 0.20.
      (Proves the finest ungated code path is U with only the
      world step changed.)
  Also checked (not a numbered gate): the re-measured W0125 arm
      reproduces the frozen v0.16.0 W0125 values within 1e-12 — the
      10-seed mean P/W at sigma_w 0.50 and the seed-7 P/W at
      sigma_w 0.50. (Proves the finest code path did not change
      the w = 0.0125 arm.)
Judges AA1-AA7. Stdlib only.

Usage: python3 run_projection_v0.17.0.py (writes
results_projection_v0.17.0_data.json; redirect stdout to
results_projection_v0.17.0_raw.txt)
"""
import json
import sys

from projection import (D_GATE, DRIVE_A, GATE_K, GATE_VAR, SCALE_B,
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
FROZEN_V40_CLIFF_U = 0.478  # v0.4.0/v0.5.0/v0.6.0/v0.7.0/v0.8.0 ungated cliff
FROZEN_V50_B_P50 = 0.5220163015309199  # v0.5.0 Arm B mean P at 0.50
FROZEN_V50_B_W50 = 0.7174194153809561
FROZEN_V50_B_P7_050 = 0.6054428080844207
FROZEN_V50_B_W7_050 = 0.6501716049906606
FROZEN_V10_BLIND_P7 = 0.8274341873265109  # v0.1.0 blind, seed 7, main cond.
FROZEN_V10_BLIND_W7 = 0.8204911144686186
FROZEN_V10_BLIND_P_MEAN = 0.7795579868563661  # v0.1.0 blind 10-seed mean
FROZEN_V10_BLIND_W_MEAN = 0.8825873860007436
FROZEN_V80_F_P50 = 0.658876044991952  # v0.8.0 Arm F mean P at 0.50
FROZEN_V80_F_W50 = 0.622898353331061  # v0.8.0 Arm F mean W at 0.50
FROZEN_V80_F_P7_050 = 0.702841992634944  # v0.8.0 Arm F seed 7 P at 0.50
FROZEN_V80_F_W7_050 = 0.500283527249647  # v0.8.0 Arm F seed 7 W at 0.50
FROZEN_V80_F_RATE50 = 239.26  # v0.8.0 Arm F mean eureka rate at 0.50
FROZEN_V80_F_CLIFF = 0.5488126  # v0.8.0 Arm F cliff
FROZEN_V90_H_P50 = 0.652360996812894  # v0.9.0 hybrid mean P at 0.50
FROZEN_V90_H_W50 = 0.696979426496893  # v0.9.0 hybrid mean W at 0.50
FROZEN_V90_H_P7_050 = 0.688795613864028  # v0.9.0 hybrid seed 7 P at 0.50
FROZEN_V90_H_W7_050 = 0.564627828943480  # v0.9.0 hybrid seed 7 W at 0.50
FROZEN_V90_H_CLIFF = 0.5501634  # v0.9.0 hybrid cliff
FROZEN_V90_H_RATE50 = 236.76  # v0.9.0 hybrid mean eureka rate at 0.50
SLOW_W = 0.5  # frozen world-step factor, SLOW (prereg_v0.12.0.md)
SLOWER_W = 0.25  # frozen world-step factor, SLOWER
W75_W = 0.75  # frozen world-step factor, W75 (prereg_v0.13.0.md)
W35_W = 0.35  # frozen world-step factor, W35
W15_W = 0.15  # frozen world-step factor, W15
W10_W = 0.10  # frozen world-step factor, W10
W075_W = 0.075  # frozen world-step factor, W075 (prereg_v0.14.0.md)
W05_W = 0.05  # frozen world-step factor, W05
W025_W = 0.025  # frozen world-step factor, W025 (prereg_v0.15.0.md)
W0125_W = 0.0125  # frozen world-step factor, W0125 (prereg_v0.16.0.md)
W00625_W = 0.00625  # frozen world-step factor, W00625 (prereg_v0.17.0.md)
FROZEN_V120_SLOWER_P50 = 0.809169278863171  # v0.12.0 SLOWER mean P, 0.50
FROZEN_V120_SLOWER_W50 = 0.645454281312173  # v0.12.0 SLOWER mean W, 0.50
FROZEN_V120_SLOWER_PW50 = 1.454623560175344  # v0.12.0 SLOWER mean P+W, 0.50
FROZEN_V130_W75_PW50 = 1.377024011130384  # v0.13.0 W75 mean P+W, 0.50
FROZEN_V130_SLOW_PW50 = 1.407180967547794  # v0.13.0 SLOW mean P+W, 0.50
FROZEN_V130_W35_PW50 = 1.434412088799944  # v0.13.0 W35 mean P+W, 0.50
FROZEN_V130_W15_PW50 = 1.477218019845717  # v0.13.0 W15 mean P+W, 0.50
FROZEN_V130_W10_P50 = 0.879721992624285  # v0.13.0 W10 mean P at 0.50
FROZEN_V130_W10_W50 = 0.603833603925034  # v0.13.0 W10 mean W at 0.50
FROZEN_V130_W10_PW50 = 1.483555596549319  # v0.13.0 W10 mean P+W, 0.50
FROZEN_V130_W10_P7_050 = 0.906068271152223  # v0.13.0 W10 seed 7 P, 0.50
FROZEN_V130_W10_W7_050 = 0.550356978034679  # v0.13.0 W10 seed 7 W, 0.50
FROZEN_V130_W10_CLIFF = 0.700  # v0.13.0 W10 cliff (grid edge)
FROZEN_V130_U025_PW50 = 1.460761615040427  # v0.13.0 U025 mean P+W, 0.50
FROZEN_V140_W05_P50 = 0.909711306307089  # v0.14.0 W05 mean P at 0.50
FROZEN_V140_W05_W50 = 0.584227894061395  # v0.14.0 W05 mean W at 0.50
FROZEN_V140_W05_PW50 = 1.493939200368484  # v0.14.0 W05 mean P+W, 0.50
FROZEN_V140_W05_P7_050 = 0.931339743447919  # v0.14.0 W05 seed 7 P, 0.50
FROZEN_V140_W05_W7_050 = 0.541898969543431  # v0.14.0 W05 seed 7 W, 0.50
FROZEN_V140_W05_CLIFF = 0.700  # v0.14.0 W05 cliff (grid edge)
FROZEN_V140_W075_PW50 = 1.487689282612711  # v0.14.0 W075 mean P+W, 0.50
FROZEN_V140_U005_PW50 = 1.516734026465723  # v0.14.0 U005 mean P+W, 0.50
FROZEN_V150_W025_P50 = 0.930964302985689  # v0.15.0 W025 mean P at 0.50
FROZEN_V150_W025_W50 = 0.574141348485042  # v0.15.0 W025 mean W at 0.50
FROZEN_V150_W025_PW50 = 1.505105651470731  # v0.15.0 W025 mean P+W, 0.50
FROZEN_V150_W025_P7_050 = 0.947476108517629  # v0.15.0 W025 seed 7 P, 0.50
FROZEN_V150_W025_W7_050 = 0.538710644530637  # v0.15.0 W025 seed 7 W, 0.50
FROZEN_V150_W025_CLIFF = 0.700  # v0.15.0 W025 cliff (grid edge)
FROZEN_V150_U0025_P50 = 0.793165641147872  # v0.15.0 U0025 mean P at 0.50
FROZEN_V150_U0025_W50 = 0.731448640456319  # v0.15.0 U0025 mean W at 0.50
FROZEN_V150_U0025_PW50 = 1.524614281604191  # v0.15.0 U0025 mean P+W, 0.50
FROZEN_V160_W0125_P50 = 0.946031434564438  # v0.16.0 W0125 mean P at 0.50
FROZEN_V160_W0125_W50 = 0.572173099834745  # v0.16.0 W0125 mean W at 0.50
FROZEN_V160_W0125_PW50 = 1.518204534399183  # v0.16.0 W0125 mean P+W, 0.50
FROZEN_V160_W0125_P7_050 = 0.958092863447413  # v0.16.0 W0125 seed 7 P, 0.50
FROZEN_V160_W0125_W7_050 = 0.542412155374869  # v0.16.0 W0125 seed 7 W, 0.50
FROZEN_V160_W0125_CLIFF = 0.700  # v0.16.0 W0125 cliff (grid edge)
FROZEN_V160_U00125_P50 = 0.791838158186316  # v0.16.0 U00125 mean P at 0.50
FROZEN_V160_U00125_W50 = 0.746532581887274  # v0.16.0 U00125 mean W at 0.50
FROZEN_V160_U00125_PW50 = 1.538370740073591  # v0.16.0 U00125 mean P+W, 0.50
FROZEN_V120_SLOW_P50 = 0.729800056819049  # v0.12.0 SLOW mean P at 0.50
FROZEN_V120_SLOW_W50 = 0.677380910728745  # v0.12.0 SLOW mean W at 0.50
FROZEN_V120_SLOW_PW50 = 1.407180967547794  # v0.12.0 SLOW mean P+W, 0.50
TUNED_WS = (0.75, 0.5, 0.35, 0.25, 0.15, 0.10)  # frozen w sweep
TUNED_MODES = ("W75", "SLOW", "W35", "SLOWER", "W15", "W10")
EXT_WS = (0.00625,)  # frozen finest w sweep
EXT_MODES = ("W00625",)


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
    data = {}

    def w_of(mode):
        """World-step factor of a mode: W75 0.75, SLOW/U05 0.5, W35
        0.35, SLOWER/U025 0.25, W15 0.15, W10 0.10, W075 0.075,
        W05/U005 0.05, W025/U0025 0.025, W0125/U00125 0.0125,
        W00625/U000625 0.00625,
        every other mode (including the restored W75r/W35r/W15r/
        W10r/W075r/W05r/W025r/W0125r/W00625r/SLOWr/SLOWERr runs) 1.0."""
        return {"W75": W75_W, "SLOW": SLOW_W, "W35": W35_W,
                "SLOWER": SLOWER_W, "W15": W15_W, "W10": W10_W,
                "W075": W075_W, "W05": W05_W, "W025": W025_W,
                "W0125": W0125_W, "W00625": W00625_W,
                "U05": SLOW_W, "U025": SLOWER_W,
                "U005": W05_W, "U0025": W025_W,
                "U00125": W0125_W, "U000625": W00625_W}.get(mode, 1.0)

    def store(cond, seed, s_src, s_w, r, gamma=0.0, cascade=False,
              spooky=False, mode="U", a=DRIVE_A):
        key = (f"{cond}|{seed}|{s_src}|{s_w}|g{gamma}|c{int(cascade)}"
               f"|s{int(spooky)}|m{mode}|w{w_of(mode)}")
        data[key] = {"A": a, "world_step": w_of(mode),
                     "P": r["P"], "W": r["W"], "P+W": r["P+W"],
                     "L": r["L"],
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
                     "mod_weight_max": r["mod_weight_max"],
                     "boost_mean_q": r["boost_mean_q"],
                     "boost_q_min": r["boost_q_min"],
                     "boost_q_max": r["boost_q_max"],
                     "boost_mean_mult": r["boost_mean_mult"]}

    def get(cond, s_src, s_w, field, gamma=0.0, cascade=False,
            spooky=False, mode="U"):
        vals = []
        for seed in SEEDS:
            key = (f"{cond}|{seed}|{s_src}|{s_w}|g{gamma}"
                   f"|c{int(cascade)}|s{int(spooky)}|m{mode}"
                   f"|w{w_of(mode)}")
            vals.append(data[key][field])
        return mean(vals)

    def fail(msg):
        print(f"REGRESSION GATE FAILED: {msg} Aborting before judging.",
              file=sys.stderr)
        sys.exit(1)

    def cond_of(mode):
        """F, H, SLOW, SLOWER, W75, W35, W15, W10, W075, W05, W025,
        W0125, W00625 are the blind condition (uniform base drive
        toward theta_j); U, U05, U025, U005, U0025, U00125 and
        U000625 are the empathy condition. H2r/H3r are the gate-13
        restored runs (blind, exponent 1.0); SLOWr/SLOWERr are the
        gate-14 restored runs (blind, world_step 1.0);
        W75r/W35r/W15r/W10r are the gate-15 restored runs (blind,
        world_step 1.0); W075r/W05r are the gate-16 restored runs
        (blind, world_step 1.0); W025r is the gate-17 restored run
        (blind, world_step 1.0); W0125r is the gate-18 restored
        run (blind, world_step 1.0); U00125r is the gate-18
        restored ungated run (empathy, world_step 1.0); W00625r
        is the gate-19 restored run (blind, world_step 1.0);
        U000625r is the gate-19 restored ungated run (empathy,
        world_step 1.0)."""
        return ("blind" if mode in ("F", "H", "Hovr", "H2", "H3",
                                    "H2r", "H3r", "SLOW", "SLOWER",
                                    "SLOWr", "SLOWERr", "W75", "W35",
                                    "W15", "W10", "W75r", "W35r",
                                    "W15r", "W10r", "W075", "W05",
                                    "W075r", "W05r", "W025", "W0125",
                                    "W00625",
                                    "W025r", "W0125r", "W00625r")
                else "empathy")

    def boost_kw(mode):
        if mode == "H2":
            return {"boost_mode": "empathy", "boost_power": 2.0}
        if mode == "H3":
            return {"boost_mode": "empathy", "boost_power": 3.0}
        if mode in ("H", "H2r", "H3r", "SLOW", "SLOWER", "SLOWr",
                    "SLOWERr", "W75", "W35", "W15", "W10", "W75r",
                    "W35r", "W15r", "W10r", "W075", "W05",
                    "W075r", "W05r", "W025", "W0125", "W00625",
                    "W025r", "W0125r", "W00625r"):
            return {"boost_mode": "empathy"}
        if mode == "Hovr":
            return {"boost_mode": "empathy", "boost_override": 1.0}
        return {}

    def world_kw(mode):
        """World-step kwargs for a mode: W75 0.75, SLOW/U05 0.5,
        W35 0.35, SLOWER/U025 0.25, W15 0.15, W10 0.10, W075 0.075,
        W05/U005 0.05, W025/U0025 0.025, W0125/U00125 0.0125,
        W00625/U000625 0.00625,
        every other mode 1.0 (the default — the restored runs pass
        world_step 1.0 explicitly, which is the same value)."""
        if mode in ("W00625", "U000625"):
            return {"world_step": W00625_W}
        if mode in ("W0125", "U00125"):
            return {"world_step": W0125_W}
        if mode in ("W025", "U0025"):
            return {"world_step": W025_W}
        if mode == "W075":
            return {"world_step": W075_W}
        if mode in ("W05", "U005"):
            return {"world_step": W05_W}
        if mode == "W75":
            return {"world_step": W75_W}
        if mode in ("SLOW", "U05"):
            return {"world_step": SLOW_W}
        if mode == "W35":
            return {"world_step": W35_W}
        if mode in ("SLOWER", "U025"):
            return {"world_step": SLOWER_W}
        if mode == "W15":
            return {"world_step": W15_W}
        if mode == "W10":
            return {"world_step": W10_W}
        return {}

    # --- Phase 0: regression gates 1-4 (gamma 0, cascade off = v0.1.0). ---
    for seed in SEEDS:
        for s_src in SIGMAS:
            r = run_projection(seed, s_src, MAIN_WORLD, "empathy")
            store("empathy", seed, s_src, MAIN_WORLD, r)
    ratios = []
    for s in SIGMAS_POS:
        vb = mean([data[f"empathy|{seed}|{s}|{MAIN_WORLD}|g0.0|c0|s0|mU|w1.0"]
                   ["d_src_var"] for seed in SEEDS])
        vo = mean([ref[f"{seed}|{s}"]["var"] for seed in SEEDS])
        ratios.append(vb / vo)
    mean_ratio = mean(ratios)
    if abs(mean_ratio - FROZEN_RATIO_BOTH) > 1e-9:
        fail(f"gate 1: source BOTH ratio {mean_ratio:.6f} != frozen "
             f"v0.2.0 {FROZEN_RATIO_BOTH}.")
    print(f"Regression gate 1 OK: source BOTH ratio {mean_ratio:.4f} =="
          f" frozen v0.2.0 {FROZEN_RATIO_BOTH}.")
    p7 = data[f"empathy|7|{MAIN_SRC}|{MAIN_WORLD}|g0.0|c0|s0|mU|w1.0"]["P"]
    w7 = data[f"empathy|7|{MAIN_SRC}|{MAIN_WORLD}|g0.0|c0|s0|mU|w1.0"]["W"]
    if abs(p7 - FROZEN_P7) > 1e-12 or abs(w7 - FROZEN_W7) > 1e-12:
        fail(f"gate 2: gamma 0, cascade off gives P={p7:.15f} "
             f"W={w7:.15f}, frozen v0.1.0 P={FROZEN_P7:.15f} "
             f"W={FROZEN_W7:.15f}.")
    print(f"Regression gate 2 OK: gamma 0, cascade off reproduces frozen"
          f" v0.1.0 (seed 7 P={p7:.6f} W={w7:.6f}).")
    r = run_projection(7, MAIN_SRC, MAIN_WORLD, "empathy", cascade=True)
    store("empathy", 7, MAIN_SRC, MAIN_WORLD, r, cascade=True)
    p7c = data[f"empathy|7|{MAIN_SRC}|{MAIN_WORLD}|g0.0|c1|s0|mU|w1.0"]["P"]
    w7c = data[f"empathy|7|{MAIN_SRC}|{MAIN_WORLD}|g0.0|c1|s0|mU|w1.0"]["W"]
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

    # --- Phase 0d: regression gate 10 — blind reproduces frozen v0.1.0. ---
    blind_ps, blind_ws = [], []
    for seed in SEEDS:
        r = run_projection(seed, MAIN_SRC, MAIN_WORLD, "blind")
        store("blind", seed, MAIN_SRC, MAIN_WORLD, r, mode="F")
        blind_ps.append(r["P"])
        blind_ws.append(r["W"])
    p10_7 = data[f"blind|7|{MAIN_SRC}|{MAIN_WORLD}|g0.0|c0|s0|mF|w1.0"]["P"]
    w10_7 = data[f"blind|7|{MAIN_SRC}|{MAIN_WORLD}|g0.0|c0|s0|mF|w1.0"]["W"]
    p10_m = mean(blind_ps)
    w10_m = mean(blind_ws)
    if (abs(p10_7 - FROZEN_V10_BLIND_P7) > 1e-12
            or abs(w10_7 - FROZEN_V10_BLIND_W7) > 1e-12
            or abs(p10_m - FROZEN_V10_BLIND_P_MEAN) > 1e-12
            or abs(w10_m - FROZEN_V10_BLIND_W_MEAN) > 1e-12):
        fail(f"gate 10: blind cascade off gives seed 7 P={p10_7:.15f} "
             f"W={w10_7:.15f}, 10-seed mean P={p10_m:.15f} "
             f"W={w10_m:.15f}; frozen v0.1.0 blind seed 7 "
             f"P={FROZEN_V10_BLIND_P7:.15f} "
             f"W={FROZEN_V10_BLIND_W7:.15f}, mean "
             f"P={FROZEN_V10_BLIND_P_MEAN:.15f} "
             f"W={FROZEN_V10_BLIND_W_MEAN:.15f}.")
    print(f"Regression gate 10 OK: blind cascade off reproduces frozen "
          f"v0.1.0 blind (seed 7 P={p10_7:.6f} W={w10_7:.6f}; "
          f"10-seed mean P={p10_m:.6f} W={w10_m:.6f}).")

    # --- Phase 0e: regression gate 11 — hybrid, weights frozen uniform. ---
    hovr_ps, hovr_ws = [], []
    for seed in SEEDS:
        r = run_projection(seed, MAIN_SRC, 0.50, "blind", cascade=True,
                           spooky=True, **boost_kw("Hovr"))
        store("blind", seed, MAIN_SRC, 0.50, r, cascade=True, spooky=True,
              mode="Hovr")
        hovr_ps.append(r["P"])
        hovr_ws.append(r["W"])
    p11_7 = data[f"blind|7|{MAIN_SRC}|{0.50}|g0.0|c1|s1|mHovr|w1.0"]["P"]
    w11_7 = data[f"blind|7|{MAIN_SRC}|{0.50}|g0.0|c1|s1|mHovr|w1.0"]["W"]
    p11_m = mean(hovr_ps)
    w11_m = mean(hovr_ws)
    if (abs(p11_7 - FROZEN_V80_F_P7_050) > 1e-12
            or abs(w11_7 - FROZEN_V80_F_W7_050) > 1e-12
            or abs(p11_m - FROZEN_V80_F_P50) > 1e-12
            or abs(w11_m - FROZEN_V80_F_W50) > 1e-12):
        fail(f"gate 11: hybrid override 1.0 gives seed 7 P={p11_7:.15f} "
             f"W={w11_7:.15f}, 10-seed mean P={p11_m:.15f} "
             f"W={w11_m:.15f}; frozen v0.8.0 F seed 7 "
             f"P={FROZEN_V80_F_P7_050:.15f} "
             f"W={FROZEN_V80_F_W7_050:.15f}, mean "
             f"P={FROZEN_V80_F_P50:.15f} "
             f"W={FROZEN_V80_F_W50:.15f}.")
    print(f"Regression gate 11 OK: hybrid override 1.0 reproduces frozen "
          f"v0.8.0 F (seed 7 P={p11_7:.6f} W={w11_7:.6f}; "
          f"10-seed mean P={p11_m:.6f} W={w11_m:.6f}).")

    # --- Phase 0e2: regression gate 13 — steeper arms, exponent 1.0. ---
    # Each steeper arm run through its own code path with the exponent
    # set to 1.0 must reproduce the frozen v0.9.0 hybrid values: proves
    # the H2/H3 code path is H with only the exponent changed.
    for mode in ("H2", "H3"):
        rmode = mode + "r"
        rps, rws = [], []
        for seed in SEEDS:
            r = run_projection(seed, MAIN_SRC, 0.50, "blind",
                               cascade=True, spooky=True,
                               boost_mode="empathy", boost_power=1.0)
            store("blind", seed, MAIN_SRC, 0.50, r, cascade=True,
                  spooky=True, mode=rmode)
            rps.append(r["P"])
            rws.append(r["W"])
        p13_7 = data[f"blind|7|{MAIN_SRC}|{0.50}|g0.0|c1|s1|m{rmode}|w1.0"]["P"]
        w13_7 = data[f"blind|7|{MAIN_SRC}|{0.50}|g0.0|c1|s1|m{rmode}|w1.0"]["W"]
        p13_m = mean(rps)
        w13_m = mean(rws)
        if (abs(p13_7 - FROZEN_V90_H_P7_050) > 1e-12
                or abs(w13_7 - FROZEN_V90_H_W7_050) > 1e-12
                or abs(p13_m - FROZEN_V90_H_P50) > 1e-12
                or abs(w13_m - FROZEN_V90_H_W50) > 1e-12):
            fail(f"gate 13 ({mode} exponent 1.0): gives seed 7 "
                 f"P={p13_7:.15f} W={w13_7:.15f}, 10-seed mean "
                 f"P={p13_m:.15f} W={w13_m:.15f}; frozen v0.9.0 H "
                 f"seed 7 P={FROZEN_V90_H_P7_050:.15f} "
                 f"W={FROZEN_V90_H_W7_050:.15f}, mean "
                 f"P={FROZEN_V90_H_P50:.15f} "
                 f"W={FROZEN_V90_H_W50:.15f}.")
        print(f"Regression gate 13 OK ({mode} exponent 1.0): reproduces "
              f"frozen v0.9.0 H (seed 7 P={p13_7:.6f} W={w13_7:.6f}; "
              f"10-seed mean P={p13_m:.6f} W={w13_m:.6f}).")

    # --- Phase 0e3: regression gate 14 — slower-world arms, w = 1.0. ---
    # Each slower-world arm run through its own code path with the
    # world step restored to 1.0 must reproduce the frozen v0.9.0
    # hybrid values: proves the SLOW/SLOWER code path is H with only
    # the world step changed, and that world_step = 1.0 reproduces
    # the old update bit-for-bit.
    for mode in ("SLOW", "SLOWER"):
        rmode = mode + "r"
        rps, rws = [], []
        for seed in SEEDS:
            r = run_projection(seed, MAIN_SRC, 0.50, "blind",
                               cascade=True, spooky=True,
                               boost_mode="empathy", world_step=1.0)
            store("blind", seed, MAIN_SRC, 0.50, r, cascade=True,
                  spooky=True, mode=rmode)
            rps.append(r["P"])
            rws.append(r["W"])
        p14_7 = data[f"blind|7|{MAIN_SRC}|{0.50}|g0.0|c1|s1|m{rmode}"
                     f"|w1.0"]["P"]
        w14_7 = data[f"blind|7|{MAIN_SRC}|{0.50}|g0.0|c1|s1|m{rmode}"
                     f"|w1.0"]["W"]
        p14_m = mean(rps)
        w14_m = mean(rws)
        if (abs(p14_7 - FROZEN_V90_H_P7_050) > 1e-12
                or abs(w14_7 - FROZEN_V90_H_W7_050) > 1e-12
                or abs(p14_m - FROZEN_V90_H_P50) > 1e-12
                or abs(w14_m - FROZEN_V90_H_W50) > 1e-12):
            fail(f"gate 14 ({mode} world_step 1.0): gives seed 7 "
                 f"P={p14_7:.15f} W={w14_7:.15f}, 10-seed mean "
                 f"P={p14_m:.15f} W={w14_m:.15f}; frozen v0.9.0 H "
                 f"seed 7 P={FROZEN_V90_H_P7_050:.15f} "
                 f"W={FROZEN_V90_H_W7_050:.15f}, mean "
                 f"P={FROZEN_V90_H_P50:.15f} "
                 f"W={FROZEN_V90_H_W50:.15f}.")
        print(f"Regression gate 14 OK ({mode} world_step 1.0): "
              f"reproduces frozen v0.9.0 H (seed 7 P={p14_7:.6f} "
              f"W={w14_7:.6f}; 10-seed mean P={p14_m:.6f} "
              f"W={w14_m:.6f}).")

    # --- Phase 0e4: regression gate 15 — tuned-w arms, w = 1.0. ---
    # Each tuned-w arm run through its own code path with the world
    # step restored to 1.0 must reproduce the frozen v0.9.0 hybrid
    # values: proves the W75/W35/W15/W10 code path is H with only
    # the world step changed.
    for mode in ("W75", "W35", "W15", "W10"):
        rmode = mode + "r"
        rps, rws = [], []
        for seed in SEEDS:
            r = run_projection(seed, MAIN_SRC, 0.50, "blind",
                               cascade=True, spooky=True,
                               boost_mode="empathy", world_step=1.0)
            store("blind", seed, MAIN_SRC, 0.50, r, cascade=True,
                  spooky=True, mode=rmode)
            rps.append(r["P"])
            rws.append(r["W"])
        p15_7 = data[f"blind|7|{MAIN_SRC}|{0.50}|g0.0|c1|s1|m{rmode}"
                     f"|w1.0"]["P"]
        w15_7 = data[f"blind|7|{MAIN_SRC}|{0.50}|g0.0|c1|s1|m{rmode}"
                     f"|w1.0"]["W"]
        p15_m = mean(rps)
        w15_m = mean(rws)
        if (abs(p15_7 - FROZEN_V90_H_P7_050) > 1e-12
                or abs(w15_7 - FROZEN_V90_H_W7_050) > 1e-12
                or abs(p15_m - FROZEN_V90_H_P50) > 1e-12
                or abs(w15_m - FROZEN_V90_H_W50) > 1e-12):
            fail(f"gate 15 ({mode} world_step 1.0): gives seed 7 "
                 f"P={p15_7:.15f} W={w15_7:.15f}, 10-seed mean "
                 f"P={p15_m:.15f} W={w15_m:.15f}; frozen v0.9.0 H "
                 f"seed 7 P={FROZEN_V90_H_P7_050:.15f} "
                 f"W={FROZEN_V90_H_W7_050:.15f}, mean "
                 f"P={FROZEN_V90_H_P50:.15f} "
                 f"W={FROZEN_V90_H_W50:.15f}.")
        print(f"Regression gate 15 OK ({mode} world_step 1.0): "
              f"reproduces frozen v0.9.0 H (seed 7 P={p15_7:.6f} "
              f"W={w15_7:.6f}; 10-seed mean P={p15_m:.6f} "
              f"W={w15_m:.6f}).")

    # --- Phase 0e5: regression gate 16 — extension arms, w = 1.0. ---
    # Each extension arm run through its own code path with the
    # world step restored to 1.0 must reproduce the frozen v0.9.0
    # hybrid values: proves the W075/W05 code path is H with only
    # the world step changed.
    for mode in ("W075", "W05"):
        rmode = mode + "r"
        rps, rws = [], []
        for seed in SEEDS:
            r = run_projection(seed, MAIN_SRC, 0.50, "blind",
                               cascade=True, spooky=True,
                               boost_mode="empathy", world_step=1.0)
            store("blind", seed, MAIN_SRC, 0.50, r, cascade=True,
                  spooky=True, mode=rmode)
            rps.append(r["P"])
            rws.append(r["W"])
        p16_7 = data[f"blind|7|{MAIN_SRC}|{0.50}|g0.0|c1|s1|m{rmode}"
                     f"|w1.0"]["P"]
        w16_7 = data[f"blind|7|{MAIN_SRC}|{0.50}|g0.0|c1|s1|m{rmode}"
                     f"|w1.0"]["W"]
        p16_m = mean(rps)
        w16_m = mean(rws)
        if (abs(p16_7 - FROZEN_V90_H_P7_050) > 1e-12
                or abs(w16_7 - FROZEN_V90_H_W7_050) > 1e-12
                or abs(p16_m - FROZEN_V90_H_P50) > 1e-12
                or abs(w16_m - FROZEN_V90_H_W50) > 1e-12):
            fail(f"gate 16 ({mode} world_step 1.0): gives seed 7 "
                 f"P={p16_7:.15f} W={w16_7:.15f}, 10-seed mean "
                 f"P={p16_m:.15f} W={w16_m:.15f}; frozen v0.9.0 H "
                 f"seed 7 P={FROZEN_V90_H_P7_050:.15f} "
                 f"W={FROZEN_V90_H_W7_050:.15f}, mean "
                 f"P={FROZEN_V90_H_P50:.15f} "
                 f"W={FROZEN_V90_H_W50:.15f}.")
        print(f"Regression gate 16 OK ({mode} world_step 1.0): "
              f"reproduces frozen v0.9.0 H (seed 7 P={p16_7:.6f} "
              f"W={w16_7:.6f}; "
              f"10-seed mean P={p16_m:.6f} W={w16_m:.6f}).")

    # --- Phase 0e6: regression gate 17 — deeper arm, w = 1.0. ---
    # The deeper arm run through its own code path with the world
    # step restored to 1.0 must reproduce the frozen v0.9.0 hybrid
    # values: proves the W025 code path is H with only the world
    # step changed.
    for mode in ("W025",):
        rmode = mode + "r"
        rps, rws = [], []
        for seed in SEEDS:
            r = run_projection(seed, MAIN_SRC, 0.50, "blind",
                               cascade=True, spooky=True,
                               boost_mode="empathy", world_step=1.0)
            store("blind", seed, MAIN_SRC, 0.50, r, cascade=True,
                  spooky=True, mode=rmode)
            rps.append(r["P"])
            rws.append(r["W"])
        p17_7 = data[f"blind|7|{MAIN_SRC}|{0.50}|g0.0|c1|s1|m{rmode}"
                     f"|w1.0"]["P"]
        w17_7 = data[f"blind|7|{MAIN_SRC}|{0.50}|g0.0|c1|s1|m{rmode}"
                     f"|w1.0"]["W"]
        p17_m = mean(rps)
        w17_m = mean(rws)
        if (abs(p17_7 - FROZEN_V90_H_P7_050) > 1e-12
                or abs(w17_7 - FROZEN_V90_H_W7_050) > 1e-12
                or abs(p17_m - FROZEN_V90_H_P50) > 1e-12
                or abs(w17_m - FROZEN_V90_H_W50) > 1e-12):
            fail(f"gate 17 ({mode} world_step 1.0): gives seed 7 "
                 f"P={p17_7:.15f} W={w17_7:.15f}, 10-seed mean "
                 f"P={p17_m:.15f} W={w17_m:.15f}; frozen v0.9.0 H "
                 f"seed 7 P={FROZEN_V90_H_P7_050:.15f} "
                 f"W={FROZEN_V90_H_W7_050:.15f}, mean "
                 f"P={FROZEN_V90_H_P50:.15f} "
                 f"W={FROZEN_V90_H_W50:.15f}.")
        print(f"Regression gate 17 OK ({mode} world_step 1.0): "
              f"reproduces frozen v0.9.0 H (seed 7 P={p17_7:.6f} "
              f"W={w17_7:.6f}; "
              f"10-seed mean P={p17_m:.6f} W={w17_m:.6f}).")


    # --- Phase 0e7: regression gate 18 — finer arm and its ungated
    # control, w = 1.0. ---
    # The finer arm run through its own code path with the world
    # step restored to 1.0 must reproduce the frozen v0.9.0 hybrid
    # values: proves the W0125 code path is H with only the world
    # step changed. The ungated-at-w control run through its own
    # code path with the world step restored to 1.0 must reproduce
    # the frozen v0.4.0 ungated values: proves the U00125 code
    # path is U with only the world step changed.
    for mode in ("W0125",):
        rmode = mode + "r"
        rps, rws = [], []
        for seed in SEEDS:
            r = run_projection(seed, MAIN_SRC, 0.50, "blind",
                               cascade=True, spooky=True,
                               boost_mode="empathy", world_step=1.0)
            store("blind", seed, MAIN_SRC, 0.50, r, cascade=True,
                  spooky=True, mode=rmode)
            rps.append(r["P"])
            rws.append(r["W"])
        p18_7 = data[f"blind|7|{MAIN_SRC}|{0.50}|g0.0|c1|s1|m{rmode}"
                     f"|w1.0"]["P"]
        w18_7 = data[f"blind|7|{MAIN_SRC}|{0.50}|g0.0|c1|s1|m{rmode}"
                     f"|w1.0"]["W"]
        p18_m = mean(rps)
        w18_m = mean(rws)
        if (abs(p18_7 - FROZEN_V90_H_P7_050) > 1e-12
                or abs(w18_7 - FROZEN_V90_H_W7_050) > 1e-12
                or abs(p18_m - FROZEN_V90_H_P50) > 1e-12
                or abs(w18_m - FROZEN_V90_H_W50) > 1e-12):
            fail(f"gate 18 ({mode} world_step 1.0): gives seed 7 "
                 f"P={p18_7:.15f} W={w18_7:.15f}, 10-seed mean "
                 f"P={p18_m:.15f} W={w18_m:.15f}; frozen v0.9.0 H "
                 f"seed 7 P={FROZEN_V90_H_P7_050:.15f} "
                 f"W={FROZEN_V90_H_W7_050:.15f}, mean "
                 f"P={FROZEN_V90_H_P50:.15f} "
                 f"W={FROZEN_V90_H_W50:.15f}.")
        print(f"Regression gate 18 OK ({mode} world_step 1.0): "
              f"reproduces frozen v0.9.0 H (seed 7 P={p18_7:.6f} "
              f"W={w18_7:.6f}; "
              f"10-seed mean P={p18_m:.6f} W={w18_m:.6f}).")
    rps, rws = [], []
    for seed in SEEDS:
        r = run_projection(seed, MAIN_SRC, 0.50, "empathy",
                           cascade=True, spooky=True, world_step=1.0)
        store("empathy", seed, MAIN_SRC, 0.50, r, cascade=True,
              spooky=True, mode="U00125r")
        rps.append(r["P"])
        rws.append(r["W"])
    p18u_m = mean(rps)
    w18u_m = mean(rws)
    r = run_projection(7, MAIN_SRC, 0.20, "empathy", cascade=True,
                       spooky=True, world_step=1.0)
    p18u_7 = r["P"]
    w18u_7 = r["W"]
    if (abs(p18u_7 - FROZEN_P7_SPOOKY) > 1e-12
            or abs(w18u_7 - FROZEN_W7_SPOOKY) > 1e-12
            or abs(p18u_m - FROZEN_V40_UNGATED_P50) > 1e-12
            or abs(w18u_m - FROZEN_V40_UNGATED_W50) > 1e-12):
        fail(f"gate 18 (U00125 world_step 1.0): gives seed 7 at "
             f"0.20 P={p18u_7:.15f} W={w18u_7:.15f}, 10-seed mean "
             f"at 0.50 P={p18u_m:.15f} W={w18u_m:.15f}; frozen "
             f"v0.4.0 ungated seed 7 P={FROZEN_P7_SPOOKY:.15f} "
             f"W={FROZEN_W7_SPOOKY:.15f}, mean "
             f"P={FROZEN_V40_UNGATED_P50:.15f} "
             f"W={FROZEN_V40_UNGATED_W50:.15f}.")
    print(f"Regression gate 18 OK (U00125 world_step 1.0): "
          f"reproduces frozen v0.4.0 ungated (seed 7 at 0.20 "
          f"P={p18u_7:.6f} W={w18u_7:.6f}; 10-seed mean at 0.50 "
          f"P={p18u_m:.6f} W={w18u_m:.6f}).")

    # --- Phase 0e8: regression gate 19 — finest arm and its ungated
    # control, w = 1.0. ---
    # The finest arm run through its own code path with the world
    # step restored to 1.0 must reproduce the frozen v0.9.0 hybrid
    # values: proves the W00625 code path is H with only the world
    # step changed. The ungated-at-w control run through its own
    # code path with the world step restored to 1.0 must reproduce
    # the frozen v0.4.0 ungated values: proves the U000625 code
    # path is U with only the world step changed.
    for mode in ("W00625",):
        rmode = mode + "r"
        rps, rws = [], []
        for seed in SEEDS:
            r = run_projection(seed, MAIN_SRC, 0.50, "blind",
                               cascade=True, spooky=True,
                               boost_mode="empathy", world_step=1.0)
            store("blind", seed, MAIN_SRC, 0.50, r, cascade=True,
                  spooky=True, mode=rmode)
            rps.append(r["P"])
            rws.append(r["W"])
        p19_7 = data[f"blind|7|{MAIN_SRC}|{0.50}|g0.0|c1|s1|m{rmode}"
                     f"|w1.0"]["P"]
        w19_7 = data[f"blind|7|{MAIN_SRC}|{0.50}|g0.0|c1|s1|m{rmode}"
                     f"|w1.0"]["W"]
        p19_m = mean(rps)
        w19_m = mean(rws)
        if (abs(p19_7 - FROZEN_V90_H_P7_050) > 1e-12
                or abs(w19_7 - FROZEN_V90_H_W7_050) > 1e-12
                or abs(p19_m - FROZEN_V90_H_P50) > 1e-12
                or abs(w19_m - FROZEN_V90_H_W50) > 1e-12):
            fail(f"gate 19 ({mode} world_step 1.0): gives seed 7 "
                 f"P={p19_7:.15f} W={w19_7:.15f}, 10-seed mean "
                 f"P={p19_m:.15f} W={w19_m:.15f}; frozen v0.9.0 H "
                 f"seed 7 P={FROZEN_V90_H_P7_050:.15f} "
                 f"W={FROZEN_V90_H_W7_050:.15f}, mean "
                 f"P={FROZEN_V90_H_P50:.15f} "
                 f"W={FROZEN_V90_H_W50:.15f}.")
        print(f"Regression gate 19 OK ({mode} world_step 1.0): "
              f"reproduces frozen v0.9.0 H (seed 7 P={p19_7:.6f} "
              f"W={w19_7:.6f}; "
              f"10-seed mean P={p19_m:.6f} W={w19_m:.6f}).")
    rps, rws = [], []
    for seed in SEEDS:
        r = run_projection(seed, MAIN_SRC, 0.50, "empathy",
                           cascade=True, spooky=True, world_step=1.0)
        store("empathy", seed, MAIN_SRC, 0.50, r, cascade=True,
              spooky=True, mode="U000625r")
        rps.append(r["P"])
        rws.append(r["W"])
    p19u_m = mean(rps)
    w19u_m = mean(rws)
    r = run_projection(7, MAIN_SRC, 0.20, "empathy", cascade=True,
                       spooky=True, world_step=1.0)
    p19u_7 = r["P"]
    w19u_7 = r["W"]
    if (abs(p19u_7 - FROZEN_P7_SPOOKY) > 1e-12
            or abs(w19u_7 - FROZEN_W7_SPOOKY) > 1e-12
            or abs(p19u_m - FROZEN_V40_UNGATED_P50) > 1e-12
            or abs(w19u_m - FROZEN_V40_UNGATED_W50) > 1e-12):
        fail(f"gate 19 (U000625 world_step 1.0): gives seed 7 at "
             f"0.20 P={p19u_7:.15f} W={w19u_7:.15f}, 10-seed mean "
             f"at 0.50 P={p19u_m:.15f} W={w19u_m:.15f}; frozen "
             f"v0.4.0 ungated seed 7 P={FROZEN_P7_SPOOKY:.15f} "
             f"W={FROZEN_W7_SPOOKY:.15f}, mean "
             f"P={FROZEN_V40_UNGATED_P50:.15f} "
             f"W={FROZEN_V40_UNGATED_W50:.15f}.")
    print(f"Regression gate 19 OK (U000625 world_step 1.0): "
          f"reproduces frozen v0.4.0 ungated (seed 7 at 0.20 "
          f"P={p19u_7:.6f} W={w19u_7:.6f}; 10-seed mean at 0.50 "
          f"P={p19u_m:.6f} W={w19u_m:.6f}).")

    # --- Phase 1: grid sweep, all six modes. ---
    for s_w in GRID:
        for mode in ("U", "F", "H", "W0125", "W00625", "U000625"):
            for seed in SEEDS:
                r = run_projection(seed, MAIN_SRC, s_w, cond_of(mode),
                                   cascade=True,
                                   spooky=True, **boost_kw(mode),
                                   **world_kw(mode))
                store(cond_of(mode), seed, MAIN_SRC, s_w, r,
                      cascade=True, spooky=True, mode=mode,
                      a=DRIVE_A)

    # --- Phase 0f: regression gates 7-8 (single runs, stored for record). ---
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
    p8_7 = data[f"empathy|7|{MAIN_SRC}|{0.50}|g0.0|c1|s1|mBpool|w1.0"]["P"]
    w8_7 = data[f"empathy|7|{MAIN_SRC}|{0.50}|g0.0|c1|s1|mBpool|w1.0"]["W"]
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


    # --- Phase 1b: drift diagnostic (prereg_v0.17.0.md, frozen
    # BEFORE measuring). At w = 0.00625 the time constant is ~1600
    # ticks against 1500 projection ticks — under ONE time
    # constant before the window opens — so the P/W series are
    # checked for drift explicitly instead of lengthening the run
    # (which would break comparability with every frozen value,
    # and would not buy a settled state anyway: v0.16.0 showed the
    # drift is not a settling transient — W025 at 3.75 time
    # constants drifts as much as W0125 at 1.875 — so the drive
    # keeps accumulating and a longer run only moves the window
    # later). For seeds 7, 42 and 21 at sigma_w 0.50, the returned
    # p_series/w_series (500 per-tick values over ticks
    # 1500–1999) of W00625, U000625 and W0125 are split into the
    # first half (ticks 1500–1749) and the second half
    # (ticks 1750–1999). run_projection is deterministic, so these
    # are the same runs as the grid sweep, not new measurements.
    print("\nDrift diagnostic (first half vs second half of the "
          "measure window, sigma_w 0.50):")
    for mode in ("W00625", "U000625", "W0125"):
        for seed in (7, 42, 21):
            r = run_projection(seed, MAIN_SRC, 0.50, cond_of(mode),
                               cascade=True, spooky=True,
                               **boost_kw(mode), **world_kw(mode))
            ps, ws = r["p_series"], r["w_series"]
            p1 = sum(ps[:250]) / 250
            p2 = sum(ps[250:]) / 250
            w1 = sum(ws[:250]) / 250
            w2 = sum(ws[250:]) / 250
            data[f"drift|{mode}|{seed}|0.5"] = {
                "P_first_half": p1, "P_second_half": p2,
                "W_first_half": w1, "W_second_half": w2,
                "sum_first_half": p1 + w1,
                "sum_second_half": p2 + w2,
                "dP": p2 - p1, "dW": w2 - w1,
                "d_sum": (p2 + w2) - (p1 + w1)}
            print(f"  {mode} seed {seed}: P {p1:.4f} -> {p2:.4f} "
                  f"({p2 - p1:+.4f}), W {w1:.4f} -> {w2:.4f} "
                  f"({w2 - w1:+.4f}), sum {p1 + w1:.4f} -> "
                  f"{p2 + w2:.4f} ({(p2 + w2) - (p1 + w1):+.4f})")

    with open("results_projection_v0.17.0_data.json", "w") as f:
        json.dump(data, f, indent=1, sort_keys=True)
    n_runs = len([k for k in data if not k.startswith("drift|")])
    print(f"Projection v0.17.0 run done: {n_runs} runs.")

    # --- Regression gate 6, on the Phase 1 data. ---
    p7u = data[f"empathy|7|{MAIN_SRC}|{0.20}|g0.0|c1|s1|mU|w1.0"]["P"]
    w7u = data[f"empathy|7|{MAIN_SRC}|{0.20}|g0.0|c1|s1|mU|w1.0"]["W"]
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
    p50f = get("blind", MAIN_SRC, 0.50, "P", cascade=True, spooky=True,
               mode="F")
    w50f = get("blind", MAIN_SRC, 0.50, "W", cascade=True, spooky=True,
               mode="F")
    if (abs(p50f - FROZEN_V80_F_P50) > 1e-12
            or abs(w50f - FROZEN_V80_F_W50) > 1e-12):
        fail(f"gate 6c: F 10-seed mean at 0.50 gives P={p50f:.15f} "
             f"W={w50f:.15f}, frozen v0.8.0 F "
             f"P={FROZEN_V80_F_P50:.15f} W={FROZEN_V80_F_W50:.15f}.")
    print(f"Regression gate 6c OK: F 10-seed mean at 0.50 reproduces "
          f"frozen v0.8.0 F (P={p50f:.6f} W={w50f:.6f}).")

    # --- Regression gate 12, on the Phase 1 data: the re-measured H
    # arm reproduces the frozen v0.9.0 hybrid values. (v0.10.0's gate
    # 12 checked the smaller-A arms with A restored; v0.11.0 has no
    # smaller-A arms, so the gate now proves the boost_power plumbing
    # did not change the linear arm at A = 0.02.)
    p50h = get("blind", MAIN_SRC, 0.50, "P", cascade=True, spooky=True,
               mode="H")
    w50h = get("blind", MAIN_SRC, 0.50, "W", cascade=True, spooky=True,
               mode="H")
    p50h_7 = data[f"blind|7|{MAIN_SRC}|{0.50}|g0.0|c1|s1|mH|w1.0"]["P"]
    w50h_7 = data[f"blind|7|{MAIN_SRC}|{0.50}|g0.0|c1|s1|mH|w1.0"]["W"]
    if (abs(p50h - FROZEN_V90_H_P50) > 1e-12
            or abs(w50h - FROZEN_V90_H_W50) > 1e-12
            or abs(p50h_7 - FROZEN_V90_H_P7_050) > 1e-12
            or abs(w50h_7 - FROZEN_V90_H_W7_050) > 1e-12):
        fail(f"gate 12: re-measured H at 0.50 gives 10-seed mean "
             f"P={p50h:.15f} W={w50h:.15f}, seed 7 P={p50h_7:.15f} "
             f"W={w50h_7:.15f}; frozen v0.9.0 H mean "
             f"P={FROZEN_V90_H_P50:.15f} W={FROZEN_V90_H_W50:.15f}, "
             f"seed 7 P={FROZEN_V90_H_P7_050:.15f} "
             f"W={FROZEN_V90_H_W7_050:.15f}.")
    print(f"Regression gate 12 OK: re-measured H at 0.50 reproduces "
          f"frozen v0.9.0 H (10-seed mean P={p50h:.6f} W={w50h:.6f}; "
          f"seed 7 P={p50h_7:.6f} W={w50h_7:.6f}).")

    # --- W0125 reproduction check (v0.16.0 values, not a numbered gate).
    # The re-measured W0125 arm must reproduce the frozen v0.16.0 W0125
    # values: proves the finest code path did not change the
    # w = 0.0125 arm.
    p12r = get("blind", MAIN_SRC, 0.50, "P", cascade=True, spooky=True,
               mode="W0125")
    w12r = get("blind", MAIN_SRC, 0.50, "W", cascade=True, spooky=True,
               mode="W0125")
    p12r_7 = data[f"blind|7|{MAIN_SRC}|{0.50}|g0.0|c1|s1|mW0125|w0.0125"]["P"]
    w12r_7 = data[f"blind|7|{MAIN_SRC}|{0.50}|g0.0|c1|s1|mW0125|w0.0125"]["W"]
    if (abs(p12r - FROZEN_V160_W0125_P50) > 1e-12
            or abs(w12r - FROZEN_V160_W0125_W50) > 1e-12
            or abs(p12r_7 - FROZEN_V160_W0125_P7_050) > 1e-12
            or abs(w12r_7 - FROZEN_V160_W0125_W7_050) > 1e-12):
        fail(f"W0125 reproduction: re-measured W0125 at 0.50 gives "
             f"10-seed mean P={p12r:.15f} W={w12r:.15f}, seed 7 "
             f"P={p12r_7:.15f} W={w12r_7:.15f}; frozen v0.16.0 W0125 "
             f"mean P={FROZEN_V160_W0125_P50:.15f} "
             f"W={FROZEN_V160_W0125_W50:.15f}, seed 7 "
             f"P={FROZEN_V160_W0125_P7_050:.15f} "
             f"W={FROZEN_V160_W0125_W7_050:.15f}.")
    print(f"W0125 reproduction OK: re-measured W0125 at 0.50 reproduces "
          f"frozen v0.16.0 W0125 (10-seed mean P={p12r:.6f} "
          f"W={w12r:.6f}; seed 7 P={p12r_7:.6f} W={w12r_7:.6f}).")

    # --- Helpers. ---
    def p_mean(mode, s_w):
        return get(cond_of(mode), MAIN_SRC, s_w, "P", cascade=True,
                   spooky=True, mode=mode)

    def pw(mode, s_w):
        return get(cond_of(mode), MAIN_SRC, s_w, "P+W", cascade=True,
                   spooky=True, mode=mode)

    def w_mean(mode, s_w):
        return get(cond_of(mode), MAIN_SRC, s_w, "W", cascade=True,
                   spooky=True, mode=mode)

    def l_mean(mode, s_w):
        return get(cond_of(mode), MAIN_SRC, s_w, "L", cascade=True,
                   spooky=True, mode=mode)

    def rate_mean(mode, s_w):
        return get(cond_of(mode), MAIN_SRC, s_w, "eureka_rate",
                   cascade=True, spooky=True, mode=mode)

    def p_seeds(mode, s_w):
        return [data[f"{cond_of(mode)}|{seed}|{MAIN_SRC}|{s_w}|g0.0|c1|s1"
                     f"|m{mode}|w{w_of(mode)}"]["P"] for seed in SEEDS]

    def l_seeds(mode, s_w):
        return [data[f"{cond_of(mode)}|{seed}|{MAIN_SRC}|{s_w}|g0.0|c1|s1"
                     f"|m{mode}|w{w_of(mode)}"]["L"] for seed in SEEDS]

    def w_seeds(mode, s_w):
        return [data[f"{cond_of(mode)}|{seed}|{MAIN_SRC}|{s_w}|g0.0|c1|s1"
                     f"|m{mode}|w{w_of(mode)}"]["W"] for seed in SEEDS]

    def boost_diag(mode, s_w):
        qs_min = min(data[f"{cond_of(mode)}|{seed}|{MAIN_SRC}|{s_w}"
                          f"|g0.0|c1|s1|m{mode}|w{w_of(mode)}"]
                     ["boost_q_min"]
                     for seed in SEEDS)
        qs_max = max(data[f"{cond_of(mode)}|{seed}|{MAIN_SRC}|{s_w}"
                          f"|g0.0|c1|s1|m{mode}|w{w_of(mode)}"]
                     ["boost_q_max"]
                     for seed in SEEDS)
        mults = [data[f"{cond_of(mode)}|{seed}|{MAIN_SRC}|{s_w}"
                      f"|g0.0|c1|s1|m{mode}|w{w_of(mode)}"]
                 ["boost_mean_mult"]
                 for seed in SEEDS]
        return qs_min, qs_max, mean(mults)

    def pearson(xs, ys):
        """Pearson correlation, pure function (diagnostic only)."""
        n = len(xs)
        mx = sum(xs) / n
        my = sum(ys) / n
        num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
        den = (sum((x - mx) ** 2 for x in xs)
               * sum((y - my) ** 2 for y in ys)) ** 0.5
        return num / den if den > 0 else None

    # --- Judged claims. ---
    # "Best-w hybrid" is the frozen prereg rule: the extension arm
    # (W00625, the only extension arm in this version) with the higher
    # 10-seed mean P+W at sigma_w 0.50 — trivially W00625.
    # (Tie to within 1e-12: the one with the higher P at 0.50 wins.)
    def pw50(mode):
        return pw(mode, 0.50)

    best = None
    best_pw = None
    for mode in EXT_MODES:
        v = pw50(mode)
        if (best is None or v > best_pw + 1e-12
                or (abs(v - best_pw) <= 1e-12
                    and p_mean(mode, 0.50) > p_mean(best, 0.50))):
            best = mode
            best_pw = v
    aa1 = p_mean(best, 0.50) - p_mean("U", 0.50) >= 0.05
    aa2 = pw(best, 0.50) - pw("U", 0.50) >= 0.03
    aa3 = pw(best, 0.50) - FROZEN_V160_W0125_PW50 >= 0.03
    aa4 = p_mean(best, 0.50) >= 0.65
    aa5 = cliff_of({s: p_mean(best, s) for s in FINE_GRID},
                   FINE_GRID)[0] - FROZEN_V40_CLIFF_U >= 0.05
    aa6 = pw("W00625", 0.50) - pw("W0125", 0.50) <= 0.01
    aa7 = pw("W00625", 0.50) - pw("U000625", 0.50) >= 0
    p_u = {s: p_mean("U", s) for s in FINE_GRID}
    p_f = {s: p_mean("F", s) for s in FINE_GRID}
    p_h = {s: p_mean("H", s) for s in FINE_GRID}
    p_best = {s: p_mean(best, s) for s in FINE_GRID}
    cliff_u, br_u = cliff_of(p_u, FINE_GRID)
    cliff_f, br_f = cliff_of(p_f, FINE_GRID)
    cliff_h, br_h = cliff_of(p_h, FINE_GRID)
    cliff_best, br_best = cliff_of(p_best, FINE_GRID)

    MODES = ("U", "F", "H", "W0125", "W00625", "U000625")
    print("\nP/W/P+W/L per sigma_w (spooky+blend, cascades ON):")
    print("sigma_w | mode | P | W | P+W | L | D_src | chain | rate")
    for s_w in GRID:
        for mode in MODES:
            # chain_mean is None for a seed with zero eurekae in the
            # window (the world sits above the 0.9 threshold the
            # whole window, so there is no crossing to chain):
            # average over the seeds that have chains, and say so.
            cms = [data[f"{cond_of(mode)}|{seed}|{MAIN_SRC}|{s_w}"
                        f"|g0.0|c1|s1|m{mode}|w{w_of(mode)}"]
                   ["chain_mean"] for seed in SEEDS]
            n_ch = len([c for c in cms if c is not None])
            cm_s = (f"{sum(c for c in cms if c is not None) / n_ch:.3f}"
                    if n_ch else "none")
            if n_ch < len(SEEDS):
                cm_s += f" ({n_ch}/10 seeds)"
            print(f"{s_w:.2f} | {mode:6s} | "
                  f"{p_mean(mode, s_w):.3f} | "
                  f"{w_mean(mode, s_w):.3f} | "
                  f"{pw(mode, s_w):.3f} | "
                  f"{l_mean(mode, s_w):.3f} | "
                  f"{get(cond_of(mode), MAIN_SRC, s_w, 'd_src_mean', cascade=True, spooky=True, mode=mode):.4f} | "
                  f"{cm_s} | "
                  f"{get(cond_of(mode), MAIN_SRC, s_w, 'eureka_rate', cascade=True, spooky=True, mode=mode):.2f}")
    print("\nPer-seed P at 0.50 (seed order 7, 21, 42, 3, 11, 13, 17, "
          "23, 29, 31):")
    for mode in MODES:
        ps = p_seeds(mode, 0.50)
        print(f"  {mode}: {[round(x, 3) for x in ps]} "
              f"({sum(1 for x in ps if x >= 0.60)}/10 >= 0.60)")
    print("\nPer-seed W at 0.50 (same seed order):")
    for mode in MODES:
        ws = w_seeds(mode, 0.50)
        print(f"  {mode}: {[round(x, 3) for x in ws]}")
    print("\nPer-seed L at 0.50 (same seed order):")
    for mode in MODES:
        ls = l_seeds(mode, 0.50)
        print(f"  {mode}: {[round(x, 3) for x in ls]}")
    print("\nLock L gap (arm - U) per sigma_w:")
    for s_w in GRID:
        print(f"  {s_w:.2f}: H-U {l_mean('H', s_w) - l_mean('U', s_w):+.3f} "
              f"W0125-U {l_mean('W0125', s_w) - l_mean('U', s_w):+.3f} "
              f"W00625-U {l_mean('W00625', s_w) - l_mean('U', s_w):+.3f} "
              f"(U {l_mean('U', s_w):.3f}, F {l_mean('F', s_w):.3f}, "
              f"H {l_mean('H', s_w):.3f}, "
              f"W0125 {l_mean('W0125', s_w):.3f}, "
              f"W00625 {l_mean('W00625', s_w):.3f})")
    print("\nEureka rate gap (arm - F) per sigma_w:")
    for s_w in GRID:
        print(f"  {s_w:.2f}: H-F {rate_mean('H', s_w) - rate_mean('F', s_w):+.2f} "
              f"W0125-F {rate_mean('W0125', s_w) - rate_mean('F', s_w):+.2f} "
              f"W00625-F {rate_mean('W00625', s_w) - rate_mean('F', s_w):+.2f} "
              f"(U {rate_mean('U', s_w):.2f}, F {rate_mean('F', s_w):.2f}, "
              f"H {rate_mean('H', s_w):.2f}, "
              f"W0125 {rate_mean('W0125', s_w):.2f}, "
              f"W00625 {rate_mean('W00625', s_w):.2f})")
    for mode in ("H", "W0125", "W00625"):
        qmin, qmax, mult = boost_diag(mode, 0.50)
        print(f"\nBoost diagnostics for {mode} at 0.50: q range across "
              f"seeds [{qmin:.3f}, {qmax:.3f}], mean targeted "
              f"multiplier {mult:.6f} (1.5 by construction).")
    print("\nSum steps across w at 0.50 (frozen v0.13.0/v0.14.0 "
          "values for w >= 0.075; W05 frozen v0.14.0; W025 frozen "
          "v0.15.0; W0125 re-measured in-run; W00625 new):")
    step_rows = [("H (w=1.0)", pw("H", 0.50)),
                 ("W75 (w=0.75, frozen)", FROZEN_V130_W75_PW50),
                 ("SLOW (w=0.5, frozen)", FROZEN_V130_SLOW_PW50),
                 ("W35 (w=0.35, frozen)", FROZEN_V130_W35_PW50),
                 ("SLOWER (w=0.25, frozen)", FROZEN_V120_SLOWER_PW50),
                 ("W15 (w=0.15, frozen)", FROZEN_V130_W15_PW50),
                 ("W10 (w=0.10, frozen)", FROZEN_V130_W10_PW50),
                 ("W075 (w=0.075, frozen)", FROZEN_V140_W075_PW50),
                 ("W05 (w=0.05, frozen)", FROZEN_V140_W05_PW50),
                 ("W025 (w=0.025, frozen)", FROZEN_V150_W025_PW50),
                 ("W0125 (w=0.0125)", pw("W0125", 0.50)),
                 ("W00625 (w=0.00625)", pw("W00625", 0.50))]
    prev = None
    for name, v in step_rows:
        step = "" if prev is None else f" (step {v - prev:+.3f})"
        print(f"  {name}: {v:.3f}{step}")
        prev = v
    print(f"\nCliffs (P crosses 0.60 downward, interpolated): "
          f"U {cliff_u:.3f} {br_u}, F {cliff_f:.3f} {br_f}, "
          f"H {cliff_h:.3f} {br_h}, "
          + ", ".join(
              f"{m} {cliff_of({s: p_mean(m, s) for s in FINE_GRID}, FINE_GRID)[0]:.3f} "
              f"{cliff_of({s: p_mean(m, s) for s in FINE_GRID}, FINE_GRID)[1]}"
              for m in ("W0125", "W00625", "U000625"))
          + f" (best-w hybrid: {best}). "
          f"Frozen ungated cliff {FROZEN_V40_CLIFF_U:.3f}; "
          f"frozen F cliff {FROZEN_V80_F_CLIFF:.3f}; "
          f"frozen H cliff {FROZEN_V90_H_CLIFF:.3f}; "
          f"frozen W0125 cliff {FROZEN_V160_W0125_CLIFF:.3f} (edge).")
    print("\nBest w per sigma_w (highest P+W among W0125, W00625):")
    for s_w in GRID:
        ranked = sorted(("W0125", "W00625"), key=lambda m: -pw(m, s_w))
        print(f"  {s_w:.2f}: best {ranked[0]} "
              f"({pw(ranked[0], s_w):.3f}), second {ranked[1]} "
              f"({pw(ranked[1], s_w):.3f}); "
              + ", ".join(f"{m} {pw(m, s_w):.3f}"
                          for m in ("W0125", "W00625")))
    print("\nU-at-w control at the finest extension (does slowing help "
          "the ungated arm too?):")
    for s_w in GRID:
        print(f"  {s_w:.2f}: U {pw('U', s_w):.3f} (P "
              f"{p_mean('U', s_w):.3f} / W {w_mean('U', s_w):.3f}), "
              f"U000625 {pw('U000625', s_w):.3f} (P "
              f"{p_mean('U000625', s_w):.3f} / W "
              f"{w_mean('U000625', s_w):.3f}); H-U gap "
              f"{pw('H', s_w) - pw('U', s_w):+.3f}, "
              f"W00625-U000625 gap {pw('W00625', s_w) - pw('U000625', s_w):+.3f}, "
              f"best-U000625 gap {pw(best, s_w) - pw('U000625', s_w):+.3f}")
    print("\nMatched-w decomposition at 0.50 (hybrid vs ungated at the "
          "same w):")
    print(f"  best ({best}) - U000625: P+W "
          f"{pw(best, 0.50) - pw('U000625', 0.50):+.3f} (P "
          f"{p_mean(best, 0.50) - p_mean('U000625', 0.50):+.3f} / W "
          f"{w_mean(best, 0.50) - w_mean('U000625', 0.50):+.3f})")
    print(f"  W00625 - U000625: P+W {pw('W00625', 0.50) - pw('U000625', 0.50):+.3f} "
          f"(P {p_mean('W00625', 0.50) - p_mean('U000625', 0.50):+.3f} / W "
          f"{w_mean('W00625', 0.50) - w_mean('U000625', 0.50):+.3f})")
    print(f"  U000625 - U (slowing the ungated arm alone to w = 0.00625): P+W "
          f"{pw('U000625', 0.50) - pw('U', 0.50):+.3f} (P "
          f"{p_mean('U000625', 0.50) - p_mean('U', 0.50):+.3f} / W "
          f"{w_mean('U000625', 0.50) - w_mean('U', 0.50):+.3f})")
    print(f"  Frozen at matched w for comparison: SLOW-U05 -0.009, "
          f"SLOWER-U025 -0.006, W05-U005 -0.023, W025-U0025 -0.020, "
          f"W0125-U00125 -0.020166 on P+W at 0.50; "
          f"W0125-U00125 (frozen) "
          f"{FROZEN_V160_W0125_PW50 - FROZEN_V160_U00125_PW50:+.3f}.")
    print("\nPer-seed lock-gain / P-gain correlation at 0.50 (diagnostic):")
    for mode in ("H", "W0125", "W00625"):
        dl = [l - u for l, u in zip(l_seeds(mode, 0.50),
                                    l_seeds("U", 0.50))]
        dp = [p - u for p, u in zip(p_seeds(mode, 0.50),
                                    p_seeds("U", 0.50))]
        print(f"  {mode}: r = {pearson(dl, dp):.4f} "
              f"(all {sum(1 for x in dl if x > 0)}/10 dL positive, "
              f"{sum(1 for x in dp if x > 0)}/10 dP positive)")

    print("\nScoreboard (bars frozen in prereg_v0.17.0.md):")
    print(f"AA1 W00625-ungated P at 0.50 >= +0.05: "
          f"{p_mean(best, 0.50):.3f} - {p_mean('U', 0.50):.3f} = "
          f"{p_mean(best, 0.50) - p_mean('U', 0.50):+.3f}"
          f" -> {'PASS' if aa1 else 'FAIL'}")
    print(f"AA2 W00625-ungated P+W at 0.50 >= +0.03: "
          f"{pw(best, 0.50):.3f} - {pw('U', 0.50):.3f} = "
          f"{pw(best, 0.50) - pw('U', 0.50):+.3f}"
          f" -> {'PASS' if aa2 else 'FAIL'}")
    print(f"AA3 W00625 P+W at 0.50 - frozen W0125 >= +0.03: "
          f"{pw(best, 0.50):.3f} - {FROZEN_V160_W0125_PW50:.3f} = "
          f"{pw(best, 0.50) - FROZEN_V160_W0125_PW50:+.3f}"
          f" -> {'PASS' if aa3 else 'FAIL'}")
    print(f"AA4 W00625 P at 0.50 >= 0.65: "
          f"{p_mean(best, 0.50):.3f}"
          f" -> {'PASS' if aa4 else 'FAIL'}")
    print(f"AA5 W00625 cliff - frozen ungated >= +0.05: "
          f"{cliff_best:.3f} "
          f"- {FROZEN_V40_CLIFF_U:.3f} = "
          f"{cliff_best - FROZEN_V40_CLIFF_U:+.3f}"
          f" -> {'PASS' if aa5 else 'FAIL'}")
    print(f"AA6 asymptote: W00625 P+W - W0125 P+W <= +0.01: "
          f"{pw('W00625', 0.50):.3f} - {pw('W0125', 0.50):.3f} = "
          f"{pw('W00625', 0.50) - pw('W0125', 0.50):+.3f}"
          f" -> {'PASS' if aa6 else 'FAIL'}")
    print(f"AA7 matched-w: W00625 P+W - U000625 P+W >= 0: "
          f"{pw('W00625', 0.50):.3f} - {pw('U000625', 0.50):.3f} = "
          f"{pw('W00625', 0.50) - pw('U000625', 0.50):+.3f}"
          f" -> {'PASS' if aa7 else 'FAIL'}")
    n_pass = sum([aa1, aa2, aa3, aa4, aa5, aa6, aa7])
    print(f"\nScore: {n_pass}/7 claims PASS.")


if __name__ == "__main__":
    main()
