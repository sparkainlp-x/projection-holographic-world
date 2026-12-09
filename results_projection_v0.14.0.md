# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Results — Extend w below 0.10: projection-holographic-world, v0.14.0

Measured 2026-12-08 (~22:34 EST). Run time ~3m52 s, exit 0. Tests 94/94
pass on Python 3.12 and 3.11. All sixteen regression gates passed
first time: the source BOTH mean var ratio reproduces the frozen
v0.2.0 value 0.9158506620072608, gamma 0 cascade off reproduces the
frozen v0.1.0 empathy P/W for seed 7 (P = 0.730825, W = 0.841957),
gamma 0 cascade ON spooky OFF reproduces the frozen v0.2.0 empathy
P/W for seed 7 (P = 0.742710, W = 0.828242), gate forced ON
reproduces the frozen v0.3.0 spooky empathy P/W for seed 7
(P = 0.753815, W = 0.820593), each gated arm forced ON with scale
1.0 (A, B, C, P, Q) reproduces the same frozen v0.3.0 values, each
modulation variant with its weight frozen to a constant 1.0
reproduces the same frozen v0.3.0 values (gate 9), the feed-forward
arm F (blind) with cascade/spooky OFF reproduces the frozen v0.1.0
blind values (gate 10, seed 7 P = 0.827434 / W = 0.820491 and the
10-seed mean P = 0.779558 / W = 0.882587), the hybrid arm H with
its boost weights frozen uniform (override 1.0) reproduces the
frozen v0.8.0 Arm F values (gate 11, 10-seed mean P = 0.658876 /
W = 0.622898 and seed-7 P = 0.702842 / W = 0.500284 at 0.50), the
re-measured H arm reproduces the frozen v0.9.0 hybrid values
(gate 12, 10-seed mean P = 0.652361 / W = 0.696979 and seed-7
P = 0.688796 / W = 0.564628 at 0.50), each steeper arm with its
exponent set to 1.0 reproduces the frozen v0.9.0 hybrid values
(gate 13, both H2 and H3 code paths, 10-seed mean and seed-7 at
0.50), each slower-world arm with its world step restored to 1.0
reproduces the frozen v0.9.0 hybrid values (gate 14, both SLOW
and SLOWER code paths, 10-seed mean and seed-7 at 0.50), each
tuned-w arm with its world step restored to 1.0 reproduces the
frozen v0.9.0 hybrid values (gate 15, all four W75/W35/W15/W10
code paths, 10-seed mean and seed-7 at 0.50), each extension arm
with its world step restored to 1.0 reproduces the frozen v0.9.0
hybrid values (gate 16, NEW: both W075 and W05 code paths,
10-seed mean and seed-7 at 0.50), arm V reproduces the frozen
v0.4.0 gated seed-7 P/W at 0.50 (P = 0.563402, W = 0.614590),
the pooled-threshold run reproduces the frozen v0.5.0 Arm B
values (10-seed mean P = 0.522016 / W = 0.717419 and seed-7
P = 0.605443 / W = 0.650172 at 0.50), and the ungated arm
reproduces the frozen v0.4.0 ungated values (seed 7 at 0.20;
10-seed mean P 0.583621 / W 0.761808 at 0.50) while the
re-measured F arm reproduces the frozen v0.8.0 Arm F 10-seed
mean at 0.50 (gate 6c). The re-measured W10 arm reproduces the
frozen v0.13.0 W10 values (not a numbered gate: 10-seed mean
P = 0.879722 / W = 0.603834 and seed-7 P = 0.906068 /
W = 0.550357 at 0.50). 762 runs. Targets D* from the frozen
v0.1.0 Phase 1 reference (never re-measured).

**Score: 4/6 claims PASS. The extension buys a real but small
sum step (+0.010 over W10) that misses both bars it was judged
against — the extension bar by 0.020 and the asymptote bar by
0.0004 — so the curve is still rising, and the next step is
w = 0.025 before combining.**

## Main condition (source sigma 0.20, spooky+blend, cascades ON, drive A = 0.02, gamma 0, 10-seed means)

| sigma_w | mode | P | W | P+W | L | D_src | chain mean | rate/100t |
|---|---|---|---|---|---|---|---|---|
| 0.20 | U | 0.740 | 0.862 | 1.601 | 0.722 | 0.9394 | 4.466 | 98.12 |
| 0.20 | F | 0.835 | 0.839 | 1.674 | 0.803 | 0.9394 | 6.304 | 158.66 |
| 0.20 | H | 0.821 | 0.844 | 1.666 | 0.792 | 0.9394 | 6.165 | 149.16 |
| 0.20 | W10 | 0.954 | 0.624 | 1.578 | 0.941 | 0.9394 | 1.717 | 35.16 |
| 0.20 | W075 | 0.957 | 0.612 | 1.569 | 0.945 | 0.9394 | 1.555 | 29.52 |
| 0.20 | W05 | 0.960 | 0.602 | 1.562 | 0.949 | 0.9394 | 1.464 | 21.70 |
| 0.20 | U005 | 0.818 | 0.754 | 1.572 | 0.816 | 0.9394 | 1.242 | 18.90 |
| 0.40 | U | 0.652 | 0.812 | 1.464 | 0.628 | 0.9394 | 7.344 | 175.96 |
| 0.40 | F | 0.756 | 0.742 | 1.498 | 0.725 | 0.9394 | 9.577 | 224.32 |
| 0.40 | H | 0.727 | 0.770 | 1.497 | 0.698 | 0.9394 | 9.056 | 211.70 |
| 0.40 | W10 | 0.912 | 0.608 | 1.520 | 0.899 | 0.9394 | 1.664 | 78.64 |
| 0.40 | W075 | 0.921 | 0.598 | 1.519 | 0.909 | 0.9394 | 1.525 | 66.20 |
| 0.40 | W05 | 0.932 | 0.587 | 1.519 | 0.921 | 0.9394 | 1.465 | 53.70 |
| 0.40 | U005 | 0.805 | 0.735 | 1.540 | 0.801 | 0.9394 | 1.436 | 46.06 |
| 0.45 | U | 0.621 | 0.791 | 1.412 | 0.596 | 0.9394 | 9.943 | 191.44 |
| 0.45 | F | 0.705 | 0.683 | 1.388 | 0.671 | 0.9394 | 11.713 | 230.34 |
| 0.45 | H | 0.695 | 0.741 | 1.435 | 0.665 | 0.9394 | 11.601 | 225.86 |
| 0.45 | W10 | 0.897 | 0.606 | 1.503 | 0.883 | 0.9394 | 1.754 | 87.06 |
| 0.45 | W075 | 0.908 | 0.596 | 1.504 | 0.895 | 0.9394 | 1.633 | 77.52 |
| 0.45 | W05 | 0.921 | 0.585 | 1.507 | 0.910 | 0.9394 | 1.468 | 62.94 |
| 0.45 | U005 | 0.794 | 0.736 | 1.530 | 0.787 | 0.9394 | 1.490 | 53.34 |
| 0.50 | U | 0.584 | 0.762 | 1.345 | 0.559 | 0.9394 | 10.952 | 203.22 |
| 0.50 | F | 0.659 | 0.623 | 1.282 | 0.636 | 0.9394 | 13.367 | 239.26 |
| 0.50 | H | 0.652 | 0.697 | 1.349 | 0.625 | 0.9394 | 14.199 | 236.76 |
| 0.50 | W10 | 0.880 | 0.604 | 1.484 | 0.865 | 0.9394 | 1.868 | 97.80 |
| 0.50 | W075 | 0.893 | 0.594 | 1.488 | 0.880 | 0.9394 | 1.640 | 84.52 |
| 0.50 | W05 | 0.910 | 0.584 | 1.494 | 0.898 | 0.9394 | 1.500 | 70.14 |
| 0.50 | U005 | 0.780 | 0.737 | 1.517 | 0.772 | 0.9394 | 1.447 | 55.86 |
| 0.55 | U | 0.530 | 0.721 | 1.251 | 0.506 | 0.9394 | 12.033 | 208.74 |
| 0.55 | F | 0.599 | 0.571 | 1.169 | 0.578 | 0.9394 | 15.310 | 245.74 |
| 0.55 | H | 0.600 | 0.642 | 1.242 | 0.579 | 0.9394 | 14.353 | 242.86 |
| 0.55 | W10 | 0.860 | 0.601 | 1.461 | 0.845 | 0.9394 | 1.954 | 107.36 |
| 0.55 | W075 | 0.877 | 0.593 | 1.469 | 0.863 | 0.9394 | 1.781 | 93.82 |
| 0.55 | W05 | 0.897 | 0.583 | 1.479 | 0.884 | 0.9394 | 1.564 | 76.96 |
| 0.55 | U005 | 0.765 | 0.735 | 1.500 | 0.755 | 0.9394 | 1.507 | 59.28 |
| 0.60 | U | 0.403 | 0.593 | 0.995 | 0.381 | 0.9394 | 11.682 | 197.82 |
| 0.60 | F | 0.508 | 0.512 | 1.020 | 0.481 | 0.9394 | 15.708 | 240.86 |
| 0.60 | H | 0.497 | 0.525 | 1.023 | 0.470 | 0.9394 | 15.294 | 238.08 |
| 0.60 | W10 | 0.838 | 0.597 | 1.435 | 0.822 | 0.9394 | 2.111 | 113.42 |
| 0.60 | W075 | 0.858 | 0.591 | 1.449 | 0.843 | 0.9394 | 1.919 | 101.32 |
| 0.60 | W05 | 0.882 | 0.582 | 1.464 | 0.869 | 0.9394 | 1.628 | 83.06 |
| 0.60 | U005 | 0.749 | 0.733 | 1.482 | 0.737 | 0.9394 | 1.556 | 65.34 |
| 0.65 | U | 0.355 | 0.463 | 0.818 | 0.334 | 0.9394 | 12.807 | 209.06 |
| 0.65 | F | 0.410 | 0.413 | 0.823 | 0.389 | 0.9394 | 14.868 | 229.70 |
| 0.65 | H | 0.406 | 0.429 | 0.835 | 0.381 | 0.9394 | 15.758 | 233.76 |
| 0.65 | W10 | 0.809 | 0.589 | 1.398 | 0.792 | 0.9394 | 2.253 | 117.08 |
| 0.65 | W075 | 0.835 | 0.585 | 1.420 | 0.820 | 0.9394 | 2.018 | 107.42 |
| 0.65 | W05 | 0.866 | 0.581 | 1.446 | 0.851 | 0.9394 | 1.709 | 89.42 |
| 0.65 | U005 | 0.731 | 0.730 | 1.461 | 0.718 | 0.9394 | 1.620 | 70.44 |
| 0.70 | U | 0.327 | 0.390 | 0.717 | 0.310 | 0.9394 | 12.302 | 220.18 |
| 0.70 | F | 0.326 | 0.320 | 0.645 | 0.313 | 0.9394 | 13.678 | 224.86 |
| 0.70 | H | 0.344 | 0.327 | 0.671 | 0.321 | 0.9394 | 12.845 | 228.26 |
| 0.70 | W10 | 0.779 | 0.569 | 1.348 | 0.761 | 0.9394 | 2.357 | 122.72 |
| 0.70 | W075 | 0.804 | 0.568 | 1.371 | 0.788 | 0.9394 | 2.060 | 110.04 |
| 0.70 | W05 | 0.845 | 0.578 | 1.422 | 0.828 | 0.9394 | 1.766 | 96.48 |
| 0.70 | U005 | 0.712 | 0.721 | 1.433 | 0.700 | 0.9394 | 1.687 | 74.60 |

Modes: U ungated (empathy allocation, drive A = 0.02 weighted by the
world's local disorder, w = 1.0); F phase-locked broadcast (blind
allocation, uniform drive A = 0.02 toward the source's live phase
theta_j, w = 1.0); H hybrid (uniform base A = 0.02, cascade boosts
weighted by the target site's live disorder, linear shape, mean
targeted multiplier 1.5 by construction, w = 1.0); W10 / W075 / W05
the same hybrid with the world's own dynamics slowed by
world_step w = 0.10 / 0.075 / 0.05 (intrinsic drift ×w, drive at
full per-tick strength, noise sigma_w * sqrt(w * DT)); U005 the
ungated arm with w = 0.05 (control: does slowing help the ungated
arm too at the extension depth?). L = source–world phase lock, mean
cos(theta_j − phi_j) over the measure window. D_src is 0.9394 in
every cell: no arm touches the source.

## Claims

- **X1 — PASS.** Best-w hybrid (W05) minus ungated on P at sigma_w
  0.50: 0.910 − 0.584 = +0.326 unrounded (+0.326090, bar >= +0.05).
  Per-seed W05 − U on P at 0.50: +0.297, +0.424, +0.373, +0.373,
  +0.385, +0.175, +0.268, +0.313, +0.255, +0.399 — 10/10 positive.
  Per-seed W05 P at 0.50: 0.931, 0.919, 0.889, 0.924, 0.885, 0.900,
  0.885, 0.921, 0.919, 0.924 (10/10 >= 0.60, against H 7/10 and
  ungated 5/10) — the tightest spread in the arc (0.885–0.931,
  against W10's 0.847–0.906). Seed 42, the lowest-D* seed (0.899),
  is at 0.889 under W05, against 0.516 ungated and 0.858 under
  W10: the slowest world lifts the weakest seed the most, again.
  See Reading.
- **X2 — PASS.** Best-w hybrid (W05) minus ungated on P+W at
  sigma_w 0.50: 1.494 − 1.345 = +0.149 unrounded (+0.148510, bar
  >= +0.03). The sum fix holds — and grows: the best-w sum gap
  over ungated per sigma_w is −0.039 at 0.20, +0.055 at 0.40,
  +0.095 at 0.45, +0.149 at 0.50, +0.228 at 0.55, +0.469 at 0.60,
  +0.629 at 0.65, +0.706 at 0.70. The only negative cell is at
  0.20, where W05's W loss (−0.260) outweighs its P gain
  (+0.220). See Reading.
- **X3 — FAIL.** Best-w hybrid (W05) P+W at sigma_w 0.50 minus
  frozen W10's 1.483555596549319: 1.494 − 1.484 = +0.010 unrounded
  (+0.010384, bar >= +0.03). The extension beats the boundary
  pick by only a third of the bar. The sum curve at 0.50 across
  w is 1.349 (H, w = 1.0), 1.377 (W75, frozen), 1.407 (SLOW,
  frozen), 1.434 (W35, frozen), 1.455 (SLOWER, frozen), 1.477
  (W15, frozen), 1.484 (W10), 1.488 (W075), 1.494 (W05): the
  steps are +0.028, +0.030, +0.027, +0.020, +0.023, +0.006,
  +0.004, +0.006 — the last two extension steps buy +0.004 and
  +0.006, so the extension as a whole buys +0.010, and the +0.03
  bar over W10 sits two more halvings away at this rate. See
  Reading.
- **X4 — PASS.** Best-w hybrid (W05) P at sigma_w 0.50: 0.910
  (bar >= 0.65, margin +0.260). W05's P is above the 0.65 band at
  every grid point (0.960, 0.932, 0.921, 0.910, 0.897, 0.882,
  0.866, 0.845) — including 0.845 at the hottest grid point,
  still above 0.60 there.
- **X5 — PASS.** Cliff (P crosses 0.60 downward, interpolated):
  ungated 0.478 (bracket 0.45–0.50), W05 0.700 (edge — see
  below). Difference W05 − U = 0.700 − 0.478 = +0.222 unrounded
  (+0.221880, bar >= +0.05). The W05 cliff value is the GRID EDGE
  under the frozen edge rule: W05's P never crosses 0.60 within
  the grid (0.845 at 0.70, still above 0.60), so the rule returns
  grid[-1] = 0.70 — conservative, the true cliff is at or beyond
  0.70 and the grid would need to extend to find it. All four
  slowed arms sit at the edge: W10, W075, W05 and U005 all
  0.700. The cliffs move right monotonically with slowing for
  the w = 1.0 arms (H 0.550, F 0.549) and then pin at the edge
  for every slowed arm — the cliff has stopped discriminating
  between slowed arms, and only the P at 0.70 does (W05 0.845,
  W075 0.804, W10 0.779, U005 0.712).
- **X6 — FAIL, by 0.0004.** The sum step W05 − W10 at sigma_w
  0.50 is +0.010384 (bar <= +0.01). The step did NOT halve again
  as the prereg expected: the steps across the boundary are
  +0.006 (W15 → W10, frozen), +0.004 (W10 → W075), +0.006
  (W075 → W05) — the last step is LARGER than the one before
  it. The prereg's expectation was that the step size keeps
  halving, w = 0.05 buys ~+0.003 and the asymptote is ~1.487;
  measured W05 is 1.493939, ABOVE the expected asymptote, so
  that expectation was wrong in both halves: the step did not
  halve, and the asymptote is not 1.487. The bar is not moved:
  +0.010384 > +0.01, so the curve is still rising by the frozen
  rule, however slowly. See Reading.

## Reading: the step did not halve, the asymptote is not where the prereg put it, and the ungated arm at w = 0.05 beats the best hybrid on the sum (X1–X6)

**The flattening stopped flattening (X3, X6).** At 0.50 the sum
steps across w are +0.028, +0.030, +0.027, +0.020, +0.023,
+0.006, +0.004, +0.006. The v0.13.0 reading said the last step
(+0.006) showed the curve "flattening hard" and the prereg
extrapolated halving steps to an asymptote near 1.487. The
extension breaks that extrapolation twice over: W10 → W075
buys +0.004, then W075 → W05 buys +0.006 — the step goes back
UP. The two-step total W10 → W05 is +0.010, and the P steps
tell the same story (+0.014 then +0.016) while the W cost per
step stays steady (−0.009 then −0.010): the flattening was a
P flattening that has itself flattened, and the increments are
now ~0.005 with no clean halving pattern left. X6 fails by
0.0004 — a hair — but a hair is a fail when the bar is frozen,
and the honest reading is not "almost asymptoted" but "the
steps are now at the level where the curve's own structure
dominates any halving pattern": at +0.004 to +0.006 per halving,
two more halvings buy ~+0.010 more sum, still short of X3's
+0.03 bar. The extension was cheap and it settled the question
the prereg asked — the sum does not turn by w = 0.05, and it
does not asymptote cleanly either. It creeps.

**The optimum is heat-dependent, and at low heat slowing now
hurts both arms (diagnostic).** Best hybrid w by sum: W10 at
0.20 (1.578) and 0.40 (1.520, beating W05 by +0.001 — a flat
top across 0.05–0.10 there), W05 from 0.45 up (1.507, 1.494,
1.479, 1.464, 1.446, 1.422). At 0.20 the sum ranking inverts
completely: U 1.601, W10 1.578, U005 1.572, W075 1.569, W05
1.562. Slowing hurts the sum at 0.20 for BOTH arms, the
hybrid more than the ungated: W05 − U on P+W is −0.039 there,
its only negative cell, because the W loss (−0.260) outweighs
the P gain (+0.220), and U005 − U is −0.030 for the same
reason (P +0.078, W −0.108). At 0.40 and above the P gain
dominates and the smallest w wins by growing margins (+0.055
at 0.40, +0.149 at 0.50, +0.706 at 0.70). The honest summary
is still a curve: w* ≈ 1.0 at 0.20, ≈ 0.10 at 0.40, ≤ 0.05 at
0.45 and above — and the curve's low-heat end now says the
w lever itself turns off below σ_w ≈ 0.40.

**Slowing is a world lever, and at w = 0.05 the ungated arm
beats the best hybrid on the sum at every grid point
(diagnostic, and the finding that matters most).** The U005
control deepens the v0.13.0 decomposition: at 0.50, slowing
the ungated arm alone buys +0.171 of sum (U005 1.517 vs U
1.345; P +0.197, W −0.025), against the hybrid's +0.149 over
the same baseline — the ungated arm alone now beats the best
hybrid outright, and it does so at EVERY sigma_w: U005 − W05
on P+W is +0.010 at 0.20, +0.021 at 0.40, +0.023 at 0.45,
+0.023 at 0.50, +0.021 at 0.55, +0.017 at 0.60, +0.015 at
0.65, +0.010 at 0.70. At matched w = 0.05 the hybrid's sum
edge over ungated is −0.023 (P +0.129, W −0.152; per-seed
dP +0.073 to +0.203, 10/10 positive, and per-seed dW −0.114
to −0.203, 10/10 negative) — worse than −0.009 at w = 0.5
and −0.006 at w = 0.25. The hybrid's allocation advantage,
which was +0.004 on the sum at w = 1.0, is now negative and
GROWING as w falls: the slower the world, the more the hybrid
wins P and the more it loses W, and the W loss wins by a
widening margin. The sum win of W05 over U (+0.149)
decomposes as +0.171 from slowing the world alone (U005 − U)
and −0.023 from the hybrid at the slower w (W05 − U005).
At 0.70 the decomposition is starker: slowing the ungated
arm alone buys +0.716 of sum (U005 1.433 vs U 0.717) — more
than any hybrid arm's total gain over ungated at any grid
point — while the hybrid at matched w loses the sum by
−0.010. The w lever belongs to the world: a slow world
follows ANY drive better, including the empathy drive the
hybrid was built to beat, and at w = 0.05 the empathy drive
follows better than the hybrid does. Any future lever that
claims to improve the projection must now be tested at
matched w, not only at w = 1.0 — otherwise it may be
measuring the world's speed, not its own effect.

**The lock still carries the gain, and it is the largest in
the arc (diagnostic).** The lock gap at 0.50 rises
monotonically as w falls: H +0.066, W10 +0.306, W075 +0.321,
W05 +0.339 — the largest lock gap in the arc — and per grid
point the W05 lock gap peaks at 0.70 (+0.518). The per-seed
lock-gain / P-gain correlation at 0.50 stays 0.91–0.93 for H,
W10, W075 and W05 (10/10 dL and 10/10 dP positive for every
arm). The lock is the mechanism, and it engages more fully
the slower the world gets. Note the split the U005 control
adds: U005's lock gap at 0.50 is +0.213 (L 0.772 vs U 0.559),
well below W05's +0.339, yet U005 beats W05 on the sum —
because the lock buys P, and P is only half the sum. The
hybrid's extra lock (+0.126 over U005) buys +0.129 of P and
costs −0.152 of W. The lock is the P mechanism; the W bill
is where the hybrid loses, and at w = 0.05 the bill is bigger
than the purchase.

**The cascades are nearly gone at w = 0.05 (diagnostic).**
W05's chain mean at 0.50 is 1.500 (H 14.199, W10 1.868) and
its rate is 70.14 (H 236.76) — fewer eurekae than the ungated
arm at w = 1.0 (203.22), and fewer than U005 (55.86 is lower
still, but W05's chains are the shortest of any hybrid arm).
The chains shorten monotonically with slowing at every
sigma_w (W05: 1.464 at 0.20 rising only to 1.766 at 0.70,
against H's 6.165 to 12.845), and the rate falls monotonically
too (W05: 21.70 at 0.20 to 96.48 at 0.70, against H's 149.16
to 228.26). The world sits close to psi and stays above
threshold instead of crossing it, so it fires fewer eurekae
and builds shorter chains while scoring a higher P. The
cascades are not the mechanism at any w; the lock is. This
matters for the combination: the H3 cubic shape tunes the
cascade boosts, and at w = 0.05 there is almost nothing left
to tune — the boosts fire rarely and the chains are ~1.5
long. The shape's +0.021 sum gain at w = 1.0 was bought on
chains of mean length 14.2; at w = 0.05 the same shape has
chains of 1.5 to work with.

**The normalization check passes (diagnostic).** The mean
targeted multiplier is exactly 1.500000 for H, W10, W075 and
W05 at 0.50, and the realized q ranges are H [0.000, 11.866],
W10 [0.000, 8.891], W075 [0.000, 10.050], W05 [0.000, 8.916].
The world sits closer to psi when slowed, so its disorder
shape is flatter and the boost weights have less to
redistribute — consistent with the redistribution story. Gate
16 proves the code path is H with only the world step
changed. The failures of X3 and X6 are in the sweep's reach,
not in the implementation.

## Decision rule: X3 fails AND X6 fails — extend to w = 0.025 BEFORE combining

X3 failed (+0.010 < +0.03) and X6 failed (+0.010384 > +0.01),
so the prereg's decision rule fires its third branch: the
curve is still rising, and the next step is **w = 0.025
BEFORE combining** — the combination (tuned w + H3 cubic
boosts at the tuned w) is NOT the next version. The next
candidate, named here and NOT built here: **EXTEND w TO 0.025
— hybrid W025 plus an ungated-at-w = 0.025 control U0025, on
the same grid and seeds — to find whether the sum turns or
asymptotes at the next halving.** Two caveats the U005
control adds to that extension: first, at matched w the
hybrid's sum edge over ungated is now −0.023 and widening,
so the extension should be judged on the hybrid-vs-ungated
gap at matched w = 0.025 as much as on the hybrid's own sum;
second, the combination's expected sum gain over the tuned-w
hybrid alone is now small and possibly ~0 — the shape bought
+0.021 at w = 1.0 on chains of mean length 14.2, and at
w = 0.05 the chains are 1.5 long, so there is almost nothing
left for the shape to reshape. When the combination is
eventually built, its bar should be judged against the
tuned-w hybrid at the same w, not against ungated — and the
honest prior is that it buys little on the sum, though it may
still buy P.

## What it means for the arc

- Projection works (v0.1.0), love works (C6), spooky extends the band
  relatively (H1), chains peak at intermediate heat (H6) — and now
  the feed-forward works on P (Q1), breaks the band (Q3) and moves
  the cliff right (Q4), the hybrid keeps the P win (S1), holds the
  band (S4) and the cliff (S5), while recovering 53% of the W bill
  (S3), the steeper shape keeps the P win (U1), moves the cliff
  (U5) and holds P within 0.008 of the linear hybrid (U6), while
  buying half the W the bar asked (U3) and lifting the joint order
  to the arc's best at the main condition — and now the slower world
  keeps the P win and more than doubles it (V1, +0.146), fixes the
  sum (V2, +0.062), holds the band with margin to spare (V4, 0.809)
  and moves the cliff further than any arm before it (V5, +0.222,
  edge), while firing fewer eurekae (V6) — and the tuned world
  pushes all of it further (W1 +0.296, W2 +0.138, W4 0.880, W5
  +0.222 edge), with the tightest per-seed P spread in the arc
  (0.847–0.906 at 0.50) — and the extended world pushes it further
  still (X1 +0.326, X2 +0.149, X4 0.910, X5 +0.222 edge), with
  the tightest per-seed P spread in the arc (0.885–0.931 at
  0.50) — while missing the extension bar by 0.020 (X3, +0.010)
  and the asymptote bar by 0.0004 (X6, +0.010384).
- The arc's levers now have a clear ranking by what they do to the
  sum at the main condition: the extended world +0.149 (W05) and
  +0.142 (W075), the tuned world +0.138 (W10) and +0.132 (W15),
  the slower world +0.062 (SLOW) and +0.109 (SLOWER), the steeper
  shape +0.022 (H2) and +0.025 (H3), the hybrid +0.004, the
  uniform drive −0.064, the smaller drive −0.039 (H15), the gates
  negative throughout, the weights zero. Only slowing the world
  clears the +0.03 bar — and the extension clears it five times
  over at w = 0.05. But the ranking has a shadow: slowing the
  UNGATED arm alone buys +0.171 at w = 0.05, more than any
  hybrid arm's total gain, so the lever ranking is a world
  ranking, not a drive ranking.
- The lock L is a real mechanism, not a label: per-seed ΔL and ΔP
  correlate at r = 0.91–0.95 for H, H2, H3, SLOW, W35, SLOWER,
  W15, W10, W075 and W05 alike. When a lever shades the lock, P
  follows, seed by seed; when it strengthens the lock, P follows
  upward. The lock gap at 0.50 is now +0.339 (W05), the largest
  in the arc, peaking at +0.518 at 0.70.
- The cliff is no longer where levers die: the shape helped most
  where hottest, and slowing the world helps most where hottest by
  a far larger margin — W05's sum advantage over ungated is
  +0.149 at 0.50 and +0.706 at 0.70, and U005's is +0.171 and
  +0.716. Any future mechanism that assumes the cliff is where
  levers die must reckon with two levers that live there, and the
  second one lives there hardest.
- The deepest reframing in this version is not about w: it is
  about what w acts on, again. The U005 control shows that
  slowing the world alone — with the empathy drive the hybrid
  was built to beat — buys +0.171 of sum at 0.50 and +0.716 at
  0.70, beats the best hybrid on the sum at every grid point,
  and that at matched w = 0.05 the hybrid's sum edge over
  ungated is −0.023 and widening as w falls. The arc's biggest
  lever is a property of the world, not of the drive. The
  hybrid's allocation advantage was a w = 1.0 effect, and it is
  now a w = 1.0 effect that reverses. Any future lever that
  claims to improve the projection must now be tested at matched
  w, not only at w = 1.0 — otherwise it may be measuring the
  world's speed, not its own effect.

## Limits (restated)

Classical toy only. D, P, W are geometric overlaps, not consciousness or
experience. "Quantum projection" is a metaphor for a classical drive from
one ring to another. "Intention", "empathy", "love" are named toy
parameters (a target pattern, a state-dependent coupling, a blending
rule), not measured human qualities. "Gravity" is a coupling term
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
a sound level. "The boost-weight exponent" is a drive-allocation
shape — how the cascade boost budget is distributed across boosted
sites — not attention or awareness. "The world-step factor" is a toy
time-scale — how fast the world's own dynamics run relative to the
drive and to the source — not a physical time dilation, not a claim
about real time, and not a claim that any real world can be slowed.
The lock L is mean cos(theta_j − phi_j) over the measure window — a
geometric phase relation between two rings, not a measurement of any
mind following anything. A eureka is a threshold crossing (local
cos >= 0.9), not a discovery; a chain is threshold crossings linked
within 20 ticks through ring neighbours, not a chain of insights.
"World" is a second ring of oscillators, not a place. No claim about
real minds, brains, or living organisms. A FAIL is a result about the
toy.
