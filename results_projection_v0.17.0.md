# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Results — Extend w to 0.00625: projection-holographic-world, v0.17.0

Measured 2026-12-09 (~05:19 EST). Run time ~4m39 s, exit 0. Tests 113/113
pass on Python 3.11 (pytest) and on Python 3.12 (the file's own
`__main__` runner — no pytest module on the system 3.12). All nineteen
regression gates passed first time: the source BOTH mean var ratio
reproduces the frozen v0.2.0 value 0.9158506620072608, gamma 0 cascade
off reproduces the frozen v0.1.0 empathy P/W for seed 7
(P = 0.730825, W = 0.841957), gamma 0 cascade ON spooky OFF reproduces
the frozen v0.2.0 empathy P/W for seed 7 (P = 0.742710, W = 0.828242),
gate forced ON reproduces the frozen v0.3.0 spooky empathy P/W for
seed 7 (P = 0.753815, W = 0.820593), each gated arm forced ON with
scale 1.0 (A, B, C, P, Q) reproduces the same frozen v0.3.0 values,
each modulation variant with its weight frozen to a constant 1.0
reproduces the same frozen v0.3.0 values (gate 9), the feed-forward
arm F (blind) with cascade/spooky OFF reproduces the frozen v0.1.0
blind values (gate 10, seed 7 P = 0.827434 / W = 0.820491 and the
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
the frozen v0.9.0 hybrid values (gate 18, W0125 code path,
10-seed mean P = 0.652361 / W = 0.696979 and seed-7
P = 0.688796 / W = 0.564628 at 0.50) and the ungated-at-w control
with its world step restored to 1.0 reproduces the frozen v0.4.0
ungated values (gate 18, U00125 code path, seed 7 at 0.20
P = 0.753815 / W = 0.820593 and 10-seed mean at 0.50
P = 0.583621 / W = 0.761808), the finest arm with its world step
restored to 1.0 reproduces the frozen v0.9.0 hybrid values
(gate 19, NEW: W00625 code path, 10-seed mean P = 0.652361 /
W = 0.696979 and seed-7 P = 0.688796 / W = 0.564628 at 0.50)
and the ungated-at-w control with its world step restored to 1.0
reproduces the frozen v0.4.0 ungated values (gate 19, NEW:
U000625 code path, seed 7 at 0.20 P = 0.753815 / W = 0.820593
and 10-seed mean at 0.50 P = 0.583621 / W = 0.761808), arm V
reproduces the frozen v0.4.0 gated seed-7 P/W at 0.50
(P = 0.563402, W = 0.614590), the pooled-threshold run reproduces
the frozen v0.5.0 Arm B values (10-seed mean P = 0.522016 /
W = 0.717419 and seed-7 P = 0.605443 / W = 0.650172 at 0.50),
and the ungated arm reproduces the frozen v0.4.0 ungated values
(seed 7 at 0.20; 10-seed mean P 0.583621 / W 0.761808 at 0.50)
while the re-measured F arm reproduces the frozen v0.8.0 Arm F
10-seed mean at 0.50 (gate 6c). The re-measured W0125 arm
reproduces the frozen v0.16.0 W0125 values (not a numbered gate:
10-seed mean P = 0.946031 / W = 0.572173 and seed-7
P = 0.958093 / W = 0.542412 at 0.50). 732 runs. Targets D* from
the frozen v0.1.0 Phase 1 reference (never re-measured).

**Score: 4/7 claims PASS. The finest step buys the smallest sum step
since the boundary (+0.012 over W0125) — the first halving that did
NOT grow the step — and still misses both bars it was judged
against: the extension bar by 0.018 and the asymptote bar by 0.002.
The step shrank, but the W bill vanished with it: the step is now
carried by a decelerating P gain alone, and W rose. The hybrid's
matched-w sum edge improved for the first time (−0.015, from
−0.020) — and still loses.**

## Main condition (source sigma 0.20, spooky+blend, cascades ON, drive A = 0.02, gamma 0, 10-seed means)

| sigma_w | mode | P | W | P+W | L | D_src | chain mean | rate/100t |
|---|---|---|---|---|---|---|---|---|
| 0.20 | U | 0.740 | 0.862 | 1.601 | 0.722 | 0.9394 | 4.466 | 98.12 |
| 0.20 | F | 0.835 | 0.839 | 1.674 | 0.803 | 0.9394 | 6.304 | 158.66 |
| 0.20 | H | 0.821 | 0.844 | 1.666 | 0.792 | 0.9394 | 6.165 | 149.16 |
| 0.20 | W0125 | 0.967 | 0.589 | 1.556 | 0.957 | 0.9394 | 1.324 (9/10 seeds) | 11.04 |
| 0.20 | W00625 | 0.969 | 0.589 | 1.558 | 0.959 | 0.9394 | 1.195 (9/10 seeds) | 6.58 |
| 0.20 | U000625 | 0.749 | 0.820 | 1.569 | 0.731 | 0.9394 | 1.089 | 5.36 |
| 0.40 | U | 0.652 | 0.812 | 1.464 | 0.628 | 0.9394 | 7.344 | 175.96 |
| 0.40 | F | 0.756 | 0.742 | 1.498 | 0.725 | 0.9394 | 9.577 | 224.32 |
| 0.40 | H | 0.727 | 0.770 | 1.497 | 0.698 | 0.9394 | 9.056 | 211.70 |
| 0.40 | W0125 | 0.955 | 0.577 | 1.532 | 0.946 | 0.9394 | 1.374 | 22.46 |
| 0.40 | W00625 | 0.962 | 0.578 | 1.540 | 0.952 | 0.9394 | 1.336 | 14.24 |
| 0.40 | U000625 | 0.772 | 0.784 | 1.556 | 0.760 | 0.9394 | 1.093 | 13.52 |
| 0.45 | U | 0.621 | 0.791 | 1.412 | 0.596 | 0.9394 | 9.943 | 191.44 |
| 0.45 | F | 0.705 | 0.683 | 1.388 | 0.671 | 0.9394 | 11.713 | 230.34 |
| 0.45 | H | 0.695 | 0.741 | 1.435 | 0.665 | 0.9394 | 11.601 | 225.86 |
| 0.45 | W0125 | 0.951 | 0.574 | 1.525 | 0.941 | 0.9394 | 1.333 | 28.02 |
| 0.45 | W00625 | 0.959 | 0.576 | 1.535 | 0.950 | 0.9394 | 1.254 | 17.50 |
| 0.45 | U000625 | 0.775 | 0.776 | 1.551 | 0.763 | 0.9394 | 1.125 | 14.66 |
| 0.50 | U | 0.584 | 0.762 | 1.345 | 0.559 | 0.9394 | 10.952 | 203.22 |
| 0.50 | F | 0.659 | 0.623 | 1.282 | 0.636 | 0.9394 | 13.367 | 239.26 |
| 0.50 | H | 0.652 | 0.697 | 1.349 | 0.625 | 0.9394 | 14.199 | 236.76 |
| 0.50 | W0125 | 0.946 | 0.572 | 1.518 | 0.937 | 0.9394 | 1.323 | 32.20 |
| 0.50 | W00625 | 0.956 | 0.574 | 1.530 | 0.947 | 0.9394 | 1.320 | 19.42 |
| 0.50 | U000625 | 0.776 | 0.769 | 1.545 | 0.765 | 0.9394 | 1.097 | 17.48 |
| 0.55 | U | 0.530 | 0.721 | 1.251 | 0.506 | 0.9394 | 12.033 | 208.74 |
| 0.55 | F | 0.599 | 0.571 | 1.169 | 0.578 | 0.9394 | 15.310 | 245.74 |
| 0.55 | H | 0.600 | 0.642 | 1.242 | 0.579 | 0.9394 | 14.353 | 242.86 |
| 0.55 | W0125 | 0.941 | 0.571 | 1.512 | 0.932 | 0.9394 | 1.291 | 37.20 |
| 0.55 | W00625 | 0.953 | 0.573 | 1.526 | 0.944 | 0.9394 | 1.315 | 23.96 |
| 0.55 | U000625 | 0.776 | 0.763 | 1.539 | 0.765 | 0.9394 | 1.153 | 19.08 |
| 0.60 | U | 0.403 | 0.593 | 0.995 | 0.381 | 0.9394 | 11.682 | 197.82 |
| 0.60 | F | 0.508 | 0.512 | 1.020 | 0.481 | 0.9394 | 15.708 | 240.86 |
| 0.60 | H | 0.497 | 0.525 | 1.023 | 0.470 | 0.9394 | 15.294 | 238.08 |
| 0.60 | W0125 | 0.935 | 0.569 | 1.505 | 0.926 | 0.9394 | 1.304 | 41.06 |
| 0.60 | W00625 | 0.950 | 0.571 | 1.521 | 0.941 | 0.9394 | 1.340 | 26.98 |
| 0.60 | U000625 | 0.775 | 0.758 | 1.533 | 0.764 | 0.9394 | 1.177 | 21.98 |
| 0.65 | U | 0.355 | 0.463 | 0.818 | 0.334 | 0.9394 | 12.807 | 209.06 |
| 0.65 | F | 0.410 | 0.413 | 0.823 | 0.389 | 0.9394 | 14.868 | 229.70 |
| 0.65 | H | 0.406 | 0.429 | 0.835 | 0.381 | 0.9394 | 15.758 | 233.76 |
| 0.65 | W0125 | 0.929 | 0.568 | 1.497 | 0.919 | 0.9394 | 1.317 | 44.82 |
| 0.65 | W00625 | 0.946 | 0.570 | 1.516 | 0.937 | 0.9394 | 1.294 | 29.86 |
| 0.65 | U000625 | 0.773 | 0.754 | 1.527 | 0.762 | 0.9394 | 1.179 | 22.82 |
| 0.70 | U | 0.327 | 0.390 | 0.717 | 0.310 | 0.9394 | 12.302 | 220.18 |
| 0.70 | F | 0.326 | 0.320 | 0.645 | 0.313 | 0.9394 | 13.678 | 224.86 |
| 0.70 | H | 0.344 | 0.327 | 0.671 | 0.321 | 0.9394 | 12.845 | 228.26 |
| 0.70 | W0125 | 0.922 | 0.567 | 1.489 | 0.912 | 0.9394 | 1.315 | 48.06 |
| 0.70 | W00625 | 0.942 | 0.568 | 1.511 | 0.933 | 0.9394 | 1.275 | 32.78 |
| 0.70 | U000625 | 0.770 | 0.750 | 1.520 | 0.759 | 0.9394 | 1.179 | 23.96 |

Modes: U ungated (empathy allocation, drive A = 0.02 weighted by the
world's local disorder, w = 1.0); F phase-locked broadcast (blind
allocation, uniform drive A = 0.02 toward the source's live phase
theta_j, w = 1.0); H hybrid (uniform base A = 0.02, cascade boosts
weighted by the target site's live disorder, linear shape, mean
targeted multiplier 1.5 by construction, w = 1.0); W0125 / W00625
the same hybrid with the world's own dynamics slowed by
world_step w = 0.0125 / 0.00625 (intrinsic drift ×w, drive at full
per-tick strength, noise sigma_w * sqrt(w * DT)); U000625 the
ungated arm with w = 0.00625 (control: does slowing help the ungated
arm too at the finest extension?). L = source–world phase lock, mean
cos(theta_j − phi_j) over the measure window. D_src is 0.9394 in
every cell: no arm touches the source. Chain mean at 0.20 for W0125
and W00625 is averaged over the 9 seeds that fired eurekae; seed 3
fired none in either arm (see Reading).

## Claims

- **AA1 — PASS.** W00625 minus ungated on P at sigma_w 0.50:
  0.956 − 0.584 = +0.373 unrounded (+0.372690, bar >= +0.05).
  Per-seed W00625 − U on P at 0.50: +0.331, +0.474, +0.412, +0.426,
  +0.441, +0.211, +0.325, +0.354, +0.303, +0.450 — 10/10 positive.
  Per-seed W00625 P at 0.50: 0.966, 0.968, 0.928, 0.977, 0.942,
  0.935, 0.942, 0.962, 0.967, 0.975 (10/10 >= 0.60, against H 7/10
  and ungated 5/10) — the spread is 0.928–0.977, a touch wider
  than W0125's 0.919–0.964, so the finest arm is NOT the tightest
  spread in the arc; W0125 keeps that. Seed 42, the lowest-D* seed
  (0.899), is at 0.928 under W00625, against 0.919 under W0125
  and 0.516 ungated: the slowest world lifts the weakest seed the
  most, again. See Reading.
- **AA2 — PASS.** W00625 minus ungated on P+W at sigma_w 0.50:
  1.530 − 1.345 = +0.185 unrounded (+0.184924, bar >= +0.03). The
  sum fix holds — and grows: the W00625 sum gap over ungated per
  sigma_w is −0.043 at 0.20, +0.076 at 0.40, +0.123 at 0.45,
  +0.185 at 0.50, +0.275 at 0.55, +0.525 at 0.60, +0.698 at 0.65,
  +0.794 at 0.70. The only negative cell is at 0.20, where
  W00625's W loss (−0.273) outweighs its P gain (+0.229). See
  Reading.
- **AA3 — FAIL.** W00625 P+W at sigma_w 0.50 minus frozen W0125's
  1.518204534399183: 1.530 − 1.518 = +0.012 unrounded
  (+0.012148, bar >= +0.03). The finest arm beats the boundary
  pick by two-fifths of the bar. The sum curve at 0.50 across
  w is 1.349 (H, w = 1.0), 1.377 (W75, frozen), 1.407 (SLOW,
  frozen), 1.434 (W35, frozen), 1.455 (SLOWER, frozen), 1.477
  (W15, frozen), 1.484 (W10), 1.488 (W075), 1.494 (W05), 1.505
  (W025), 1.518 (W0125), 1.530 (W00625): the steps are +0.028,
  +0.030, +0.027, +0.020, +0.023, +0.006, +0.004, +0.006, +0.011,
  +0.013, +0.012 — the last step is SMALLER than the one before
  it, for the first time since the boundary. See Reading.
- **AA4 — PASS.** W00625 P at sigma_w 0.50: 0.956 (bar >= 0.65,
  margin +0.306). W00625's P is above the 0.65 band at every grid
  point (0.969, 0.962, 0.959, 0.956, 0.953, 0.950, 0.946, 0.942)
  — including 0.942 at the hottest grid point, still above 0.60
  there.
- **AA5 — PASS.** Cliff (P crosses 0.60 downward, interpolated):
  ungated 0.478 (bracket 0.45–0.50), W00625 0.700 (edge — see
  below). Difference W00625 − U = 0.700 − 0.478 = +0.222 unrounded
  (+0.221880, bar >= +0.05). The W00625 cliff value is the GRID EDGE
  under the frozen edge rule: W00625's P never crosses 0.60 within
  the grid (0.942 at 0.70, still above 0.60), so the rule returns
  grid[-1] = 0.70 — conservative, the true cliff is at or beyond
  0.70 and the grid would need to extend to find it. All three
  slowed arms sit at the edge: W0125, W00625 and U000625 all 0.700.
  The cliffs move right monotonically with slowing for the
  w = 1.0 arms (H 0.550, F 0.549) and then pin at the edge for
  every slowed arm — the cliff has stopped discriminating
  between slowed arms, and only the P at 0.70 does (W00625 0.942,
  W0125 0.922, U000625 0.770).
- **AA6 — FAIL, by 0.002.** The sum step W00625 − W0125 at sigma_w
  0.50 is +0.012148 (bar <= +0.01). The step did NOT halve again
  as the prereg expected: the steps across the boundary are
  +0.006 (W15 → W10, frozen), +0.004 (W10 → W075), +0.006
  (W075 → W05), +0.011 (W05 → W025), +0.013 (W025 → W0125),
  +0.012 (W0125 → W00625) — the step shrank, but only by 0.001,
  from the largest since the boundary to the second-largest. The
  prereg's expectation was that the step size keeps halving,
  w = 0.00625 buys ~+0.003 and the curve has asymptoted at
  ~1.521; measured W00625 is 1.530352, ABOVE the expected
  asymptote, so that expectation was wrong in both halves again.
  The bar is not moved: +0.012148 > +0.01, so the curve is still
  rising by the frozen rule. But see the drift note in the
  Reading: the 0.002 margin is smaller than the drift scale of
  the window-averaged values, so AA6's FAIL is a fail by the
  frozen rule with a genuine ±few-hundredths uncertainty
  attached — AA3's 0.018 margin is not in doubt the same way.
- **AA7 — FAIL, but the edge improved.** The matched-w sum edge
  W00625 − U000625 at sigma_w 0.50 is −0.014905 (bar >= 0).
  Per-seed dP +0.114 to +0.229 (10/10 positive) and per-seed dW
  −0.270 to −0.142 (10/10 negative): the hybrid wins P on every
  seed and loses W on every seed, and the W loss wins — but by
  LESS than at w = 0.0125 (−0.020166 there) and less than at
  w = 0.025 (−0.020) and w = 0.05 (−0.023). The matched-w edge
  improved for the first time in the arc. The hybrid's
  allocation advantage does not turn back at the finest w, but
  it stops getting worse. See Reading.

## Reading: the step shrank, the W bill reversed, and the matched-w edge improved — and still nothing passes the bars (AA1–AA7)

**The creep stopped speeding up — at the main condition (AA3, AA6).**
At 0.50 the sum steps across w are +0.028, +0.030, +0.027, +0.020,
+0.023, +0.006, +0.004, +0.006, +0.011, +0.013, +0.012. The v0.16.0
reading said the steps were "growing again"; v0.17.0 shows the growth
stops at the next halving: +0.013, then +0.012 — the first step since
the boundary that is smaller than the one before it. The prereg
extrapolated halving steps to an asymptote near 1.521; measured
W00625 is 1.530352, above it, and the last step is the second-largest
since the boundary. But the composition of the step changed again,
and this time it changed sign: the P gain per halving keeps
decelerating (+0.021 for W05 → W025, +0.015 for W025 → W0125,
+0.010 for W0125 → W00625), while the W change per step went
−0.010, then −0.002, then +0.002 — the W bill has not just stopped
growing, it has REVERSED: W00625's W (0.574) is HIGHER than
W0125's (0.572). The step is now carried by a decelerating P gain
alone, with W adding rather than costing. At +0.012 per halving and
barely falling, the +0.03 bar over W0125 sits about two more
halvings away — if the steps hold. The extension was cheap and it
settled the question the prereg asked — the sum does not turn by
w = 0.00625, and it does not asymptote cleanly either. It creeps —
and the creep has stopped speeding up at the main condition, though
it has not stopped. One qualification the grid adds: the step
W00625 − W0125 GROWS with heat (+0.002 at 0.20, +0.008 at 0.40,
+0.010 at 0.45, +0.012 at 0.50, +0.015 at 0.55, +0.016 at 0.60,
+0.019 at 0.65, +0.022 at 0.70), carried by a P gain that grows
with heat (+0.002 to +0.020) against a W gain that is positive at
every grid point (+0.0002 to +0.0021) — so the step's shrinkage
is a main-condition fact, not a grid-wide one: at the hottest grid
point the step is still growing.

**The world is still moving inside the measure window — in all
arms (diagnostic, and the finding that qualifies AA6).** The prereg
chose to measure the drift explicitly rather than lengthen the run,
and the split is in the data: first half of the window
(ticks 1500–1749) vs second half (1750–1999) at 0.50. W00625 seed 7
P 0.9592 → 0.9722 (+0.013), W 0.5721 → 0.5278 (−0.044), sum
1.5313 → 1.5000 (−0.031); seed 42 P +0.016, W −0.024, sum −0.009;
seed 21 P +0.009, W −0.026, sum −0.017. U000625 seed 7 P +0.062,
W −0.032, sum +0.030; seed 42 P +0.031, W −0.002, sum +0.029;
seed 21 P +0.003, W −0.038, sum −0.035. W0125 seed 7 P +0.018,
W −0.058, sum −0.040; seed 42 P +0.019, W −0.017, sum +0.002;
seed 21 P +0.008, W −0.015, sum −0.006. Three things follow.
First, the drift is NOT a w = 0.00625 settling failure: W0125
(1.875 time constants) and U000625 drift by as much as W00625
does (under one time constant), in the same directions — the
world keeps being pulled toward psi and away from chi across the
window in every slowed arm, so the relaxation picture (a single
time constant, then steady state) is incomplete for the slow-world
regime: the drive keeps accumulating. The prereg's reason for not
lengthening stands: a longer run would not buy a settled state,
only a later window. Second, the measured P/W are window averages
over a still-moving world, not steady states — but the STEP
W00625 − W0125 compares two arms drifting the same way, so the
step is more stable than either arm's absolute values. The drift
scale on the sum is a few hundredths per seed and seed-dependent
in sign (W00625's three sums all fall, U000625's two rise and one
falls, W0125's seed 7 falls hardest), so the 10-seed mean step
carries a genuine ±few-thousandths uncertainty from the drift:
AA6's 0.002 margin is BELOW that scale — its FAIL stands by the
frozen rule, but a longer run could plausibly move it either way —
while AA3's 0.018 margin is above it and not in doubt the same way.
Third, the drift now dominates the verdict margin itself for the
third version in a row (Y6 0.001, Z6 0.003, AA6 0.002): at
w = 0.003125 the time constant is ~3200 ticks against 1500
projection ticks — under HALF a time constant before the window
opens — so the next version's prereg faces the lengthening
question sharper than this one did, and the honest answer may
have to change: measuring the drift again would only re-qualify
a verdict the drift can already move, and the step's 0.002
margin is now smaller than the per-seed drift on any single seed.

**A seed can sit above threshold for the whole window, again
(new finding, second occurrence).** W00625 seed 3 at sigma_w 0.20
fired ZERO eurekae in the measure window (rate 0.0, chain_n 0):
its P series runs 0.985–0.993, so the world sits above the 0.9
eureka threshold on every tick and there is no crossing to
detect — hence chain_mean None. The chain mean at 0.20 is
therefore averaged over the 9 seeds that fired (1.195), and the
behaviour is now frozen as a test
(test_finest_w_can_sit_above_threshold). W0125 seed 3 at 0.20
fired zero eurekae again too (the v0.16.0 case, same seed, same
grid point) — the behaviour is stable across versions, not a
one-run fluke: at the finest w and the coolest grid point, a
seed never comes down at all. The eureka count is not a clock of
the world; at slow w it measures how often the world leaves psi,
and a world that never leaves scores nothing while scoring the
highest P in the arc (0.990). Any future use of the eureka rate
as a health metric must reckon with a zero that means "too
locked", not "dead".

**The optimum is heat-dependent, and at low heat slowing now
hurts both arms (diagnostic).** Best hybrid w by sum: W00625 at
0.20 (1.558, beating W0125 by +0.002) and W00625 from 0.40 up
(1.540, 1.535, 1.530, 1.526, 1.521, 1.516, 1.511). At 0.20 the
sum ranking inverts completely: U 1.601, U000625 1.569, W00625
1.558, W0125 1.556. Slowing hurts the sum at 0.20 for BOTH arms,
the hybrid more than the ungated: W00625 − U on P+W is −0.043
there, its only negative cell, because the W loss (−0.273)
outweighs the P gain (+0.229), and U000625 − U is −0.032 for the
same reason (P +0.009, W −0.042). At 0.40 and above the P gain
dominates and the smallest w wins by growing margins (+0.076
at 0.40, +0.185 at 0.50, +0.794 at 0.70). The honest summary
is still a curve: w* ≈ 1.0 at 0.20, ≈ 0.05 at 0.40, ≤ 0.00625 at
0.45 and above — and the curve's low-heat end now says the
w lever itself turns off below σ_w ≈ 0.40.

**Slowing is a world lever, and at w = 0.00625 the ungated arm
beats the best hybrid on the sum at every grid point
(diagnostic, and the finding that matters most).** The U000625
control deepens the v0.13.0/v0.14.0/v0.15.0/v0.16.0
decomposition: at 0.50, slowing the ungated arm alone buys
+0.200 of sum (U000625 1.545 vs U 1.345; P +0.193, W +0.007 —
W now RISES with slowing for the ungated arm too), against the
hybrid's +0.185 over the same baseline — the ungated arm alone
now beats the best hybrid outright, and it does so at EVERY
sigma_w: U000625 − W00625 on P+W is +0.011 at 0.20, +0.016 at
0.40, +0.016 at 0.45, +0.015 at 0.50, +0.012 at 0.55, +0.012 at
0.60, +0.011 at 0.65, +0.009 at 0.70. At matched w = 0.00625 the
hybrid's sum edge over ungated is −0.015 (P +0.180, W −0.195;
per-seed dP +0.114 to +0.229, 10/10 positive, and per-seed dW
−0.270 to −0.142, 10/10 negative) — IMPROVED from −0.020 at
w = 0.0125, the first improvement in the matched-w series
(−0.009, −0.006, −0.023, −0.020, −0.020, −0.015), but still a
loss. The hybrid's allocation advantage, which was +0.004 on
the sum at w = 1.0, is negative at every slowed w and has
stopped getting worse without turning back: the slower the world,
the more the hybrid wins P and the more it loses W, and the W
loss wins by a shrinking margin. The sum win of W00625 over U
(+0.185) decomposes as +0.200 from slowing the world alone
(U000625 − U) and −0.015 from the hybrid at the slower w
(W00625 − U000625). At 0.70 the decomposition is starker:
slowing the ungated arm alone buys +0.803 of sum (U000625 1.520
vs U 0.717) — more than any hybrid arm's total gain over
ungated at any grid point — while the hybrid at matched w loses
the sum by −0.009. The w lever belongs to the world: a slow
world follows ANY drive better, including the empathy drive the
hybrid was built to beat, and at w = 0.00625 the empathy drive
follows better than the hybrid does. Any future lever that
claims to improve the projection must now be tested at matched
w, not only at w = 1.0 — otherwise it may be measuring the
world's speed, not its own effect. AA7 was the prereg's way of
asking whether the finest extension finally turns the matched-w
edge: it does not — but it narrows it, for the first time, and
that narrowing is the one number in this version that points
the other way. The combination's sum case is therefore still
closed at this w — its expected sum gain over the tuned-w
hybrid alone is ~0, and any combination built next must be
judged on P, against the tuned-w hybrid at the same w, not
against ungated.

**The lock still carries the gain, and it is the largest in
the arc (diagnostic).** The lock gap at 0.50 rises
monotonically as w falls: H +0.066, W025 +0.362, W0125 +0.378,
W00625 +0.388 — the largest lock gap in the arc — and per grid
point the W00625 lock gap peaks at 0.70 (+0.623). The per-seed
lock-gain / P-gain correlation at 0.50 stays 0.88–0.92 for H,
W0125 and W00625 (10/10 dL and 10/10 dP positive for every
arm). The lock is the mechanism, and it engages more fully the
slower the world gets. Note the split the U000625 control adds:
U000625's lock gap at 0.50 is +0.206 (L 0.765 vs U 0.559), well
below W00625's +0.388, yet U000625 beats W00625 on the sum —
because the lock buys P, and P is only half the sum. The
hybrid's extra lock (+0.182 over U000625) buys +0.180 of P and
costs −0.195 of W. The lock is the P mechanism; the W bill is
where the hybrid loses, and at w = 0.00625 the bill still exceeds
the purchase — but by 0.015, against 0.020 at w = 0.0125 and 0.023
at w = 0.05 — so the gap is narrowing because the P purchase
grows faster than the bill (+0.154 → +0.180 against −0.174 →
−0.195). The W level itself rose this halving for both arms
(hybrid 0.572 → 0.574, ungated control 0.747 → 0.769); the bill
grew only because the control's W rose faster.

**The cascades are nearly gone at w = 0.00625 (diagnostic).**
W00625's chain mean at 0.50 is 1.320 (H 14.199, W0125 1.323) and
its rate is 19.42 (H 236.76) — fewer eurekae than the ungated
arm at w = 1.0 (203.22), though slightly more than U000625
(17.48), and W00625's chains are the shortest of any hybrid arm
at 0.20 (1.195). The chains shorten monotonically with slowing
at every sigma_w (W00625: 1.195 at 0.20 rising only to 1.275 at
0.70, against H's 6.165 to 12.845), and the rate falls
monotonically too (W00625: 6.58 at 0.20 to 32.78 at 0.70,
against H's 149.16 to 228.26). The world sits close to psi and
stays above threshold instead of crossing it, so it fires fewer
eurekae and builds shorter chains while scoring a higher P. The
cascades are not the mechanism at any w; the lock is. This
matters for the combination: the H3 cubic shape tunes the
cascade boosts, and at w = 0.00625 there is almost nothing left
to tune — the boosts fire rarely and the chains are ~1.3
long. The shape's +0.021 sum gain at w = 1.0 was bought on
chains of mean length 14.2; at w = 0.00625 the same shape has
chains of 1.3 to work with.

**The normalization check passes (diagnostic).** The mean
targeted multiplier is exactly 1.500000 for H, W0125 and W00625
at 0.50, and the realized q ranges are H [0.000, 11.866],
W0125 [0.000, 8.229], W00625 [0.000, 6.991]. The world sits
closer to psi when slowed, so its disorder shape is flatter
and the boost weights have less to redistribute — consistent
with the redistribution story. Gate 19 proves the code path
is H with only the world step changed. The failures of AA3,
AA6 and AA7 are in the sweep's reach, not in the implementation.

## Decision rule: AA3 fails AND AA6 fails — extend to w = 0.003125 BEFORE combining

AA3 failed (+0.012 < +0.03) and AA6 failed (+0.012148 > +0.01),
so the prereg's decision rule fires its third branch: the
curve is still rising, and the next step is **w = 0.003125
BEFORE combining** — the combination (tuned w + H3 cubic
boosts at the tuned w) is NOT the next version. The next
candidate, named here and NOT built here: **EXTEND w TO 0.003125
— hybrid W003125 plus an ungated-at-w = 0.003125 control
U0003125, on the same grid and seeds — to find whether the sum
turns or asymptotes at the next halving.** Three caveats the
U000625 control and the drift check add to that extension:
first, at matched w the hybrid's sum edge over ungated improved
to −0.015 — the first improvement in the arc — so the extension
should be judged on the hybrid-vs-ungated gap at matched
w = 0.003125 as much as on the hybrid's own sum, and a second
improvement would start to look like a turn rather than noise;
second, the combination's expected sum gain over the tuned-w
hybrid alone is now ~0 — AA7 failed, the shape bought +0.021
at w = 1.0 on chains of mean length 14.2, and at w = 0.00625
the chains are 1.3 long, so there is almost nothing left for
the shape to reshape — and when the combination is eventually
built, its bar should be judged against the tuned-w hybrid at
the same w, not against ungated, and the honest prior is that
it buys little on the sum, though it may still buy P. A third
caveat the drift check adds: at w = 0.003125 the time constant
is ~3200 ticks against 1500 projection ticks — under HALF a
time constant before the window opens — and the drift already
dominates the AA6 verdict margin at w = 0.00625 (0.002 against
a few-hundredths drift scale), so the extension's prereg faces
the lengthening question sharper than this one did: measuring
the drift again would only re-qualify a verdict the drift can
already move, and lengthening the run is now the serious
candidate even though it breaks comparability with the frozen
values — the next prereg must say which, before measuring, and
if it lengthens, the frozen arms must be re-measured in the
same new window or the AA3-style bar against a frozen value
stops meaning anything.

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
  matched-w sum by 0.020 (Z7, −0.020166) — and the finest world
  pushes it further still (AA1 +0.373, AA2 +0.185, AA4 0.956,
  AA5 +0.222 edge), with a per-seed P spread of 0.928–0.977 at
  0.50 — a touch wider than W0125's, so the finest arm does NOT
  take the tightest-spread record — while missing the extension
  bar by 0.018 (AA3, +0.012) and the asymptote bar by 0.002
  (AA6, +0.012148), and losing the matched-w sum by 0.015 (AA7,
  −0.014905) — the first improvement in the matched-w edge.
- The arc's levers now have a clear ranking by what they do to the
  sum at the main condition: the finest world +0.185 (W00625) and
  the finer world +0.173 (W0125), the deeper world +0.160 (W025),
  the extended world +0.149 (W05), the extended world +0.142
  (W075), the tuned world +0.138 (W10) and +0.132 (W15), the
  slower world +0.062 (SLOW) and +0.109 (SLOWER), the steeper
  shape +0.022 (H2) and +0.025 (H3), the hybrid +0.004, the
  uniform drive −0.064, the smaller drive −0.039 (H15), the gates
  negative throughout, the weights zero. Only slowing the world
  clears the +0.03 bar — and the finest world clears it more than
  six times over at w = 0.00625. But the ranking has a shadow:
  slowing the UNGATED arm alone buys +0.200 at w = 0.00625, more
  than any hybrid arm's total gain, so the lever ranking is a
  world ranking, not a drive ranking.
- The lock L is a real mechanism, not a label: per-seed ΔL and ΔP
  correlate at r = 0.88–0.95 for H, H2, H3, SLOW, W35, SLOWER,
  W15, W10, W075, W05, W025, W0125 and W00625 alike. When a lever
  shades the lock, P follows, seed by seed; when it strengthens
  the lock, P follows upward. The lock gap at 0.50 is now +0.388
  (W00625), the largest in the arc, peaking at +0.623 at 0.70.
- The cliff is no longer where levers die: the shape helped most
  where hottest, and slowing the world helps most where hottest by
  a far larger margin — W00625's sum advantage over ungated is
  +0.185 at 0.50 and +0.794 at 0.70, and U000625's is +0.200 and
  +0.803. Any future mechanism that assumes the cliff is where
  levers die must reckon with two levers that live there, and the
  second one lives there hardest.
- The deepest reframing in this version is not about w: it is
  about what w acts on, again — and about what the window
  measures. The U000625 control shows that slowing the world
  alone — with the empathy drive the hybrid was built to beat —
  buys +0.200 of sum at 0.50 and +0.803 at 0.70, beats the best
  hybrid on the sum at every grid point, and that at matched
  w = 0.00625 the hybrid's sum edge over ungated is −0.015 and
  has improved for the first time, after five halvings of getting
  worse or staying flat. The arc's biggest lever is a property
  of the world, not of the drive. The hybrid's allocation
  advantage was a w = 1.0 effect, and it is now a w = 1.0 effect
  that reverses — though the reversal is narrowing. And the drift
  check shows the window-averaged values are averages over a
  still-moving world in the slow regime — the step is stable
  because both arms drift the same way, but any verdict with a
  margin below the drift scale (AA6's 0.002) carries that
  uncertainty with it, and the step's own composition has flipped:
  the W bill that carried the last three steps is gone, the step
  is P alone, and P's gain per halving is decelerating. Any future
  lever that claims to improve the projection must now be tested
  at matched w, not only at w = 1.0 — otherwise it may be
  measuring the world's speed, not its own effect.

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
