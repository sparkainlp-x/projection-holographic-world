# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Preregistration — Extend w to 0.025: projection-holographic-world, v0.15.0

**Frozen before measurement, December 8, 2026. No bar in this file was fitted
to measured data. The bars Y1–Y6 are the task's, unchanged. v0.1.0's,
v0.2.0's, v0.3.0's, v0.4.0's, v0.5.0's, v0.6.0's, v0.7.0's, v0.8.0's,
v0.9.0's, v0.10.0's, v0.11.0's, v0.12.0's, v0.13.0's and v0.14.0's preregs and
results are untouched; this file extends them, it does not revise them.**

## The idea (Jean's directive)

"Do all logic for maximum scientific outcomes" — run the experiment the
v0.14.0 results named as the leading next one, and do NOT build another
gate, weight, amplitude, or boost-shape change. v0.14.0 fired the
prereg's decision rule in its third branch: X3 failed (+0.010 < +0.03)
AND X6 failed (+0.010384 > +0.01), so the curve is still rising and
the next step is w = 0.025 BEFORE combining.

v0.14.0 measured the sum curve at 0.50 across w as 1.349 (H, w = 1.0),
1.377 (W75, frozen), 1.407 (SLOW, frozen), 1.434 (W35, frozen), 1.455
(SLOWER, frozen), 1.477 (W15, frozen), 1.484 (W10), 1.488 (W075),
1.494 (W05): the steps are +0.028, +0.030, +0.027, +0.020, +0.023,
+0.006, +0.004, +0.006 — the last step is LARGER than the one before
it, so the prereg's halving extrapolation (w = 0.05 buys ~+0.003,
asymptote ~1.487) was wrong in both halves: measured W05 is 1.494,
above the expected asymptote. The sum does not turn by w = 0.05, and
it does not asymptote cleanly either. It creeps. v0.15.0 extends the
sweep one more halving — w = 0.025 — to find whether the sum turns or
asymptotes at the next halving, judged at the main condition and
above, where the smallest w wins. At +0.004 to +0.006 per halving,
two more halvings buy ~+0.010 more sum, still short of Y3's +0.03
bar over W05 — so Y3 is expected to fail again if the creep
continues, and Y6 is expected to be close either way (the last step
was +0.006, the bar is +0.01, and the step did not halve last time).
Those expectations are written here so a pass would be a surprise,
not a foregone conclusion.

## The exact definition (read from projection.py, unchanged since v0.12.0)

The world update in run_projection is, per tick and per site i:

    intrinsic_i = wdet[i]
                  + KAPPA * (sin(ph[i-1] - ph[i]) + sin(ph[i+1] - ph[i]))
                  + kp_w * sin(chi[i] - ph[i])
    drift_i = w * intrinsic_i + betas[i] * sin(th[i] - ph[i])
    ph[i] += DT * drift_i + sigma_w * sqrt(w * DT) * N(0,1)

where DT = 0.1, KAPPA = 0.5, kp_w = KP = 0.03, betas[i] is the allocated
drive after cascade/spooky multipliers, th is the source's live phase,
and N(0,1) is the world's own RNG stream (seed*1000+777), one draw per
site per tick. w is the frozen world-step factor per arm (`world_step`
in run_projection, default 1.0). The world's intrinsic drift scales
with w; the drive enters at full per-tick strength; sigma_w is
per-unit-time, so the noise increment per tick is sigma_w * sqrt(w *
DT). The source is untouched (same cadence, same calibrator loop,
gamma = 0, so the source trajectory is identical in every arm for the
same seed). The RNG streams are untouched (one draw per site per tick
regardless of w). w = 1.0 reproduces the old code bit-for-bit (gate
14 proved it for SLOW/SLOWER; gate 15 proved it for the tuned-w
arms; gate 16 proved it for the extension arms; gate 17 proves it
for the deeper arm).

### The measure window (frozen, same as v0.12.0–v0.14.0)

Fixed in TICKS: the last 500 ticks (ticks 1500–1999), the same window
as P/W in every version. Every arm gets the same number of drive
ticks; the comparison is at fixed wall-clock. The slow world is in
quasi-steady state by the measure window: the phase relaxation rate
is ≈ w * DT * (2*KAPPA + KP) = w * 0.103 per tick, so the time
constant is ≈ 10/w ticks — 400 ticks at w = 0.025, 3.75 time
constants before the window opens at tick 1500. That is less margin
than w = 0.05 had (200 ticks, 7.5 time constants), so the W025
P/W series across the window are stored and checked for drift in
the results; if a drift shows, it is reported, not hidden. (If
w = 0.025 were not relaxed, the honest reading would be that the
arm is still settling, and the next version would need a longer
run — not a different bar.)

### Is this a relabelling of a swept parameter? (decided before measuring)

No — the v0.12.0 prereg settled this and it stands, and v0.13.0
added the check that the w curve does not retrace the A curve of
v0.10.0 in reverse (P rises as w falls, where the A curve has P
falling as A falls). The extension sweeps the same linked
combination further, not a new parameter. If the measured outcome
coincides with an A-increase anyway, that is a finding about the
toy, not a design error — and it will be stated.

## Arms

All arms: same spooky+blend configuration, cascades ON, gamma 0,
source sigma 0.20, drive A = 0.02 (mean), same 10 seeds. NO gate,
NO weight in any arm. The hybrid H is the linear-boost hybrid
(uniform base, empathy-weighted cascade boosts, mean targeted
multiplier exactly 1.5).

- **W025** — hybrid H with world step w = 0.025.
- **W05** — hybrid H with world step w = 0.05 (v0.14.0 arm,
  re-measured, so the extension step is judged in-run).
- **H** — frozen hybrid at w = 1.0, re-measured in the same run.
- **U** — ungated (empathy allocation) at w = 1.0, re-measured.
- **U0025** — ungated at w = 0.025 (control: does slowing help the
  ungated arm too at the deeper extension, or only the hybrid?).
  Keeps the v0.13.0/v0.14.0 decomposition honest at w = 0.025.
- **F** — phase-locked broadcast (blind, uniform boosts) at w = 1.0,
  re-measured as a diagnostic (keeps gate 6c alive).

The ONLY difference between the deeper arm (W025) and W05 is the
world-step factor; the drive, the boosts, the source and the noise
definition are identical in all of them.

## Contrast

- Deeper hybrid vs W05 vs hybrid (H) vs phase-locked broadcast
  (F, diagnostic) vs ungated (U) vs ungated-at-w control (U0025),
  same spooky+blend configuration, cascades ON, gamma 0, drive
  budget A = 0.02 (mean), source sigma 0.20, same 10 seeds. H, F
  and U are re-measured in this run (frozen v0.9.0/v0.8.0/v0.4.0
  values must reproduce — see gates 6, 12 and 14/15/16/17).
- Cliff sweep: sigma_w in {0.20, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65,
  0.70}, all six modes, 10 seeds each. The cliff for a mode is
  the sigma_w where the 10-seed mean P crosses 0.60 downward,
  linearly interpolated on the fine grid {0.40, 0.45, 0.50, 0.55,
  0.60, 0.65, 0.70} only (same grid and edge rules as v0.4.0–
  v0.14.0).
- Main condition for Y1–Y4 and Y6: sigma_w 0.50, all arms.

## Frozen reference values (from results_projection_v0.14.0_data.json, results_projection_v0.13.0_data.json, results_projection_v0.12.0_data.json, results_projection_v0.9.0_data.json, results_projection_v0.8.0_data.json and results_projection_v0.4.0_data.json)

- Hybrid H at 0.50 (10-seed means): P = 0.652360996812894,
  W = 0.696979426496893, P+W = 1.349340423309787, eureka rate =
  236.76 per 100 ticks, chain mean = 14.199. Seed 7 at 0.50:
  P = 0.688795613864028, W = 0.564627828943480.
- Hybrid H cliff = 0.5501634; frozen ungated cliff = 0.478
  (v0.4.0–v0.14.0); frozen F cliff = 0.5488126.
- W05 (w = 0.05) at 0.50: P = 0.909711306307089,
  W = 0.584227894061395, P+W = 1.493939200368484, L =
  0.897581352615549, eureka rate = 70.14 per 100 ticks, chain
  mean = 1.500. Seed 7 at 0.50: P = 0.931339743447919,
  W = 0.541898969543431. W05 cliff = 0.700 (grid edge: P never
  crosses 0.60 within the grid).
- W075 (w = 0.075) at 0.50: P = 0.893327843505126,
  W = 0.594361439107585, P+W = 1.487689282612711.
- W10 (w = 0.10) at 0.50: P = 0.879721992624285,
  W = 0.603833603925034, P+W = 1.483555596549319. W10 cliff =
  0.700 (grid edge).
- SLOWER (w = 0.25) at 0.50: P = 0.809169278863171,
  W = 0.645454281312173, P+W = 1.454623560175344.
- W15 (w = 0.15) at 0.50: P = 0.856539557691175,
  W = 0.620678462154542, P+W = 1.477218019845717.
- Sum curve at 0.50 across w (frozen v0.14.0): 1.349 (H, w = 1.0),
  1.377 (W75), 1.407 (SLOW), 1.434 (W35), 1.455 (SLOWER), 1.477
  (W15), 1.484 (W10), 1.488 (W075), 1.494 (W05); steps +0.028,
  +0.030, +0.027, +0.020, +0.023, +0.006, +0.004, +0.006.
- U005 (ungated, w = 0.05) at 0.50: P = 0.780225928145786,
  W = 0.736508098319937, P+W = 1.516734026465723, L =
  0.771710880708288. Seed 7 at 0.50: P = 0.842293613206978,
  W = 0.691640277268720.
- U025 (ungated, w = 0.25) at 0.50: P = 0.704271496310541,
  W = 0.756490118729886, P+W = 1.460761615040427. U05 (ungated,
  w = 0.5) at 0.50: P = 0.650589613758561,
  W = 0.765204531401075, P+W = 1.415794145159637.
- Arm F at 0.50 (10-seed means): P = 0.658876044991952,
  W = 0.622898353331061, eureka rate = 239.26 per 100 ticks.
  Ungated at 0.50: P = 0.583620890947024, W = 0.761807902887746,
  P+W = 1.345428793834770, eureka rate = 203.22 per 100 ticks.

## Claims (frozen bars)

- **Y1 — W025 beats ungated on P at sigma_w 0.50.**
  P[W025, 0.50] − P[ungated, 0.50] >= +0.05. Reasoning: the P
  gain lives in the uniform base plus the lock, both of which
  slowing strengthens monotonically as w falls (lock gap at 0.50:
  H +0.066, SLOW +0.147, SLOWER +0.230, W10 +0.306, W05 +0.339)
  — so W025 should keep W05's +0.326 or most of it. The bar is
  +0.05, the same decisive bar as Q1/S1/U1/V1/W1/X1, because the
  expected gain is the same effect, extended.
- **Y2 — W025 beats ungated on P+W at sigma_w 0.50.**
  (P+W)[W025, 0.50] − (P+W)[ungated, 0.50] >= +0.03.
  Reasoning: this is the sum fix V2/W2/X2 passed — the deeper
  arm must hold it. W05 passed it by +0.149; W025 must keep at
  least +0.03 of joint order over ungated.
- **Y3 — W025's P+W at sigma_w 0.50 exceeds frozen W05's
  1.493939200368484 by >= +0.03.** Reasoning: the extension
  must beat the boundary pick — the finer sweep exists to find
  a better w than 0.05, and the bar asks it to be better by at
  least the frozen sum bar (+0.03). If the best w is 0.05
  itself, Y3 fails by construction (gap 0.000) and the boundary
  pick stands. The creeping steps (+0.004, +0.006) say Y3 is
  expected to fail if the creep continues — the bar is kept
  anyway, because moving it would be fitting the bar to the
  expected data.
- **Y4 — W025's P at sigma_w 0.50 >= 0.65.**
  P[W025, 0.50] >= 0.65. Reasoning: hold the band Q3 opened
  (F 0.659, H 0.652, SLOW 0.730, SLOWER 0.809, W10 0.880, W05
  0.910) — the deeper arm must not lose the band while chasing
  the sum.
- **Y5 — the cliff moves right with W025.**
  Cliff[W025] − 0.478 >= +0.05 (frozen ungated cliff).
  Reasoning: the cliff is the band's edge; W05 moved it +0.222
  (edge), and W025 must keep at least +0.05 of that move.
  W05's cliff is already at the grid edge (0.700), so if
  W025's P also never crosses 0.60 within the grid, the edge
  rule returns 0.70 — conservative, as in v0.12.0–v0.14.0 —
  and the result is reported as the edge with the P at 0.70
  alongside it, not as a cliff that moved further.
- **Y6 — mechanism falsifier: the sum curve has ASYMPTOTED.**
  (P+W)[w = 0.025, 0.50] − (P+W)[w = 0.05, 0.50] <= +0.01.
  Reasoning: if the step size keeps halving, the w = 0.025
  step buys ~+0.003 and the curve has asymptoted at ~1.497 —
  the tuned w is effectively the boundary itself, and the
  extension is done. If the step is still > +0.01, the curve
  is still rising and the extension must go slower still
  (w = 0.0125) before combining. The bar is +0.01, the halved
  last step (+0.006) plus margin, frozen here so a still-rising
  curve cannot be called an asymptote. Note the v0.14.0
  precedent: the last step did NOT halve (+0.006 after +0.004),
  so Y6 is expected to be close either way — a fail by a hair
  is still a fail, and a pass by a hair is still a pass.

## Decision rule (frozen)

- If Y3 passes, the extension found a better w — the arc moves
  to the COMBINATION (tuned w + H3 cubic boosts at the tuned w),
  named in the results and NOT built here.
- If Y3 fails but Y6 passes (asymptote confirmed), the tuned w
  is ~0.05 and the arc moves to the combination at w = 0.05.
- If Y6 fails (still rising), the next step is w = 0.0125 BEFORE
  combining.
- Carry the v0.13.0/v0.14.0 decomposition forward either way:
  report the hybrid-vs-ungated sum edge at matched w = 0.025
  (W025 minus U0025 at 0.50), and say whether the combination's
  expected sum gain over the tuned-w hybrid alone is still
  small — the shape bought +0.021 at w = 1.0 and may buy less at
  w = 0.025, where the boost weights have less to redistribute
  (W05's q range is [0.000, 8.916] against H's [0.000, 11.866])
  and the chains are shorter still (W05 chain 1.500 at 0.50).

## Limits (restated for this version)

The world-step factor is a toy time-scale — how fast the world's own
dynamics run relative to the drive and to the source — not a physical
time dilation, not a claim about real time, and not a claim that any
real world can be slowed. The hybrid, the lock, A, eureka, chain and
world keep the meanings frozen in v0.1.0–v0.14.0. Classical toy only;
no claim about real minds, brains, or living organisms. A FAIL is a
result about the toy.
