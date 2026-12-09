# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Preregistration — Extend w to 0.00625: projection-holographic-world, v0.17.0

**Frozen before measurement, December 9, 2026. No bar in this file was fitted
to measured data. The bars AA1–AA7 are the task's, unchanged. v0.1.0's,
v0.2.0's, v0.3.0's, v0.4.0's, v0.5.0's, v0.6.0's, v0.7.0's, v0.8.0's,
v0.9.0's, v0.10.0's, v0.11.0's, v0.12.0's, v0.13.0's, v0.14.0's,
v0.15.0's and v0.16.0's preregs and results are untouched; this file
extends them, it does not revise them.**

## The idea (Jean's directive)

"Do all logic for maximum scientific outcomes" — run the experiment the
v0.16.0 results named as the leading next one, and do NOT build another
gate, weight, amplitude, or boost-shape change. v0.16.0 fired the
prereg's decision rule in its third branch: Z3 failed (+0.013 < +0.03)
AND Z6 failed (+0.013099 > +0.01), so the curve is still rising and
the next step is w = 0.00625 BEFORE combining.

v0.16.0 measured the sum curve at 0.50 across w as 1.349 (H, w = 1.0),
1.377 (W75, frozen), 1.407 (SLOW, frozen), 1.434 (W35, frozen), 1.455
(SLOWER, frozen), 1.477 (W15, frozen), 1.484 (W10), 1.488 (W075),
1.494 (W05), 1.505 (W025), 1.518 (W0125): the steps are +0.028,
+0.030, +0.027, +0.020, +0.023, +0.006, +0.004, +0.006, +0.011,
+0.013 — the last step is the LARGEST since the boundary, for the
fourth halving in a row, so the prereg's halving extrapolation
(w = 0.0125 buys ~+0.003, asymptote ~1.508) was wrong in both halves
again: measured W0125 is 1.518205, above the expected asymptote.
The sum does not turn by w = 0.0125, and it does not asymptote
either. It creeps, and the creep is speeding up. v0.17.0 extends
the sweep one more halving — w = 0.00625 — to find whether the sum
turns or asymptotes at the next halving, judged at the main
condition and above, where the smallest w wins. At +0.013 per
halving and rising, the +0.03 bar over W0125 sits about two more
halvings away — if the steps hold — so AA3 is expected to fail
again if the creep continues at its current pace, and AA6 is
expected to be close either way (the last step was +0.013, the
bar is +0.01, and the step grew last time). Those expectations are
written here so a pass would be a surprise, not a foregone
conclusion.

The composition of the step changed at v0.16.0, and that matters
for what AA6 can mean: the P gain per halving is no longer
accelerating (+0.021 for W05 → W025, +0.015 for W025 → W0125),
while the W cost per step has nearly vanished (−0.010 for
W05 → W025, −0.002 for W025 → W0125) — the sum step now grows
because the W bill stops growing, not because P accelerates. If
that composition holds, the step at w = 0.00625 is carried by a
P gain that is itself decelerating against a W bill that is
already ~0 — so AA6 could pass even while P keeps climbing, and
a pass would mean the sum has asymptoted, not that P has.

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
arms; gate 16 proved it for the extension arms; gate 17 proved it
for the deeper arm; gate 18 proved it for the finer arm and its
ungated control; gate 19 proves it for the finest arm and its
ungated control).

### The measure window (frozen, same as v0.12.0–v0.16.0)

Fixed in TICKS: the last 500 ticks (ticks 1500–1999), the same window
as P/W in every version. Every arm gets the same number of drive
ticks; the comparison is at fixed wall-clock. The slow world is in
quasi-steady state by the measure window: the phase relaxation rate
is ≈ w * DT * (2*KAPPA + KP) = w * 0.103 per tick, so the time
constant is ≈ 10/w ticks — 1600 ticks at w = 0.00625, under ONE time
constant before the window opens at tick 1500. That is less margin
than w = 0.0125 had (800 ticks, 1.875 time constants), and v0.16.0
showed the world is still moving inside the window even at 7.5 time
constants (W05), so W00625 will almost certainly drift too.

### The drift decision (frozen BEFORE measuring — the critical choice)

**Measure the drift explicitly; do NOT lengthen the run.** This is the
same choice v0.16.0 made, and it is made here for a stronger reason
than comparability alone — though comparability still holds:
lengthening the run would change the measure window and break
comparability with every frozen value in the arc (all of them are
window averages over ticks 1500–1999), including the frozen W0125
sum 1.518204534399183 that AA3 is judged against. The stronger
reason is what v0.16.0's drift check actually showed: the drift is
NOT a settling transient. W025 (3.75 time constants before the
window) drifts by as much as W0125 (1.875 time constants), in the
same directions — the world keeps being pulled toward psi and away
from chi across the window in every slowed arm — so the
single-relaxation picture (one time constant, then steady state)
is incomplete for the slow-world regime: the drive keeps
accumulating. Lengthening the run would not buy a settled state;
it would only move the window later, while breaking the frozen
comparisons. The remedy, if any is needed, is a future protocol
change (a longer run with the frozen arms re-measured in the same
new window), which is a decision for a later prereg, not this one.
Concretely, in the run script, for seeds 7, 42 and 21 at sigma_w
0.50, the returned p_series/w_series (500 per-tick values over the
measure window) of W00625, U000625 and W0125 (re-measured) are
split into the first half (ticks 1500–1749) and the second half
(ticks 1750–1999), and the first-half vs second-half P/W/sum are
printed and stored. run_projection is deterministic, so these are
the same runs as the grid sweep, not new measurements. If the step
W00625 − W0125 is smaller than the drift scale, the verdict on AA6
is reported with that uncertainty attached — the bar is NOT moved,
and a fail by a hair is still a fail. **A FAIL stands by the frozen
rule even if its margin is below the drift scale; it is recorded
honestly with the uncertainty attached, not re-judged.**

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

- **W00625** — hybrid H with world step w = 0.00625.
- **W0125** — hybrid H with world step w = 0.0125 (v0.16.0 arm,
  re-measured, so the finest step is judged in-run).
- **H** — frozen hybrid at w = 1.0, re-measured in the same run.
- **U** — ungated (empathy allocation) at w = 1.0, re-measured.
- **U000625** — ungated at w = 0.00625 (control: does slowing help the
  ungated arm too at the finest extension, or only the hybrid?).
  Keeps the v0.13.0/v0.14.0/v0.15.0/v0.16.0 decomposition honest at
  w = 0.00625.
- **F** — phase-locked broadcast (blind, uniform boosts) at w = 1.0,
  re-measured as a diagnostic (keeps gate 6c alive).

The ONLY difference between the finest arm (W00625) and W0125 is the
world-step factor; the drive, the boosts, the source and the noise
definition are identical in all of them.

## Contrast

- Finer hybrid vs W0125 vs hybrid (H) vs phase-locked broadcast
  (F, diagnostic) vs ungated (U) vs ungated-at-w control (U000625),
  same spooky+blend configuration, cascades ON, gamma 0, drive
  budget A = 0.02 (mean), source sigma 0.20, same 10 seeds. H, F
  and U are re-measured in this run (frozen v0.9.0/v0.8.0/v0.4.0
  values must reproduce — see gates 6, 12 and 14/15/16/17/18/19).
- Cliff sweep: sigma_w in {0.20, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65,
  0.70}, all six modes, 10 seeds each. The cliff for a mode is
  the sigma_w where the 10-seed mean P crosses 0.60 downward,
  linearly interpolated on the fine grid {0.40, 0.45, 0.50, 0.55,
  0.60, 0.65, 0.70} only (same grid and edge rules as v0.4.0–
  v0.16.0).
- Main condition for AA1–AA4, AA6 and AA7: sigma_w 0.50, all arms.

## Frozen reference values (from results_projection_v0.16.0_data.json, results_projection_v0.15.0_data.json, results_projection_v0.14.0_data.json, results_projection_v0.13.0_data.json, results_projection_v0.12.0_data.json, results_projection_v0.9.0_data.json, results_projection_v0.8.0_data.json and results_projection_v0.4.0_data.json)

- Hybrid H at 0.50 (10-seed means): P = 0.652360996812894,
  W = 0.696979426496893, P+W = 1.349340423309787, eureka rate =
  236.76 per 100 ticks, chain mean = 14.199. Seed 7 at 0.50:
  P = 0.688795613864028, W = 0.564627828943480.
- Hybrid H cliff = 0.5501634; frozen ungated cliff = 0.478
  (v0.4.0–v0.16.0); frozen F cliff = 0.5488126.
- W0125 (w = 0.0125) at 0.50: P = 0.946031434564438,
  W = 0.572173099834745, P+W = 1.518204534399183, L =
  0.936694585659298, eureka rate = 32.20 per 100 ticks, chain
  mean = 1.323. Seed 7 at 0.50: P = 0.958092863447413,
  W = 0.542412155374869. W0125 cliff = 0.700 (grid edge: P never
  crosses 0.60 within the grid). Per-seed W0125 P at 0.50:
  0.958, 0.959, 0.919, 0.964, 0.930, 0.928, 0.929, 0.954,
  0.956, 0.963 (10/10 >= 0.60; tightest spread in the arc,
  0.919–0.964).
- U00125 (ungated, w = 0.0125) at 0.50: P = 0.791838158186316,
  W = 0.746532581887274, P+W = 1.538370740073591, L =
  0.784812372560988. Seed 7 at 0.50: P = 0.837003431272945,
  W = 0.720005392956116. U00125 cliff = 0.700 (grid edge).
- W025 (w = 0.025) at 0.50: P = 0.930964302985689,
  W = 0.574141348485042, P+W = 1.505105651470731, L =
  0.920886572768132, eureka rate = 47.72 per 100 ticks, chain
  mean = 1.344. Seed 7 at 0.50: P = 0.947476108517629,
  W = 0.538710644530637. W025 cliff = 0.700 (grid edge: P never
  crosses 0.60 within the grid).
- U0025 (ungated, w = 0.025) at 0.50: P = 0.793165641147872,
  W = 0.731448640456319, P+W = 1.524614281604191, L =
  0.789011503851915. Seed 7 at 0.50: P = 0.851380321191123,
  W = 0.689474117402981.
- W05 (w = 0.05) at 0.50: P = 0.909711306307089,
  W = 0.584227894061395, P+W = 1.493939200368484, L =
  0.897581352615549, eureka rate = 70.14 per 100 ticks, chain
  mean = 1.500. Seed 7 at 0.50: P = 0.931339743447919,
  W = 0.541898969543431. W05 cliff = 0.700 (grid edge).
- W075 (w = 0.075) at 0.50: P = 0.893327843505126,
  W = 0.594361439107585, P+W = 1.487689282612711.
- W10 (w = 0.10) at 0.50: P = 0.879721992624285,
  W = 0.603833603925034, P+W = 1.483555596549319. W10 cliff =
  0.700 (grid edge).
- SLOWER (w = 0.25) at 0.50: P = 0.809169278863171,
  W = 0.645454281312173, P+W = 1.454623560175344.
- W15 (w = 0.15) at 0.50: P = 0.856539557691175,
  W = 0.620678462154542, P+W = 1.477218019845717.
- Sum curve at 0.50 across w (frozen v0.16.0): 1.349 (H, w = 1.0),
  1.377 (W75), 1.407 (SLOW), 1.434 (W35), 1.455 (SLOWER), 1.477
  (W15), 1.484 (W10), 1.488 (W075), 1.494 (W05), 1.505 (W025),
  1.518 (W0125); steps +0.028, +0.030, +0.027, +0.020, +0.023,
  +0.006, +0.004, +0.006, +0.011, +0.013.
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
- Matched-w hybrid sum edges at 0.50 (frozen): SLOW − U05 −0.009,
  SLOWER − U025 −0.006, W05 − U005 −0.023, W025 − U0025 −0.020,
  W0125 − U00125 −0.020166.
- Lock gaps at 0.50 (frozen): H +0.066, W025 +0.362, W0125 +0.378
  (largest in the arc); U00125 +0.226. Realized q ranges at 0.50:
  H [0.000, 11.866], W025 [0.000, 9.704], W0125 [0.000, 8.229].
- Drift at 0.50 (frozen v0.16.0, first vs second half of the
  window): W0125 seed 7 P +0.018, W −0.058, sum −0.040; seed 42
  P +0.019, W −0.017, sum +0.002; seed 21 P +0.008, W −0.015,
  sum −0.006. U00125 seed 7 P +0.064, W −0.042, sum +0.023;
  seed 42 P +0.028, W −0.007, sum +0.022; seed 21 P −0.002,
  W −0.023, sum −0.025. W025 seed 7 P +0.026, W −0.071, sum
  −0.046; seed 42 P +0.024, W −0.007, sum +0.017; seed 21
  P +0.005, W +0.011, sum +0.015. The drift scale on the sum is
  a few hundredths per seed and seed-dependent in sign.

## Claims (frozen bars)

- **AA1 — W00625 beats ungated on P at sigma_w 0.50.**
  P[W00625, 0.50] − P[ungated, 0.50] >= +0.05. Reasoning: the P
  gain lives in the uniform base plus the lock, both of which
  slowing strengthens monotonically as w falls (lock gap at 0.50:
  H +0.066, SLOW +0.147, SLOWER +0.230, W10 +0.306, W05 +0.339,
  W025 +0.362, W0125 +0.378) — so W00625 should keep W0125's
  +0.362 or most of it. The bar is +0.05, the same decisive bar
  as Q1/S1/U1/V1/W1/X1/Y1/Z1, because the expected gain is the
  same effect, extended.
- **AA2 — W00625 beats ungated on P+W at sigma_w 0.50.**
  (P+W)[W00625, 0.50] − (P+W)[ungated, 0.50] >= +0.03.
  Reasoning: this is the sum fix V2/W2/X2/Y2/Z2 passed — the
  finest arm must hold it. W0125 passed it by +0.173; W00625
  must keep at least +0.03 of joint order over ungated.
- **AA3 — W00625's P+W at sigma_w 0.50 exceeds frozen W0125's
  1.518204534399183 by >= +0.03.** Reasoning: the extension
  must beat the boundary pick — the finer sweep exists to find
  a better w than 0.0125, and the bar asks it to be better by at
  least the frozen sum bar (+0.03). If the best w is 0.0125
  itself, AA3 fails by construction (gap 0.000) and the boundary
  pick stands. The creeping steps (+0.011, +0.013) say AA3 is
  expected to fail if the creep continues at its current pace —
  the bar is kept anyway, because moving it would be fitting
  the bar to the expected data.
- **AA4 — W00625's P at sigma_w 0.50 >= 0.65.**
  P[W00625, 0.50] >= 0.65. Reasoning: hold the band Q3 opened
  (F 0.659, H 0.652, SLOW 0.730, SLOWER 0.809, W10 0.880, W05
  0.910, W025 0.931, W0125 0.946) — the finest arm must not lose
  the band while chasing the sum.
- **AA5 — the cliff moves right with W00625.**
  Cliff[W00625] − 0.478 >= +0.05 (frozen ungated cliff).
  Reasoning: the cliff is the band's edge; W0125 moved it +0.222
  (edge), and W00625 must keep at least +0.05 of that move.
  W0125's cliff is already at the grid edge (0.700), so if
  W00625's P also never crosses 0.60 within the grid, the edge
  rule returns 0.70 — conservative, as in v0.12.0–v0.16.0 —
  and the result is reported as the edge with the P at 0.70
  alongside it, not as a cliff that moved further.
- **AA6 — mechanism falsifier: the sum curve has ASYMPTOTED.**
  (P+W)[w = 0.00625, 0.50] − (P+W)[w = 0.0125, 0.50] <= +0.01.
  Reasoning: if the step size keeps halving, the w = 0.00625
  step buys ~+0.003 and the curve has asymptoted at ~1.521 —
  the tuned w is effectively the boundary itself, and the
  extension is done. If the step is still > +0.01, the curve
  is still rising and the extension must go slower still
  (w = 0.003125) before combining. The bar is +0.01, the halved
  last step (+0.013) plus margin, frozen here so a still-rising
  curve cannot be called an asymptote. Note the v0.16.0
  precedent: the last step did NOT halve (+0.013 after +0.011),
  it GREW — so AA6 is expected to be close either way; a fail by
  a hair is still a fail, and a pass by a hair is still a pass.
  The drift check qualifies this claim: if the measured step
  is smaller than the drift scale, the verdict is reported
  with that uncertainty attached, and the bar is still not
  moved. **A FAIL stands by the frozen rule even if its margin
  is below the drift scale.**
- **AA7 — matched-w claim: the hybrid must stop losing the sum
  at matched w.** (P+W)[W00625, 0.50] − (P+W)[U000625, 0.50] >= 0.
  Reasoning: at matched w the hybrid's sum edge over ungated
  is −0.009 (w = 0.5), −0.006 (w = 0.25), −0.023 (w = 0.05),
  −0.020 (w = 0.025), −0.020166 (w = 0.0125) — negative at every
  slowed w, with no sign of turning back. The hybrid's
  allocation advantage (+0.004 at w = 1.0) is a w = 1.0 effect
  that reverses when the world slows. AA7 asks whether the
  finest extension finally turns it: if the hybrid still loses
  the sum at matched w = 0.00625, then the hybrid's contribution
  at slow w is P only, bought with more W than it returns, and
  the combination's expected sum gain over the tuned-w hybrid
  alone is ~0. The bar is 0 — parity — because any negative
  edge, however small, is still a loss. AA7 is expected to fail
  on the v0.16.0 trend; a pass would be a surprise, and it would
  reopen the combination's sum case.

## Decision rule (frozen)

- If AA3 passes, the extension found a better w — the arc moves
  to the COMBINATION (tuned w + H3 cubic boosts at the tuned w),
  named in the results and NOT built here.
- If AA3 fails but AA6 passes (asymptote confirmed), the tuned w
  is ~0.0125 and the arc moves to the combination at w = 0.0125.
- If AA6 fails (still rising), the next step is w = 0.003125 BEFORE
  combining.
- Carry the v0.13.0/v0.14.0/v0.15.0/v0.16.0 decomposition forward either
  way: report the hybrid-vs-ungated sum edge at matched
  w = 0.00625 (W00625 minus U000625 at 0.50, i.e. AA7), and say
  whether the combination's expected sum gain over the tuned-w
  hybrid alone is still small — the shape bought +0.021 at
  w = 1.0 and may buy less at w = 0.00625, where the boost
  weights have less to redistribute (W0125's q range is
  [0.000, 8.229] against H's [0.000, 11.866]) and the chains
  are shorter still (W0125 chain 1.323 at 0.50, and the finest
  arm's chains will be shorter again).

## Limits (restated for this version)

The world-step factor is a toy time-scale — how fast the world's own
dynamics run relative to the drive and to the source — not a physical
time dilation, not a claim about real time, and not a claim that any
real world can be slowed. The hybrid, the lock, A, eureka, chain and
world keep the meanings frozen in v0.1.0–v0.16.0. Classical toy only;
no claim about real minds, brains, or living organisms. A FAIL is a
result about the toy.
