# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Preregistration — The smaller uniform drive: projection-holographic-world, v0.10.0

**Frozen before measurement, December 8, 2026. No bar in this file was fitted
to measured data. The bars T1–T6 are the task's, unchanged. v0.1.0's,
v0.2.0's, v0.3.0's, v0.4.0's, v0.5.0's, v0.6.0's, v0.7.0's, v0.8.0's and
v0.9.0's preregs and results are untouched; this file extends them, it
does not revise them.**

## The idea (Jean's directive)

"Do all logic for maximum scientific outcomes" — run the experiment the
v0.9.0 results named as the sharp next one, and do NOT build another
gate, weight, or boost shape. v0.9.0 fired the prereg's decision rule
in the middle branch: S2 failed but S1 passed, so the W bill is
structural to the uniform drive — with the refinement the measurement
forces: the bill is SPLIT, not structural to one place. The boosts
carry about half (S3 recovered +0.074 of F's −0.139) and the base drive
carries the rest (H still loses −0.065 W to ungated). A smaller A
scales BOTH: the base drag falls with A, and the boost amplitude falls
with it (the boosts multiply the base). The P gain has +0.019 of
margin above the +0.05 bar at A = 0.02 (H: +0.069), so a reduced A
might keep the P win while fixing the joint order — that is the
v0.10.0 question.

## The exact definition (read from projection.py)

No simulator change is needed for the arms: `run_projection` already
takes A as a frozen parameter per arm (`A=DRIVE_A` by default), and A
enters the dynamics in exactly one place — the per-site base drive
`betas[i]` (blind: `betas[i] = A`; empathy: `betas[i] = A * s_i`). The
cascade/spooky multipliers are dimensionless (targeted 1 + 0.5*q_i,
global field ×1.1), the boost weights q_i are the site's live empathy
shape normalized over the boosted set at that tick (A-free by
construction), and the eureka threshold is a fidelity (local
cos >= 0.9), not an amplitude. Varying A therefore scales the drive
amplitude only — base and boosts together, in the same proportion —
and cannot change the boost normalization or the boost shape. The
only A-dependent diagnostic is the eureka rate (a weaker drive pushes
fewer sites over threshold), which is measured, not judged. This is
the confound check the task asked for: there is no confound to
report, and the run's gate 12 (each smaller-A arm with A restored to
0.02 reproduces frozen H exactly) proves the code path is the same
one.

- **H15 — hybrid at A = 0.015.** `run_projection(..., "blind",
  A=0.015, cascade=True, spooky=True, boost_mode="empathy")` — the
  uniform base plus empathy-weighted cascade boosts, exactly as
  v0.9.0's H, at three-quarters of the drive.
- **H10 — hybrid at A = 0.010.** Same call with A = 0.010 — half
  the drive.
- **H — frozen hybrid at A = 0.02, re-measured in the same run.**
  Same call with A = 0.02 (the default) — must reproduce the frozen
  v0.9.0 values (see gates below).
- **U — ungated at A = 0.02, re-measured in the same run.** Empathy
  allocation, A = 0.02, cascades ON, spooky ON — must reproduce the
  frozen v0.4.0 values.
- **F — phase-locked broadcast at A = 0.02, re-measured in the same
  run.** Blind allocation, no boost weighting, A = 0.02 — carried
  only so that regression gate 6c (F reproduces frozen v0.8.0)
  still passes on this run's data, as in v0.9.0. Its values are
  reported as a diagnostic, not judged.
- Everything else: cascades ON (recursive chains), spooky ON, blend
  preserved (kp_w = KP), gamma 0, source sigma 0.20, same 10 seeds,
  same fine grid.

## Contrast

- Hybrid at three drive amplitudes (0.02 / 0.015 / 0.010) vs ungated
  (0.02) vs feed-forward F (0.02), same spooky+blend configuration,
  cascades ON, gamma 0, source sigma 0.20, same 10 seeds. The ONLY
  difference between H, H15 and H10 is A.
- Cliff sweep: sigma_w in {0.20, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65,
  0.70}, all five modes, 10 seeds each. The cliff for a mode is the
  sigma_w where the 10-seed mean P crosses 0.60 downward, linearly
  interpolated on the fine grid {0.40, 0.45, 0.50, 0.55, 0.60, 0.65,
  0.70} only (same grid and edge rules as v0.4.0–v0.9.0).
- Main condition for T1–T4 and T6: sigma_w 0.50, all arms.

## Frozen reference values (from results_projection_v0.9.0_data.json)

- Hybrid H at 0.50 (10-seed means): P = 0.652360996812894,
  W = 0.696979426496893. Seed 7 at 0.50: P = 0.688795613864028,
  W = 0.564627828943480.
- Ungated U at 0.50 (10-seed means): P = 0.583620890947024,
  W = 0.761807902887746.
- Arm F at 0.50 (10-seed means): P = 0.658876044991952,
  W = 0.622898353331061.
- Hybrid cliff = 0.5501634; frozen ungated cliff = 0.478 (v0.4.0–v0.9.0).

## Claims (frozen bars)

- **T1 — H15 beats ungated on P at sigma_w 0.50.**
  P[H15, 0.50] − P[ungated, 0.50] >= +0.05. Reasoning: the P gain
  survives at A = 0.015 — the gain has +0.019 of margin above the
  bar at A = 0.02, and a 25% smaller drive should not cost all of
  it if the gain lives in the uniform allocation rather than in the
  amplitude.
- **T2 — H15 beats ungated on P+W at sigma_w 0.50.**
  (P+W)[H15, 0.50] − (P+W)[ungated, 0.50] >= +0.03. Reasoning: this
  is the claim the smaller drive exists to pass — the S2 fix. The
  W bill must fall faster than the P gain as A falls, so the joint
  order rises. H tied ungated at A = 0.02 (+0.004); H15 must
  recover at least +0.026 of joint order against H to pass.
- **T3 — H15 beats frozen H's W at sigma_w 0.50.**
  W[H15, 0.50] − 0.696979426496893 >= +0.03. Reasoning: smaller A
  costs less W — the direct measure of whether the base drive's
  share of the bill yields to amplitude. The bar is +0.03 against
  the frozen H value, so H15's W must reach at least 0.727.
- **T4 — H10 beats ungated on P+W at sigma_w 0.50.**
  (P+W)[H10, 0.50] − (P+W)[ungated, 0.50] >= +0.03. Reasoning:
  even smaller — does the sum keep improving as A falls, or does
  P collapse first? If T4 passes while T2 fails, the optimum lies
  below 0.015; if T4 fails while T2 passes, the optimum lies
  between 0.015 and 0.02; if both pass, the sum is still rising at
  A = 0.010 and the arc must keep going down.
- **T5 — the best smaller-A arm's P at sigma_w 0.50 stays in the
  band Q3 opened.** max(P[H15, 0.50], P[H10, 0.50]) >= 0.65.
  Reasoning: the band is the win — if cutting A drops BOTH smaller
  arms below 0.65, the smaller drive has traded the win for the W
  recovery, and the tuning has failed in its own terms. "Best" is
  the larger of the two P values, decided by the measurement, not
  chosen after the fact from the per-seed table.
- **T6 (mechanism falsifier) — W rises monotonically as A falls.**
  W[H10, 0.50] > W[H15, 0.50] > W[H, 0.50] at sigma_w 0.50, each
  step >= +0.02. Reasoning: if smaller A costs less W, the W
  ordering must follow A in both steps. If W does not rise, the
  mechanism reading is wrong: the W bill does not yield to
  amplitude, and the smaller-drive idea fails in its own terms.
  This claim is allowed to fail, and its failure would be the
  finding.

## Decision rule (frozen)

- **If T2 passes** — smaller A fixes the sum: the arc moves to
  tuning A (find the optimum — the T4 shape says which direction
  — or the steeper boost weight as the second candidate), and the
  results file must say which is sharpest.
- **If T2 fails but T1 passes** — the W bill does not yield to A
  either: the next candidate is a STEEPER disorder weight on the
  boosts than the linear empathy shape (the 11:1 W-for-P trade of
  v0.9.0 says the shape has room), named in the results and NOT
  built here.
- **If T1 fails** — the P gain needs the full A = 0.02: report
  that, and the arc moves on to a different mechanism.

## What would falsify the idea in this toy

- T1 passing while T2 fails: the P gain survives but the W bill
  does not fall with A — the base drive's W cost is not an
  amplitude cost, and the smaller drive is a dead end for the sum.
- T3 passing while T2 fails: W rises with smaller A but P falls
  by as much — the trade is one-for-one, not in the sum's favour.
- T6 failing while T3 passes: W rises from H to H15 but not from
  H15 to H10 — the W cost saturates, and going smaller buys
  nothing further.
- T5 failing while T1 passes: H15 beats ungated by +0.05 but sits
  below 0.65 — the band Q3 opened was a property of the full
  amplitude, not of the uniform allocation.
- T4 passing while T2 fails: the optimum is below 0.015 and the
  0.015 point was not the right place to look — the arc must keep
  going down, not stop at H15.

## Diagnostics (measured, not judged)

- P/W/P+W/L per sigma_w on the grid, ungated + F + H + H15 + H10,
  with D_src, chain means and eureka rates (does the smaller drive
  change the cascades the way the reading predicts?).
- Per-seed P and W at 0.50 for all five modes (how many seeds
  >= 0.60; seed 31 in particular, against its frozen H value
  0.571 and ungated 0.525).
- Lock L per sigma_w for all five arms (does the lock weaken as A
  falls, and does the per-seed ΔL–ΔP correlation survive?).
- Cliff positions (interpolated) for ungated, F, H, H15 and H10,
  with the bracketing pair shown.
- Boost diagnostics for H, H15 and H10: the realized q range
  (min/max disorder weight over boosted sites) and the mean
  targeted multiplier over boosted sites (must be 1.5 by
  construction at every A — a check that the A change does not
  touch the normalization, not a claim).
- The smaller-A code path (regression gate 12): H15/H10 with A
  restored to 0.02 reproduce the frozen v0.9.0 hybrid values (see
  gates below).

## Regression gates (the run aborts before judging if any fails)

1. The source BOTH mean var ratio over sigma > 0 (empathy, gamma 0,
   cascade off, gate off) reproduces the frozen v0.2.0 calibrator value
   0.9158506620072608 within 1e-9 (the v0.1.0 gate, unchanged).
2. gamma 0, cascade off, gate off reproduces the frozen v0.1.0 empathy
   P/W for seed 7 at the main condition (P = 0.7308253922269918,
   W = 0.841957478658132) within 1e-12.
3. gamma 0, cascade ON, spooky OFF, gate off reproduces the frozen
   v0.2.0 empathy P/W for seed 7 at the main condition
   (P = 0.742710110077931, W = 0.8282418247383567) within 1e-12.
4. Gate forced ON (gated = True, gate_var = infinity), cascade ON,
   spooky ON, gate off in effect, reproduces the frozen v0.3.0 spooky
   empathy P/W for seed 7 at the main condition
   (P = 0.7538153190229306, W = 0.8205925202488346) within 1e-12.
   (Tolerance, not ==: Python 3.12's sum() uses compensated summation,
   so the last ulp differs on 3.11.)
5. EACH gated arm forced ON with scale 1.0 reproduces the frozen
   v0.3.0 spooky empathy P/W for seed 7 at the main condition within
   1e-12 — Arms A/B/C as in v0.5.0 (A/B with d_gate = −infinity, C
   with gate_var = infinity) and Arms P/Q (d_gate = −infinity).
   (Proves the new gate code paths are exact no-ops when forced ON.)
6. The ungated arm reproduces the frozen v0.4.0 ungated values:
   seed 7 at sigma_w 0.20 (P = 0.7538153190229306, W =
   0.8205925202488346) and the 10-seed mean P/W at sigma_w 0.50
   (P = 0.5836208909470241, W = 0.7618079028877462, from the v0.4.0
   data file) within 1e-12; the re-measured F arm reproduces the
   frozen v0.8.0 Arm F 10-seed mean P/W at sigma_w 0.50
   (P = 0.658876044991952, W = 0.622898353331061) within 1e-12
   (gate 6c, carried by the F arm re-measured in this run's grid).
7. Arm V (variance gate, scale 1.0 — the v0.4.0 gate unchanged)
   reproduces the frozen v0.4.0 gated seed-7 P/W at sigma_w 0.50
   (P = 0.5634020008844468, W = 0.6145902788068484, from the v0.4.0
   data file) within 1e-12. (Proves the refactor did not change the
   v0.4.0 gated trajectory.)
8. The per-seed gate run with a POOLED threshold reproduces the
   frozen v0.5.0 Arm B values within 1e-12 — the 10-seed mean P/W at
   sigma_w 0.50 (P = 0.5220163015309199, W = 0.7174194153809561) and
   the seed-7 P/W at sigma_w 0.50 (P = 0.6054428080844207,
   W = 0.6501716049906606), from results_projection_v0.5.0_data.json,
   run as d_level with d_gate = D_GATE (the pooled median) and
   gate_scale = 2.0. (Proves the per-seed refactor changed nothing:
   the same code path with a single pooled value gives Arm B exactly.)
9. Each modulation variant with its weight frozen to a constant
   reproduces the frozen v0.3.0 spooky empathy P/W for seed 7 at the
   main condition (P = 0.7538153190229306, W = 0.8205925202488346)
   within 1e-12 — M1 with the weight override 1.0 (D replaced by its
   calibration mean) and M2 with the weight override 1.0 (rank
   replaced by 0.5). (Proves the modulation code path is an exact
   no-op at constant weight: a constant weight of 1.0 is the ungated
   drive.)
10. The feed-forward arm F (condition "blind") with cascade OFF and
    spooky OFF reproduces the frozen v0.1.0 blind values within
    1e-12 — seed 7 at the main condition (P = 0.8274341873265109,
    W = 0.8204911144686186) and the 10-seed mean P/W at sigma_w 0.20
    (P = 0.7795579868563661, W = 0.8825873860007436), from
    results_projection_data.json. (Proves the blind code path — the
    arm F is built on — is exact.)
11. The hybrid arm H with its boost weights frozen uniform
    (boost_mode = "empathy", boost_override = 1.0) reproduces the
    frozen v0.8.0 Arm F values within 1e-12 — the 10-seed mean P/W
    at sigma_w 0.50 (P = 0.658876044991952, W = 0.622898353331061)
    and the seed-7 P/W at sigma_w 0.50 (P = 0.702841992634944,
    W = 0.500283527249647), from
    results_projection_v0.8.0_data.json. (Proves the boost-weighting
    code path is an exact no-op at uniform weights: with every q_i =
    1.0 the targeted multiplier is 1 + 0.5 * 1.0 = 1.5, i.e. F. The
    hybrid differs from F ONLY in the distribution of q_i across
    boosted sites.)
12. NEW: each smaller-A arm with A restored to 0.02 reproduces the
    frozen v0.9.0 hybrid values within 1e-12 — the 10-seed mean P/W
    at sigma_w 0.50 (P = 0.652360996812894, W = 0.696979426496893)
    and the seed-7 P/W at sigma_w 0.50 (P = 0.688795613864028,
    W = 0.564627828943480), from
    results_projection_v0.9.0_data.json, run as the H15/H10 code
    path (condition "blind", cascade ON, spooky ON,
    boost_mode="empathy") with A = 0.02. (Proves the smaller-A arms
    are the same code path as H with only the amplitude changed:
    restoring A restores H exactly.)

## Limits (restated, plus the smaller drive)

Classical toy only. D, P, W are geometric overlaps, not consciousness or
experience. "Quantum projection" is a metaphor for a classical drive from
one ring to another. "Intention", "empathy", "love" are named toy
parameters (a target pattern, a state-dependent coupling, a blending
rule), not measured human qualities. **"Gravity" is a coupling term
(gamma * sin(phi − theta)) between two rings of oscillators, not physical
gravity. "Spooky" is nonlocal coupling in the toy (an antipode boost
plus a global field), not quantum entanglement. "Hot" is phase noise
sigma_w, not physical temperature. "The variance gate" is a threshold on
the source's 50-tick D variance, "the D-level gate" is a threshold on
the source's current overlap D, "the per-seed D-level gate" is a
threshold on each seed's own median overlap D — none is attention or
awareness. "Budget-preserving" means the drive is scaled by
1/calibration duty when the gate is ON, so the time-averaged drive
equals A only when the realized duty equals the calibration duty.
"Amplitude modulation" is a continuous drive weight from the source's
current overlap D (linear in D, or the rank of D within the seed's own
distribution) — not attention or awareness, and not a volume knob on a
real sound. "Phase-locked broadcast" is a drive reference to the
source's instantaneous phases: a uniform drive A * sin(theta_j −
phi_j) at every site, with theta_j the source's live phase — not
attention or awareness, not a radio broadcast, and not a claim that
the world "listens" to anything. "The hybrid" is a drive allocation:
a uniform base drive plus cascade boosts weighted by the target
site's live disorder — a coupling rule, not attention or awareness,
and not a claim that the world "listens" to anything. "A" is the
drive amplitude, a toy parameter — the strength of the projection
drive in the simulation — not a physical quantity, not a voltage, not
a sound level. The lock L is mean cos(theta_j − phi_j) over the
measure window — a geometric phase relation between two rings, not a
measurement of any mind following anything. A eureka is a threshold
crossing (local cos >= 0.9), not a discovery; a chain is threshold
crossings linked within 20 ticks through ring neighbours, not a chain
of insights. "World" is a second ring of oscillators, not a place. No
claim about real minds, brains, or living organisms. A FAIL is a
result about the toy.**
