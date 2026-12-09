# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Results — Extend w to 0.0125: projection-holographic-world, v0.16.0

Measured 2026-12-09 (~04:25 EST). Run time ~4m52 s, exit 0. Tests 106/106
pass on Python 3.11 (pytest). All eighteen regression gates passed first
time: the source BOTH mean var ratio reproduces the frozen v0.2.0 value
0.9158506620072608, gamma 0 cascade off reproduces the frozen v0.1.0
empathy P/W for seed 7 (P = 0.730825, W = 0.841957), gamma 0 cascade ON
spooky OFF reproduces the frozen v0.2.0 empathy P/W for seed 7
(P = 0.742710, W = 0.828242), gate forced ON reproduces the frozen v0.3.0
spooky empathy P/W for seed 7 (P = 0.753815, W = 0.820593), each gated
arm forced ON with scale 1.0 (A, B, C, P, Q) reproduces the same frozen
v0.3.0 values, each modulation variant with its weight frozen to a
constant 1.0 reproduces the same frozen v0.3.0 values (gate 9), the
feed-forward arm F (blind) with cascade/spooky OFF reproduces the frozen
v0.1.0 blind values (gate 10, seed 7 P = 0.827434 / W = 0.820491 and the
10-seed mean P = 0.779558 / W = 0.882587), the hybrid arm H with its
boost weights frozen uniform (override 1.0) reproduces the frozen
v0.8.0 Arm F values (gate 11, 10-seed mean P = 0.658876 /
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
hybrid values (gate 16, both W075 and W05 code paths, 10-seed
mean and seed-7 at 0.50), the deeper arm with its world step
restored to 1.0 reproduces the frozen v0.9.0 hybrid values
(gate 17, W025 code path, 10-seed mean P = 0.652361 /
W = 0.696979 and seed-7 P = 0.688796 / W = 0.564628 at 0.50),
the finer arm with its world step restored to 1.0 reproduces
the frozen v0.9.0 hybrid values (gate 18, NEW: W0125 code path,
10-seed mean P = 0.652361 / W = 0.696979 and seed-7
P = 0.688796 / W = 0.564628 at 0.50) and the ungated-at-w control
with its world step restored to 1.0 reproduces the frozen v0.4.0
ungated values (gate 18, NEW: U00125 code path, seed 7 at 0.20
P = 0.753815 / W = 0.820593 and 10-seed mean at 0.50
P = 0.583621 / W = 0.761808), arm V reproduces the frozen v0.4.0
gated seed-7 P/W at 0.50 (P = 0.563402, W = 0.614590), the
pooled-threshold run reproduces the frozen v0.5.0 Arm B values
(10-seed mean P = 0.522016 / W = 0.717419 and seed-7 P = 0.605443 /
W = 0.650172 at 0.50), and the ungated arm reproduces the frozen
v0.4.0 ungated values (seed 7 at 0.20; 10-seed mean P 0.583621 /
W 0.761808 at 0.50) while the re-measured F arm reproduces the
frozen v0.8.0 Arm F 10-seed mean at 0.50 (gate 6c). The
re-measured W025 arm reproduces the frozen v0.15.0 W025 values
(not a numbered gate: 10-seed mean P = 0.930964 / W = 0.574141
and seed-7 P = 0.947476 / W = 0.538711 at 0.50). 712 runs.
Targets D* from the frozen v0.1.0 Phase 1 reference (never
re-measured).

**Score: 4/7 claims PASS. The finer step buys the largest sum
step since the boundary (+0.013 over W025) — and still misses
both bars it was judged against: the extension bar by 0.017 and
the asymptote bar by 0.003. The curve is still rising, and the
step grew again. The hybrid still loses the sum at matched w,
by exactly the same margin as at w = 0.025.**

Note on the run: the first execution completed all eighteen gates,
wrote the data file, and then failed in the table-print phase with
a TypeError — W0125 seed 3 at sigma_w 0.20 fired zero eurekae in
the measure window, so its chain_mean is None, and the print loop
averaged it with the other seeds. The measurement code was
untouched; only the reporting was fixed (chain means are now
averaged over the seeds that have chains, with the count shown),
and a test was added freezing the zero-eureka behaviour
(test_finer_w_can_sit_above_threshold). The run was then
re-executed cleanly, exit 0, and all values below are from the
clean re-run, which is deterministic.

## Main condition (source sigma 0.20, spooky+blend, cascades ON, drive A = 0.02, gamma 0, 10-seed means)

| sigma_w | mode | P | W | P+W | L | D_src | chain mean | rate/100t |
|---|---|---|---|---|---|---|---|---|
| 0.20 | U | 0.740 | 0.862 | 1.601 | 0.722 | 0.9394 | 4.466 | 98.12 |
| 0.20 | F | 0.835 | 0.839 | 1.674 | 0.803 | 0.9394 | 6.304 | 158.66 |
| 0.20 | H | 0.821 | 0.844 | 1.666 | 0.792 | 0.9394 | 6.165 | 149.16 |
| 0.20 | W025 | 0.964 | 0.593 | 1.557 | 0.954 | 0.9394 | 1.337 | 14.36 |
| 0.20 | W0125 | 0.967 | 0.589 | 1.556 | 0.957 | 0.9394 | 1.324 (9/10 seeds) | 11.04 |
| 0.20 | U00125 | 0.783 | 0.790 | 1.573 | 0.773 | 0.9394 | 1.074 | 8.06 |
| 0.40 | U | 0.652 | 0.812 | 1.464 | 0.628 | 0.9394 | 7.344 | 175.96 |
| 0.40 | F | 0.756 | 0.742 | 1.498 | 0.725 | 0.9394 | 9.577 | 224.32 |
| 0.40 | H | 0.727 | 0.770 | 1.497 | 0.698 | 0.9394 | 9.056 | 211.70 |
| 0.40 | W025 | 0.945 | 0.578 | 1.523 | 0.936 | 0.9394 | 1.338 | 36.46 |
| 0.40 | W0125 | 0.955 | 0.577 | 1.532 | 0.946 | 0.9394 | 1.374 | 22.46 |
| 0.40 | U00125 | 0.798 | 0.754 | 1.552 | 0.791 | 0.9394 | 1.117 | 19.18 |
| 0.45 | U | 0.621 | 0.791 | 1.412 | 0.596 | 0.9394 | 9.943 | 191.44 |
| 0.45 | F | 0.705 | 0.683 | 1.388 | 0.671 | 0.9394 | 11.713 | 230.34 |
| 0.45 | H | 0.695 | 0.741 | 1.435 | 0.665 | 0.9394 | 11.601 | 225.86 |
| 0.45 | W025 | 0.939 | 0.576 | 1.514 | 0.929 | 0.9394 | 1.324 | 43.00 |
| 0.45 | W0125 | 0.951 | 0.574 | 1.525 | 0.941 | 0.9394 | 1.333 | 28.02 |
| 0.45 | U00125 | 0.796 | 0.750 | 1.546 | 0.789 | 0.9394 | 1.223 | 24.28 |
| 0.50 | U | 0.584 | 0.762 | 1.345 | 0.559 | 0.9394 | 10.952 | 203.22 |
| 0.50 | F | 0.659 | 0.623 | 1.282 | 0.636 | 0.9394 | 13.367 | 239.26 |
| 0.50 | H | 0.652 | 0.697 | 1.349 | 0.625 | 0.9394 | 14.199 | 236.76 |
| 0.50 | W025 | 0.931 | 0.574 | 1.505 | 0.921 | 0.9394 | 1.344 | 47.72 |
| 0.50 | W0125 | 0.946 | 0.572 | 1.518 | 0.937 | 0.9394 | 1.323 | 32.20 |
| 0.50 | U00125 | 0.792 | 0.747 | 1.538 | 0.785 | 0.9394 | 1.252 | 28.10 |
| 0.55 | U | 0.530 | 0.721 | 1.251 | 0.506 | 0.9394 | 12.033 | 208.74 |
| 0.55 | F | 0.599 | 0.571 | 1.169 | 0.578 | 0.9394 | 15.310 | 245.74 |
| 0.55 | H | 0.600 | 0.642 | 1.242 | 0.579 | 0.9394 | 14.353 | 242.86 |
| 0.55 | W025 | 0.923 | 0.573 | 1.496 | 0.912 | 0.9394 | 1.374 | 51.90 |
| 0.55 | W0125 | 0.941 | 0.571 | 1.512 | 0.932 | 0.9394 | 1.291 | 37.20 |
| 0.55 | U00125 | 0.787 | 0.743 | 1.530 | 0.779 | 0.9394 | 1.268 | 29.20 |
| 0.60 | U | 0.403 | 0.593 | 0.995 | 0.381 | 0.9394 | 11.682 | 197.82 |
| 0.60 | F | 0.508 | 0.512 | 1.020 | 0.481 | 0.9394 | 15.708 | 240.86 |
| 0.60 | H | 0.497 | 0.525 | 1.023 | 0.470 | 0.9394 | 15.294 | 238.08 |
| 0.60 | W025 | 0.913 | 0.572 | 1.485 | 0.902 | 0.9394 | 1.371 | 57.02 |
| 0.60 | W0125 | 0.935 | 0.569 | 1.505 | 0.926 | 0.9394 | 1.304 | 41.06 |
| 0.60 | U00125 | 0.781 | 0.740 | 1.521 | 0.774 | 0.9394 | 1.262 | 32.36 |
| 0.65 | U | 0.355 | 0.463 | 0.818 | 0.334 | 0.9394 | 12.807 | 209.06 |
| 0.65 | F | 0.410 | 0.413 | 0.823 | 0.389 | 0.9394 | 14.868 | 229.70 |
| 0.65 | H | 0.406 | 0.429 | 0.835 | 0.381 | 0.9394 | 15.758 | 233.76 |
| 0.65 | W025 | 0.903 | 0.571 | 1.474 | 0.891 | 0.9394 | 1.420 | 62.96 |
| 0.65 | W0125 | 0.929 | 0.568 | 1.497 | 0.919 | 0.9394 | 1.317 | 44.82 |
| 0.65 | U00125 | 0.775 | 0.737 | 1.512 | 0.767 | 0.9394 | 1.261 | 36.80 |
| 0.70 | U | 0.327 | 0.390 | 0.717 | 0.310 | 0.9394 | 12.302 | 220.18 |
| 0.70 | F | 0.326 | 0.320 | 0.645 | 0.313 | 0.9394 | 13.678 | 224.86 |
| 0.70 | H | 0.344 | 0.327 | 0.671 | 0.321 | 0.9394 | 12.845 | 228.26 |
| 0.70 | W025 | 0.892 | 0.571 | 1.463 | 0.879 | 0.9394 | 1.510 | 69.44 |
| 0.70 | W0125 | 0.922 | 0.567 | 1.489 | 0.912 | 0.9394 | 1.315 | 48.06 |
| 0.70 | U00125 | 0.768 | 0.735 | 1.503 | 0.759 | 0.9394 | 1.306 | 35.68 |

Modes: U ungated (empathy allocation, drive A = 0.02 weighted by the
world's local disorder, w = 1.0); F phase-locked broadcast (blind
allocation, uniform drive A = 0.02 toward the source's live phase
theta_j, w = 1.0); H hybrid (uniform base A = 0.02, cascade boosts
weighted by the target site's live disorder, linear shape, mean
targeted multiplier 1.5 by construction, w = 1.0); W025 / W0125
the same hybrid with the world's own dynamics slowed by
world_step w = 0.025 / 0.0125 (intrinsic drift ×w, drive at full
per-tick strength, noise sigma_w * sqrt(w * DT)); U00125 the
ungated arm with w = 0.0125 (control: does slowing help the ungated
arm too at the finer extension?). L = source–world phase lock, mean
cos(theta_j − phi_j) over the measure window. D_src is 0.9394 in
every cell: no arm touches the source. Chain mean at 0.20 for W0125
is averaged over the 9 seeds that fired eurekae; seed 3 fired none
(see Reading).

## Claims

- **Z1 — PASS.** W0125 minus ungated on P at sigma_w 0.50:
  0.946 − 0.584 = +0.362 unrounded (+0.362411, bar >= +0.05).
  Per-seed W0125 − U on P at 0.50: +0.323, +0.464, +0.403, +0.414,
  +0.430, +0.203, +0.312, +0.346, +0.292, +0.438 — 10/10 positive.
  Per-seed W0125 P at 0.50: 0.958, 0.959, 0.919, 0.964, 0.930, 0.928,
  0.929, 0.954, 0.956, 0.963 (10/10 >= 0.60, against H 7/10 and
  ungated 5/10) — the tightest spread in the arc (0.919–0.964,
  against W025's 0.908–0.948). Seed 42, the lowest-D* seed (0.899),
  is at 0.919 under W0125, against 0.908 under W025 and 0.516
  ungated: the slowest world lifts the weakest seed the most,
  again. See Reading.
- **Z2 — PASS.** W0125 minus ungated on P+W at sigma_w 0.50:
  1.518 − 1.345 = +0.173 unrounded (+0.172776, bar >= +0.03). The
  sum fix holds — and grows: the W0125 sum gap over ungated per
  sigma_w is −0.045 at 0.20, +0.067 at 0.40, +0.113 at 0.45,
  +0.173 at 0.50, +0.261 at 0.55, +0.509 at 0.60, +0.679 at 0.65,
  +0.772 at 0.70. The only negative cell is at 0.20, where
  W0125's W loss (−0.273) outweighs its P gain (+0.228). See
  Reading.
- **Z3 — FAIL.** W0125 P+W at sigma_w 0.50 minus frozen W025's
  1.505105651470731: 1.518 − 1.505 = +0.013 unrounded
  (+0.013099, bar >= +0.03). The finer arm beats the boundary
  pick by less than half of the bar. The sum curve at 0.50 across
  w is 1.349 (H, w = 1.0), 1.377 (W75, frozen), 1.407 (SLOW,
  frozen), 1.434 (W35, frozen), 1.455 (SLOWER, frozen), 1.477
  (W15, frozen), 1.484 (W10), 1.488 (W075), 1.494 (W05), 1.505
  (W025), 1.518 (W0125): the steps are +0.028, +0.030, +0.027,
  +0.020, +0.023, +0.006, +0.004, +0.006, +0.011, +0.013 — the
  last step is the LARGEST since the boundary, again. See Reading.
- **Z4 — PASS.** W0125 P at sigma_w 0.50: 0.946 (bar >= 0.65,
  margin +0.296). W0125's P is above the 0.65 band at every grid
  point (0.967, 0.955, 0.951, 0.946, 0.941, 0.935, 0.929, 0.922)
  — including 0.922 at the hottest grid point, still above 0.60
  there.
- **Z5 — PASS.** Cliff (P crosses 0.60 downward, interpolated):
  ungated 0.478 (bracket 0.45–0.50), W0125 0.700 (edge — see
  below). Difference W0125 − U = 0.700 − 0.478 = +0.222 unrounded
  (+0.221880, bar >= +0.05). The W0125 cliff value is the GRID EDGE
  under the frozen edge rule: W0125's P never crosses 0.60 within
  the grid (0.922 at 0.70, still above 0.60), so the rule returns
  grid[-1] = 0.70 — conservative, the true cliff is at or beyond
  0.70 and the grid would need to extend to find it. All three
  slowed arms sit at the edge: W025, W0125 and U00125 all 0.700.
  The cliffs move right monotonically with slowing for the
  w = 1.0 arms (H 0.550, F 0.549) and then pin at the edge for
  every slowed arm — the cliff has stopped discriminating
  between slowed arms, and only the P at 0.70 does (W0125 0.922,
  W025 0.892, U00125 0.768).
- **Z6 — FAIL, by 0.003.** The sum step W0125 − W025 at sigma_w
  0.50 is +0.013099 (bar <= +0.01). The step did NOT halve again
  as the prereg expected: the steps across the boundary are
  +0.006 (W15 → W10, frozen), +0.004 (W10 → W075), +0.006
  (W075 → W05), +0.011 (W05 → W025), +0.013 (W025 → W0125) —
  the step GREW again, to the largest since the boundary. The
  prereg's expectation was that the step size keeps halving,
  w = 0.0125 buys ~+0.003 and the curve has asymptoted at
  ~1.508; measured W0125 is 1.518205, ABOVE the expected
  asymptote, so that expectation was wrong in both halves again.
  The bar is not moved: +0.013099 > +0.01, so the curve is still
  rising by the frozen rule. But see the drift note in the
  Reading: the 0.003 margin is smaller than the drift scale of
  the window-averaged values, so Z6's FAIL is a fail by the
  frozen rule with a genuine ±few-thousandths uncertainty
  attached — Z3's 0.017 margin is not in doubt the same way.
- **Z7 — FAIL.** The matched-w sum edge W0125 − U00125 at
  sigma_w 0.50 is −0.020166 (bar >= 0). Per-seed dP +0.089 to
  +0.199 (10/10 positive) and per-seed dW −0.243 to −0.120
  (10/10 negative): the hybrid wins P on every seed and loses
  W on every seed, and the W loss wins by the same margin as at
  w = 0.025 (−0.019509 there). The hybrid's allocation advantage
  does not turn back at the finest w. See Reading.

## Reading: the step grew again, the world still moves, and the hybrid still loses at matched w (Z1–Z7)

**The flattening is dead — the step grew again (Z3, Z6).** At 0.50 the sum
steps across w are +0.028, +0.030, +0.027, +0.020, +0.023, +0.006,
+0.004, +0.006, +0.011, +0.013. The v0.15.0 reading said the steps were
"growing again"; v0.16.0 shows the growth continues past the next
halving: +0.011, then +0.013 — each step larger than the one before
it, for the third halving in a row. The prereg extrapolated halving
steps to an asymptote near 1.508; measured W0125 is 1.518205, above
it, and the last step is the largest since the boundary. But the
composition of the step changed: the P gain per halving is no longer
accelerating (+0.021 for W05 → W025, +0.015 for W025 → W0125),
while the W cost per step has nearly vanished (−0.010 for
W05 → W025, −0.002 for W025 → W0125) — the sum step now grows
because the W bill stops growing, not because P accelerates. Z6
fails by 0.003 — a hair — but a hair is a fail when the bar is
frozen, and the honest reading is not "almost asymptoted" but "the
curve is still rising, and its increments are growing again". At
+0.013 per halving and rising, the +0.03 bar over W025 sits about
two more halvings away — if the steps hold. The extension was cheap
and it settled the question the prereg asked — the sum does not turn
by w = 0.0125, and it does not asymptote either. It creeps, and the
creep is speeding up.

**The world is still moving inside the measure window — in all
arms (diagnostic, and the finding that qualifies Z6).** The prereg
chose to measure the drift explicitly rather than lengthen the run,
and the split is in the data: first half of the window
(ticks 1500–1749) vs second half (1750–1999) at 0.50. W0125 seed 7
P 0.9492 → 0.9670 (+0.018), W 0.5712 → 0.5136 (−0.058), sum
1.5204 → 1.4806 (−0.040); seed 42 P +0.019, W −0.017, sum +0.002;
seed 21 P +0.008, W −0.015, sum −0.006. U00125 seed 7 P +0.064,
W −0.042, sum +0.023; seed 42 P +0.028, W −0.007, sum +0.022;
seed 21 P −0.002, W −0.023, sum −0.025. W025 seed 7 P +0.026,
W −0.071, sum −0.046; seed 42 P +0.024, W −0.007, sum +0.017;
seed 21 P +0.005, W +0.011, sum +0.015. Three things follow.
First, the drift is NOT a w = 0.0125 settling failure: W025 (3.75
time constants) and U00125 drift by as much as W0125 does (1.875
time constants), in the same directions — the world keeps being
pulled toward psi and away from chi across the window in every
slowed arm, so the relaxation picture (a single time constant,
then steady state) is incomplete for the slow-world regime: the
drive keeps accumulating. Second, the measured P/W are window
averages over a still-moving world, not steady states — but the
STEP W0125 − W025 compares two arms drifting the same way, so the
step is more stable than either arm's absolute values. The drift
scale on the sum is a few hundredths per seed and seed-dependent
in sign (seed 7's sum falls, seeds 42 and 21's rise), so the
10-seed mean step carries a genuine ±few-thousandths uncertainty
from the drift: Z6's 0.003 margin is BELOW that scale — its FAIL
stands by the frozen rule, but a longer run could plausibly move
it either way — while Z3's 0.017 margin is above it and not in
doubt the same way. Third, the drift now dominates the verdict
margin itself: at w = 0.00625 the time constant is ~1600 ticks
against 1500 projection ticks — under ONE time constant before
the window opens — so the next version should consider
lengthening the run, not just measuring the drift again; the bars
stay frozen either way.

**A seed can sit above threshold for the whole window (new
finding, and the incident that stopped the first run).** W0125
seed 3 at sigma_w 0.20 fired ZERO eurekae in the measure window
(rate 0.0, chain_n 0): its P series runs 0.983–0.992, so the world
sits above the 0.9 eureka threshold on every tick and there is no
crossing to detect — hence chain_mean None, which crashed the
first run's table print after all gates had passed. The chain mean
at 0.20 is therefore averaged over the 9 seeds that fired (1.324),
and the behaviour is now frozen as a test
(test_finer_w_can_sit_above_threshold). It is the extreme form of
the v0.15.0 reading — "the world sits close to psi and stays above
threshold instead of crossing it" — taken to its limit: at the
finest w and the coolest grid point, a seed never comes down at
all. The eureka count is not a clock of the world; at slow w it
measures how often the world leaves psi, and a world that never
leaves scores nothing while scoring the highest P in the arc
(0.989). Any future use of the eureka rate as a health metric must
reckon with a zero that means "too locked", not "dead".

**The optimum is heat-dependent, and at low heat slowing now
hurts both arms (diagnostic).** Best hybrid w by sum: W025 at
0.20 (1.557, beating W0125 by +0.001) and W0125 from 0.40 up
(1.532, 1.525, 1.518, 1.512, 1.505, 1.497, 1.489). At 0.20 the
sum ranking inverts completely: U 1.601, U00125 1.573, W025 1.557,
W0125 1.556. Slowing hurts the sum at 0.20 for BOTH arms, the
hybrid more than the ungated: W0125 − U on P+W is −0.045 there,
its only negative cell, because the W loss (−0.273) outweighs
the P gain (+0.228), and U00125 − U is −0.028 for the same
reason (P +0.043, W −0.072). At 0.40 and above the P gain
dominates and the smallest w wins by growing margins (+0.067
at 0.40, +0.173 at 0.50, +0.772 at 0.70). The honest summary
is still a curve: w* ≈ 1.0 at 0.20, ≈ 0.05 at 0.40, ≤ 0.0125 at
0.45 and above — and the curve's low-heat end now says the
w lever itself turns off below σ_w ≈ 0.40.

**Slowing is a world lever, and at w = 0.0125 the ungated arm
beats the best hybrid on the sum at every grid point
(diagnostic, and the finding that matters most).** The U00125
control deepens the v0.13.0/v0.14.0/v0.15.0 decomposition: at
0.50, slowing the ungated arm alone buys +0.193 of sum (U00125
1.538 vs U 1.345; P +0.208, W −0.015), against the hybrid's
+0.173 over the same baseline — the ungated arm alone now beats
the best hybrid outright, and it does so at EVERY sigma_w:
U00125 − W0125 on P+W is +0.017 at 0.20, +0.021 at 0.40, +0.021
at 0.45, +0.020 at 0.50, +0.018 at 0.55, +0.017 at 0.60, +0.015
at 0.65, +0.014 at 0.70. At matched w = 0.0125 the hybrid's sum
edge over ungated is −0.020 (P +0.154, W −0.174; per-seed
dP +0.089 to +0.199, 10/10 positive, and per-seed dW −0.243
to −0.120, 10/10 negative) — the same margin as −0.020 at
w = 0.025, and worse than −0.009 at w = 0.5 and −0.006 at
w = 0.25. The hybrid's allocation advantage, which was +0.004
on the sum at w = 1.0, is negative at every slowed w and shows
no sign of turning back: the slower the world, the more the
hybrid wins P and the more it loses W, and the W loss wins by a
roughly constant margin. The sum win of W0125 over U (+0.173)
decomposes as +0.193 from slowing the world alone (U00125 − U)
and −0.020 from the hybrid at the slower w (W0125 − U00125).
At 0.70 the decomposition is starker: slowing the ungated arm
alone buys +0.786 of sum (U00125 1.503 vs U 0.717) — more than
any hybrid arm's total gain over ungated at any grid point —
while the hybrid at matched w loses the sum by −0.014. The w
lever belongs to the world: a slow world follows ANY drive
better, including the empathy drive the hybrid was built to
beat, and at w = 0.0125 the empathy drive follows better than
the hybrid does. Any future lever that claims to improve the
projection must now be tested at matched w, not only at w = 1.0
— otherwise it may be measuring the world's speed, not its own
effect. Z7 was the prereg's way of asking whether the finest
extension finally turns the matched-w edge: it does not. The
combination's sum case is therefore closed at this w — its
expected sum gain over the tuned-w hybrid alone is ~0, and any
combination built next must be judged on P, against the tuned-w
hybrid at the same w, not against ungated.

**The lock still carries the gain, and it is the largest in
the arc (diagnostic).** The lock gap at 0.50 rises
monotonically as w falls: H +0.066, W025 +0.362, W0125 +0.378 —
the largest lock gap in the arc — and per grid point the W0125
lock gap peaks at 0.70 (+0.602). The per-seed lock-gain /
P-gain correlation at 0.50 stays 0.89–0.92 for H, W025 and W0125
(10/10 dL and 10/10 dP positive for every arm). The lock is
the mechanism, and it engages more fully the slower the world
gets. Note the split the U00125 control adds: U00125's lock gap
at 0.50 is +0.226 (L 0.785 vs U 0.559), well below W0125's
+0.378, yet U00125 beats W0125 on the sum — because the lock
buys P, and P is only half the sum. The hybrid's extra lock
(+0.152 over U00125) buys +0.154 of P and costs −0.174 of W.
The lock is the P mechanism; the W bill is where the hybrid
loses, and at w = 0.0125 the bill is bigger than the purchase.

**The cascades are nearly gone at w = 0.0125 (diagnostic).**
W0125's chain mean at 0.50 is 1.323 (H 14.199, W025 1.344) and
its rate is 32.20 (H 236.76) — fewer eurekae than the ungated
arm at w = 1.0 (203.22), and fewer than U00125 (28.10 is lower
still, but W0125's chains are the shortest of any hybrid arm).
The chains shorten monotonically with slowing at every
sigma_w (W0125: 1.324 at 0.20 rising only to 1.315 at 0.70,
against H's 6.165 to 12.845), and the rate falls monotonically
too (W0125: 11.04 at 0.20 to 48.06 at 0.70, against H's 149.16
to 228.26). The world sits close to psi and stays above
threshold instead of crossing it, so it fires fewer eurekae
and builds shorter chains while scoring a higher P. The
cascades are not the mechanism at any w; the lock is. This
matters for the combination: the H3 cubic shape tunes the
cascade boosts, and at w = 0.0125 there is almost nothing left
to tune — the boosts fire rarely and the chains are ~1.3
long. The shape's +0.021 sum gain at w = 1.0 was bought on
chains of mean length 14.2; at w = 0.0125 the same shape has
chains of 1.3 to work with.

**The normalization check passes (diagnostic).** The mean
targeted multiplier is exactly 1.500000 for H, W025 and W0125
at 0.50, and the realized q ranges are H [0.000, 11.866],
W025 [0.000, 9.704], W0125 [0.000, 8.229]. The world sits
closer to psi when slowed, so its disorder shape is flatter
and the boost weights have less to redistribute — consistent
with the redistribution story. Gate 18 proves the code path
is H with only the world step changed. The failures of Z3, Z6
and Z7 are in the sweep's reach, not in the implementation.

## Decision rule: Z3 fails AND Z6 fails — extend to w = 0.00625 BEFORE combining

Z3 failed (+0.013 < +0.03) and Z6 failed (+0.013099 > +0.01),
so the prereg's decision rule fires its third branch: the
curve is still rising, and the next step is **w = 0.00625
BEFORE combining** — the combination (tuned w + H3 cubic
boosts at the tuned w) is NOT the next version. The next
candidate, named here and NOT built here: **EXTEND w TO 0.00625
— hybrid W00625 plus an ungated-at-w = 0.00625 control U000625,
on the same grid and seeds — to find whether the sum turns or
asymptotes at the next halving.** Three caveats the U00125
control and the drift check add to that extension: first, at
matched w the hybrid's sum edge over ungated is now −0.020 and
shows no sign of turning back, so the extension should be
judged on the hybrid-vs-ungated gap at matched w = 0.00625 as
much as on the hybrid's own sum; second, the combination's
expected sum gain over the tuned-w hybrid alone is now ~0 —
Z7 failed, the shape bought +0.021 at w = 1.0 on chains of mean
length 14.2, and at w = 0.0125 the chains are 1.3 long, so
there is almost nothing left for the shape to reshape — and
when the combination is eventually built, its bar should be
judged against the tuned-w hybrid at the same w, not against
ungated, and the honest prior is that it buys little on the
sum, though it may still buy P. A third caveat the drift check
adds: at w = 0.00625 the time constant is ~1600 ticks
against 1500 projection ticks — under ONE time constant
before the window opens — and the drift already dominates the
Z6 verdict margin at w = 0.0125, so the extension should
either lengthen the run or measure the drift explicitly, and
its prereg should say which, before measuring — with
lengthening now the serious candidate, since measuring the
drift again would only re-qualify a verdict the drift can
already move.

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
  and the asymptote bar by 0.0004 (X6, +0.010384) — and the
  deeper world pushes it further still (Y1 +0.347, Y2 +0.160,
  Y4 0.931, Y5 +0.222 edge), with the tightest per-seed P
  spread in the arc (0.908–0.948 at 0.50) — while missing the
  extension bar by 0.019 (Y3, +0.011) and the asymptote bar by
  0.001 (Y6, +0.011166) — and the finer world pushes it further
  still (Z1 +0.362, Z2 +0.173, Z4 0.946, Z5 +0.222 edge), with
  the tightest per-seed P spread in the arc (0.919–0.964 at
  0.50) — while missing the extension bar by 0.017 (Z3, +0.013)
  and the asymptote bar by 0.003 (Z6, +0.013099), and losing the
  matched-w sum by 0.020 (Z7, −0.020166).
- The arc's levers now have a clear ranking by what they do to the
  sum at the main condition: the finer world +0.173 (W0125) and
  the deeper world +0.160 (W025), the extended world +0.149 (W05),
  the extended world +0.142 (W075), the tuned world +0.138 (W10)
  and +0.132 (W15), the slower world +0.062 (SLOW) and +0.109
  (SLOWER), the steeper shape +0.022 (H2) and +0.025 (H3), the
  hybrid +0.004, the uniform drive −0.064, the smaller drive
  −0.039 (H15), the gates negative throughout, the weights zero.
  Only slowing the world clears the +0.03 bar — and the finer
  world clears it almost six times over at w = 0.0125. But the
  ranking has a shadow: slowing the UNGATED arm alone buys
  +0.193 at w = 0.0125, more than any hybrid arm's total gain,
  so the lever ranking is a world ranking, not a drive ranking.
- The lock L is a real mechanism, not a label: per-seed ΔL and ΔP
  correlate at r = 0.89–0.95 for H, H2, H3, SLOW, W35, SLOWER,
  W15, W10, W075, W05, W025 and W0125 alike. When a lever shades
  the lock, P follows, seed by seed; when it strengthens the lock,
  P follows upward. The lock gap at 0.50 is now +0.378 (W0125),
  the largest in the arc, peaking at +0.602 at 0.70.
- The cliff is no longer where levers die: the shape helped most
  where hottest, and slowing the world helps most where hottest by
  a far larger margin — W0125's sum advantage over ungated is
  +0.173 at 0.50 and +0.772 at 0.70, and U00125's is +0.193 and
  +0.786. Any future mechanism that assumes the cliff is where
  levers die must reckon with two levers that live there, and the
  second one lives there hardest.
- The deepest reframing in this version is not about w: it is
  about what w acts on, again — and about what the window
  measures. The U00125 control shows that slowing the world
  alone — with the empathy drive the hybrid was built to beat —
  buys +0.193 of sum at 0.50 and +0.786 at 0.70, beats the best
  hybrid on the sum at every grid point, and that at matched
  w = 0.0125 the hybrid's sum edge over ungated is −0.020 and
  shows no sign of turning back. The arc's biggest lever is a
  property of the world, not of the drive. The hybrid's
  allocation advantage was a w = 1.0 effect, and it is now a
  w = 1.0 effect that reverses. And the drift check shows the
  window-averaged values are averages over a still-moving world
  in the slow regime — the step is stable because both arms
  drift the same way, but any verdict with a margin below the
  drift scale (Z6's 0.003) carries that uncertainty with it.
  Any future lever that claims to improve the projection must
  now be tested at matched w, not only at w = 1.0 — otherwise
  it may be measuring the world's speed, not its own effect.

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
drive and to the source — not physical time dilation, not a claim
about real time, and not a claim that any real world can be slowed.
The lock L is mean cos(theta_j − phi_j) over the measure window — a
geometric phase relation between two rings, not a measurement of any
mind following anything. A eureka is a threshold crossing (local
cos >= 0.9), not a discovery; a chain is threshold crossings linked
within 20 ticks through ring neighbours, not a chain of insights.
"World" is a second ring of oscillators, not a place. No claim about
real minds, brains, or living organisms. A FAIL is a result about the
toy.
