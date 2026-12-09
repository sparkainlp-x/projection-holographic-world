# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Preregistration — Extend w below 0.10: projection-holographic-world, v0.14.0

**Frozen before measurement, December 8, 2026. No bar in this file was fitted
to measured data. The bars X1–X6 are the task's, unchanged. v0.1.0's,
v0.2.0's, v0.3.0's, v0.4.0's, v0.5.0's, v0.6.0's, v0.7.0's, v0.8.0's,
v0.9.0's, v0.10.0's, v0.11.0's, v0.12.0's and v0.13.0's preregs and
results are untouched; this file extends them, it does not revise them.**

## The idea (Jean's directive)

"Do all logic for maximum scientific outcomes" — run the experiment the
v0.13.0 results named as the leading next one, and do NOT build another
gate, weight, amplitude, or boost-shape change. v0.13.0 fired the
prereg's decision rule in the extend-first branch: W3 failed
(+0.029 < +0.03) while W2 passed, AND W6 failed with the smallest w
winning everywhere, so the arc must first extend the sweep below 0.10
before combining, because the tuned w is not yet found.

v0.13.0 measured the sum curve at 0.50 across w as 1.349 (H, w = 1.0),
1.377 (W75), 1.407 (SLOW), 1.434 (W35), 1.455 (SLOWER), 1.477 (W15),
1.484 (W10): the steps are +0.028, +0.030, +0.027, +0.020, +0.023,
+0.006 — the last step buys only 0.006, so the curve is flattening
hard as it approaches the boundary, and the +0.03 bar over SLOWER
sits just past what the sweep reaches. v0.14.0 extends the sweep
below 0.10 — w = 0.075 and w = 0.05 — to find whether the sum turns
or asymptotes, judged at the main condition and above, where the
smallest w wins. The flattening says the extension is cheap: if the
step size keeps halving, w = 0.05 buys ~+0.003 and the asymptote is
~1.487, still short of X3's bar (frozen W10 1.483556 + 0.03 =
1.513556). The extension is therefore expected to find the
asymptote, not a new cliff-edge gain — and X3 is expected to fail
if the flattening continues. That expectation is written here so a
pass would be a surprise, not a foregone conclusion.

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
arms; gate 16 proves it for the extension arms).

### The measure window (frozen, same as v0.12.0/v0.13.0)

Fixed in TICKS: the last 500 ticks (ticks 1500–1999), the same window
as P/W in every version. Every arm gets the same number of drive
ticks; the comparison is at fixed wall-clock. The slow world is in
quasi-steady state by the measure window: the phase relaxation rate
is ≈ w * DT * (2*KAPPA + KP) = w * 0.103 per tick, so the time
constant is ≈ 10/w ticks — 133 ticks at w = 0.075, 200 ticks at
w = 0.05 — against 1500 projection ticks. Even the slowest arm
(w = 0.05) has relaxed for 7.5 time constants before the window
opens. (If the measured P/W series show a drift across the window,
that will be reported — the series are stored.)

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

- **W075** — hybrid H with world step w = 0.075.
- **W05** — hybrid H with world step w = 0.05.
- **W10** — hybrid H with world step w = 0.10 (v0.13.0 arm,
  re-measured).
- **H** — frozen hybrid at w = 1.0, re-measured in the same run.
- **U** — ungated (empathy allocation) at w = 1.0, re-measured.
- **U005** — ungated at w = 0.05 (control: does slowing help the
  ungated arm too at the extension depth, or only the hybrid?).
  Keeps the v0.13.0 decomposition honest at w = 0.05.
- **F** — phase-locked broadcast (blind, uniform boosts) at w = 1.0,
  re-measured as a diagnostic (keeps gate 6c alive).

The ONLY difference between the extension arms (W075, W05) and W10
is the world-step factor; the drive, the boosts, the source and the
noise definition are identical in all of them.

## Contrast

- Extension hybrids vs W10 vs hybrid (H) vs phase-locked broadcast
  (F, diagnostic) vs ungated (U) vs ungated-at-w control (U005),
  same spooky+blend configuration, cascades ON, gamma 0, drive
  budget A = 0.02 (mean), source sigma 0.20, same 10 seeds. H, F
  and U are re-measured in this run (frozen v0.9.0/v0.8.0/v0.4.0
  values must reproduce — see gates 6, 12 and 14/15/16).
- Cliff sweep: sigma_w in {0.20, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65,
  0.70}, all seven modes, 10 seeds each. The cliff for a mode is
  the sigma_w where the 10-seed mean P crosses 0.60 downward,
  linearly interpolated on the fine grid {0.40, 0.45, 0.50, 0.55,
  0.60, 0.65, 0.70} only (same grid and edge rules as v0.4.0–
  v0.13.0).
- Main condition for X1–X4 and X6: sigma_w 0.50, all arms.
- **"Best-w hybrid" (frozen selection rule, decided before
  measuring):** the extension arm (W075, W05) with the higher
  10-seed mean P+W at sigma_w 0.50. The extension optimizes the
  sum, so the sum selects the winner. X1, X2, X4 and X5 are judged
  on that arm. The rule is frozen here so the winner cannot be
  chosen post hoc. (If two arms tie on P+W to within 1e-12, the
  one with the higher P at 0.50 wins; no tie is expected.) Note
  the rule selects among the EXTENSION arms only: if W10 beats
  both extension arms, the extension found nothing better, and
  X3 fails — that is the honest outcome, and the best arm is
  still an extension arm for X1/X2/X4/X5.

## Frozen reference values (from results_projection_v0.13.0_data.json, results_projection_v0.12.0_data.json, results_projection_v0.9.0_data.json, results_projection_v0.8.0_data.json and results_projection_v0.4.0_data.json)

- Hybrid H at 0.50 (10-seed means): P = 0.652360996812894,
  W = 0.696979426496893, P+W = 1.349340423309787, eureka rate =
  236.76 per 100 ticks, chain mean = 14.199. Seed 7 at 0.50:
  P = 0.688795613864028, W = 0.564627828943480.
- Hybrid H cliff = 0.5501634; frozen ungated cliff = 0.478
  (v0.4.0–v0.13.0); frozen F cliff = 0.5488126.
- W10 (w = 0.10) at 0.50: P = 0.879721992624285,
  W = 0.603833603925034, P+W = 1.483555596549319, L =
  0.865240653544817, eureka rate = 97.80 per 100 ticks, chain
  mean = 1.868. Seed 7 at 0.50: P = 0.906068271152223,
  W = 0.550356978034679. W10 cliff = 0.700 (grid edge: P never
  crosses 0.60 within the grid).
- SLOWER (w = 0.25) at 0.50: P = 0.809169278863171,
  W = 0.645454281312173, P+W = 1.454623560175344.
- W15 (w = 0.15) at 0.50: P = 0.856539557691175,
  W = 0.620678462154542, P+W = 1.477218019845717.
- Sum curve at 0.50 across w (frozen v0.13.0): 1.349 (H, w = 1.0),
  1.377 (W75), 1.407 (SLOW), 1.434 (W35), 1.455 (SLOWER), 1.477
  (W15), 1.484 (W10); steps +0.028, +0.030, +0.027, +0.020,
  +0.023, +0.006.
- U025 (ungated, w = 0.25) at 0.50: P = 0.704271496310541,
  W = 0.756490118729886, P+W = 1.460761615040427. U05 (ungated,
  w = 0.5) at 0.50: P = 0.650589613758561,
  W = 0.765204531401075, P+W = 1.415794145159637.
- Arm F at 0.50 (10-seed means): P = 0.658876044991952,
  W = 0.622898353331061, eureka rate = 239.26 per 100 ticks.
  Ungated at 0.50: P = 0.583620890947024, W = 0.761807902887746,
  P+W = 1.345428793834770, eureka rate = 203.22 per 100 ticks.

## Claims (frozen bars)

- **X1 — the best-w hybrid beats ungated on P at sigma_w 0.50.**
  P[best-w, 0.50] − P[ungated, 0.50] >= +0.05. Reasoning: the P
  gain lives in the uniform base plus the lock, both of which
  slowing strengthens monotonically as w falls (lock gap at 0.50:
  H +0.066, SLOW +0.147, SLOWER +0.230, W10 +0.306) — so the
  best extension arm should keep W10's +0.296 or most of it.
  The bar is +0.05, the same decisive bar as Q1/S1/U1/V1/W1,
  because the expected gain is the same effect, extended.
- **X2 — the best-w hybrid beats ungated on P+W at sigma_w 0.50.**
  (P+W)[best-w, 0.50] − (P+W)[ungated, 0.50] >= +0.03.
  Reasoning: this is the sum fix V2/W2 passed — the extension
  must hold it. W10 passed it by +0.138; the best extension arm
  must keep at least +0.03 of joint order over ungated.
- **X3 — the best-w hybrid's P+W at sigma_w 0.50 exceeds frozen
  W10's 1.483555596549319 by >= +0.03.** Reasoning: the
  extension must beat the boundary pick — the finer sweep exists
  to find a better w than 0.10, and the bar asks it to be better
  by at least the frozen sum bar (+0.03). If the best w is 0.10
  itself, X3 fails by construction (gap 0.000) and the boundary
  pick stands. The flattening last step (+0.006) says X3 is
  expected to fail if the step size keeps halving — the bar is
  kept anyway, because moving it would be fitting the bar to the
  expected data.
- **X4 — the best-w hybrid's P at sigma_w 0.50 >= 0.65.**
  P[best-w, 0.50] >= 0.65. Reasoning: hold the band Q3 opened
  (F 0.659, H 0.652, SLOW 0.730, SLOWER 0.809, W10 0.880) — the
  extension must not lose the band while chasing the sum.
- **X5 — the cliff moves right with the best-w hybrid.**
  Cliff[best-w] − 0.478 >= +0.05 (frozen ungated cliff).
  Reasoning: the cliff is the band's edge; W10 moved it +0.222
  (edge), and the extension must keep at least +0.05 of that
  move. W10's cliff is already at the grid edge (0.700), so if
  the best extension arm's P also never crosses 0.60 within the
  grid, the edge rule returns 0.70 — conservative, as in
  v0.12.0/v0.13.0 — and the result is reported as the edge with
  the P at 0.70 alongside it, not as a cliff that moved further.
- **X6 — mechanism falsifier: the sum curve has ASYMPTOTED.**
  (P+W)[w = 0.05, 0.50] − (P+W)[w = 0.10, 0.50] <= +0.01.
  Reasoning: if the step size keeps halving, the w = 0.05 step
  buys ~+0.003 and the curve has asymptoted at ~1.487 — the
  tuned w is effectively the boundary itself, and the extension
  is done. If the step is still > +0.01, the curve is still
  rising and the extension must go slower still (w = 0.025)
  before combining. The bar is +0.01, the halved last step
  (+0.006) plus margin, frozen here so a still-rising curve
  cannot be called an asymptote.

## Decision rule (frozen)

- If X3 passes, the extension found a better w — the arc moves
  to the COMBINATION (tuned w + H3 cubic boosts at the tuned w),
  named in the results and NOT built here.
- If X3 fails but X6 passes (asymptote confirmed), the tuned w
  is ~0.10 and the arc moves to the combination at w = 0.10.
- If X6 fails (still rising), the next step is w = 0.025 BEFORE
  combining.
- Carry the v0.13.0 decomposition forward either way: report
  the hybrid-vs-ungated sum edge at matched w = 0.05 (best-w
  minus U005 at 0.50), and say whether the combination's
  expected sum gain over the tuned-w hybrid alone is still
  small — the shape bought +0.022 at w = 1.0 and may buy less at
  w = 0.05, where the boost weights have less to redistribute
  (W10's q range is [0.000, 8.891] against H's [0.000, 11.866]).

## Limits (restated for this version)

The world-step factor is a toy time-scale — how fast the world's own
dynamics run relative to the drive and to the source — not a physical
time dilation, not a claim about real time, and not a claim that any
real world can be slowed. The hybrid, the lock, A, eureka, chain and
world keep the meanings frozen in v0.1.0–v0.13.0. Classical toy only;
no claim about real minds, brains, or living organisms. A FAIL is a
result about the toy.
