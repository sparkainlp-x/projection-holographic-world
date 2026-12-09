# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Results — Tune w, find the optimum: projection-holographic-world, v0.13.0

Measured 2026-12-08 (~22:19 EST). Run time ~5m28 s, exit 0. Tests 89/89
pass on Python 3.12 and 3.11. All fifteen regression gates passed first
time: the source BOTH mean var ratio reproduces the frozen v0.2.0 value
0.9158506620072608, gamma 0 cascade off reproduces the frozen v0.1.0
empathy P/W for seed 7 (P = 0.730825, W = 0.841957), gamma 0 cascade ON
spooky OFF reproduces the frozen v0.2.0 empathy P/W for seed 7
(P = 0.742710, W = 0.828242), gate forced ON reproduces the frozen
v0.3.0 spooky empathy P/W for seed 7 (P = 0.753815, W = 0.820593),
each gated arm forced ON with scale 1.0 (A, B, C, P, Q) reproduces the
same frozen v0.3.0 values, each modulation variant with its weight
frozen to a constant 1.0 reproduces the same frozen v0.3.0 values
(gate 9), the feed-forward arm F (blind) with cascade/spooky OFF
reproduces the frozen v0.1.0 blind values (gate 10, seed 7
P = 0.827434 / W = 0.820491 and the 10-seed mean P = 0.779558 /
W = 0.882587), the hybrid arm H with its boost weights frozen
uniform (override 1.0) reproduces the frozen v0.8.0 Arm F values
(gate 11, 10-seed mean P = 0.658876 / W = 0.622898 and seed-7
P = 0.702842 / W = 0.500284 at 0.50), the re-measured H arm
reproduces the frozen v0.9.0 hybrid values (gate 12, 10-seed mean
P = 0.652361 / W = 0.696979 and seed-7 P = 0.688796 / W = 0.564628
at 0.50), each steeper arm with its exponent set to 1.0 reproduces
the frozen v0.9.0 hybrid values (gate 13, both H2 and H3 code
paths, 10-seed mean and seed-7 at 0.50), each slower-world arm with
its world step restored to 1.0 reproduces the frozen v0.9.0 hybrid
values (gate 14, both SLOW and SLOWER code paths, 10-seed mean
and seed-7 at 0.50), each tuned-w arm with its world step restored
to 1.0 reproduces the frozen v0.9.0 hybrid values (gate 15, NEW:
all four W75/W35/W15/W10 code paths, 10-seed mean and seed-7 at
0.50), arm V reproduces the frozen v0.4.0 gated seed-7 P/W at 0.50
(P = 0.563402, W = 0.614590), the pooled-threshold run reproduces
the frozen v0.5.0 Arm B values (10-seed mean P = 0.522016 /
W = 0.717419 and seed-7 P = 0.605443 / W = 0.650172 at 0.50), and
the ungated arm reproduces the frozen v0.4.0 ungated values (seed 7
at 0.20; 10-seed mean P 0.583621 / W 0.761808 at 0.50) while the
re-measured F arm reproduces the frozen v0.8.0 Arm F 10-seed mean
at 0.50 (gate 6c). 1062 runs. Targets D* from the frozen v0.1.0
Phase 1 reference (never re-measured).

**Score: 4/6 claims PASS. The sum keeps rising as w falls — the
smallest w wins everywhere at the main condition, so there is no
interior optimum to find, and the tuning bar misses by 0.001.**

## Main condition (source sigma 0.20, spooky+blend, cascades ON, drive A = 0.02, gamma 0, 10-seed means)

| sigma_w | mode | P | W | P+W | L | D_src | chain mean | rate/100t |
|---|---|---|---|---|---|---|---|---|
| 0.20 | U | 0.740 | 0.862 | 1.601 | 0.722 | 0.9394 | 4.466 | 98.12 |
| 0.20 | F | 0.835 | 0.839 | 1.674 | 0.803 | 0.9394 | 6.304 | 158.66 |
| 0.20 | H | 0.821 | 0.844 | 1.666 | 0.792 | 0.9394 | 6.165 | 149.16 |
| 0.20 | W75 | 0.857 | 0.810 | 1.667 | 0.831 | 0.9394 | 5.028 | 133.82 |
| 0.20 | SLOW | 0.896 | 0.759 | 1.655 | 0.874 | 0.9394 | 3.323 | 108.00 |
| 0.20 | W35 | 0.919 | 0.717 | 1.637 | 0.900 | 0.9394 | 2.706 | 89.26 |
| 0.20 | W15 | 0.947 | 0.646 | 1.594 | 0.933 | 0.9394 | 1.812 | 46.18 |
| 0.20 | W10 | 0.954 | 0.624 | 1.578 | 0.941 | 0.9394 | 1.717 | 35.16 |
| 0.20 | SLOWER | 0.934 | 0.685 | 1.618 | 0.917 | 0.9394 | 2.218 | 68.82 |
| 0.20 | U05 | 0.795 | 0.809 | 1.603 | 0.788 | 0.9394 | 3.163 | 84.44 |
| 0.20 | U025 | 0.816 | 0.772 | 1.587 | 0.815 | 0.9394 | 2.005 | 53.98 |
| 0.40 | U | 0.652 | 0.812 | 1.464 | 0.628 | 0.9394 | 7.344 | 175.96 |
| 0.40 | F | 0.756 | 0.742 | 1.498 | 0.725 | 0.9394 | 9.577 | 224.32 |
| 0.40 | H | 0.727 | 0.770 | 1.497 | 0.698 | 0.9394 | 9.056 | 211.70 |
| 0.40 | W75 | 0.766 | 0.750 | 1.515 | 0.739 | 0.9394 | 6.541 | 194.66 |
| 0.40 | SLOW | 0.812 | 0.717 | 1.529 | 0.789 | 0.9394 | 4.056 | 170.16 |
| 0.40 | W35 | 0.845 | 0.687 | 1.532 | 0.825 | 0.9394 | 3.103 | 146.26 |
| 0.40 | SLOWER | 0.869 | 0.661 | 1.531 | 0.851 | 0.9394 | 2.669 | 127.06 |
| 0.40 | W15 | 0.896 | 0.628 | 1.525 | 0.881 | 0.9394 | 1.979 | 98.48 |
| 0.40 | W10 | 0.912 | 0.608 | 1.520 | 0.899 | 0.9394 | 1.664 | 78.64 |
| 0.40 | U05 | 0.712 | 0.790 | 1.502 | 0.694 | 0.9394 | 3.728 | 136.08 |
| 0.40 | U025 | 0.757 | 0.765 | 1.522 | 0.744 | 0.9394 | 2.380 | 102.88 |
| 0.45 | U | 0.621 | 0.791 | 1.412 | 0.596 | 0.9394 | 9.943 | 191.44 |
| 0.45 | F | 0.705 | 0.683 | 1.388 | 0.671 | 0.9394 | 11.713 | 230.34 |
| 0.45 | H | 0.695 | 0.741 | 1.435 | 0.665 | 0.9394 | 11.601 | 225.86 |
| 0.45 | W75 | 0.734 | 0.727 | 1.461 | 0.707 | 0.9394 | 7.954 | 206.52 |
| 0.45 | SLOW | 0.783 | 0.701 | 1.484 | 0.759 | 0.9394 | 4.646 | 181.06 |
| 0.45 | W35 | 0.819 | 0.676 | 1.495 | 0.797 | 0.9394 | 3.321 | 159.12 |
| 0.45 | SLOWER | 0.846 | 0.654 | 1.500 | 0.827 | 0.9394 | 2.695 | 137.52 |
| 0.45 | W15 | 0.878 | 0.625 | 1.503 | 0.862 | 0.9394 | 2.078 | 109.32 |
| 0.45 | W10 | 0.897 | 0.606 | 1.503 | 0.883 | 0.9394 | 1.754 | 87.06 |
| 0.45 | U05 | 0.684 | 0.779 | 1.464 | 0.664 | 0.9394 | 4.265 | 146.92 |
| 0.45 | U025 | 0.733 | 0.762 | 1.494 | 0.718 | 0.9394 | 2.558 | 113.30 |
| 0.50 | U | 0.584 | 0.762 | 1.345 | 0.559 | 0.9394 | 10.952 | 203.22 |
| 0.50 | F | 0.659 | 0.623 | 1.282 | 0.636 | 0.9394 | 13.367 | 239.26 |
| 0.50 | H | 0.652 | 0.697 | 1.349 | 0.625 | 0.9394 | 14.199 | 236.76 |
| 0.50 | W75 | 0.693 | 0.684 | 1.377 | 0.675 | 0.9394 | 9.026 | 214.66 |
| 0.50 | SLOW | 0.730 | 0.677 | 1.407 | 0.706 | 0.9394 | 5.748 | 187.22 |
| 0.50 | W35 | 0.774 | 0.661 | 1.434 | 0.751 | 0.9394 | 4.071 | 166.32 |
| 0.50 | SLOWER | 0.809 | 0.645 | 1.455 | 0.789 | 0.9394 | 2.941 | 146.34 |
| 0.50 | W15 | 0.857 | 0.621 | 1.477 | 0.840 | 0.9394 | 2.193 | 117.92 |
| 0.50 | W10 | 0.880 | 0.604 | 1.484 | 0.865 | 0.9394 | 1.868 | 97.80 |
| 0.50 | U05 | 0.651 | 0.765 | 1.416 | 0.629 | 0.9394 | 4.784 | 156.94 |
| 0.50 | U025 | 0.704 | 0.756 | 1.461 | 0.686 | 0.9394 | 2.759 | 121.48 |
| 0.55 | U | 0.530 | 0.721 | 1.251 | 0.506 | 0.9394 | 12.033 | 208.74 |
| 0.55 | F | 0.599 | 0.571 | 1.169 | 0.578 | 0.9394 | 15.310 | 245.74 |
| 0.55 | H | 0.600 | 0.642 | 1.242 | 0.579 | 0.9394 | 14.353 | 242.86 |
| 0.55 | W75 | 0.640 | 0.628 | 1.268 | 0.621 | 0.9394 | 10.282 | 219.18 |
| 0.55 | SLOW | 0.684 | 0.636 | 1.320 | 0.666 | 0.9394 | 6.033 | 191.00 |
| 0.55 | W35 | 0.741 | 0.645 | 1.385 | 0.718 | 0.9394 | 4.326 | 173.28 |
| 0.55 | SLOWER | 0.787 | 0.633 | 1.420 | 0.767 | 0.9394 | 3.305 | 155.92 |
| 0.55 | W15 | 0.832 | 0.615 | 1.448 | 0.815 | 0.9394 | 2.367 | 126.02 |
| 0.55 | W10 | 0.860 | 0.601 | 1.461 | 0.845 | 0.9394 | 1.954 | 107.36 |
| 0.55 | U05 | 0.616 | 0.745 | 1.360 | 0.594 | 0.9394 | 6.058 | 164.86 |
| 0.55 | U025 | 0.675 | 0.746 | 1.421 | 0.655 | 0.9394 | 2.962 | 128.04 |
| 0.60 | U | 0.403 | 0.593 | 0.995 | 0.381 | 0.9394 | 11.682 | 197.82 |
| 0.60 | F | 0.508 | 0.512 | 1.020 | 0.481 | 0.9394 | 15.708 | 240.86 |
| 0.60 | H | 0.497 | 0.525 | 1.023 | 0.470 | 0.9394 | 15.294 | 238.08 |
| 0.60 | W75 | 0.589 | 0.584 | 1.173 | 0.572 | 0.9394 | 11.693 | 224.30 |
| 0.60 | SLOW | 0.658 | 0.618 | 1.277 | 0.638 | 0.9394 | 7.580 | 201.14 |
| 0.60 | W35 | 0.701 | 0.604 | 1.305 | 0.685 | 0.9394 | 4.706 | 178.20 |
| 0.60 | SLOWER | 0.741 | 0.606 | 1.347 | 0.726 | 0.9394 | 3.729 | 162.42 |
| 0.60 | W15 | 0.804 | 0.609 | 1.413 | 0.786 | 0.9394 | 2.552 | 134.46 |
| 0.60 | W10 | 0.838 | 0.597 | 1.435 | 0.822 | 0.9394 | 2.111 | 113.42 |
| 0.60 | U05 | 0.567 | 0.713 | 1.280 | 0.546 | 0.9394 | 6.415 | 168.18 |
| 0.60 | U025 | 0.639 | 0.719 | 1.358 | 0.623 | 0.9394 | 3.388 | 131.70 |
| 0.65 | U | 0.355 | 0.463 | 0.818 | 0.334 | 0.9394 | 12.807 | 209.06 |
| 0.65 | F | 0.410 | 0.413 | 0.823 | 0.389 | 0.9394 | 14.868 | 229.70 |
| 0.65 | H | 0.406 | 0.429 | 0.835 | 0.381 | 0.9394 | 15.758 | 233.76 |
| 0.65 | W75 | 0.481 | 0.462 | 0.942 | 0.461 | 0.9394 | 12.223 | 219.80 |
| 0.65 | SLOW | 0.588 | 0.542 | 1.130 | 0.568 | 0.9394 | 8.159 | 198.78 |
| 0.65 | W35 | 0.659 | 0.575 | 1.234 | 0.641 | 0.9394 | 5.264 | 179.54 |
| 0.65 | SLOWER | 0.699 | 0.564 | 1.263 | 0.684 | 0.9394 | 4.051 | 164.32 |
| 0.65 | W15 | 0.763 | 0.579 | 1.342 | 0.745 | 0.9394 | 2.856 | 137.00 |
| 0.65 | W10 | 0.809 | 0.589 | 1.398 | 0.792 | 0.9394 | 2.253 | 117.08 |
| 0.65 | U05 | 0.500 | 0.644 | 1.144 | 0.475 | 0.9394 | 7.103 | 172.30 |
| 0.65 | U025 | 0.607 | 0.708 | 1.315 | 0.589 | 0.9394 | 3.627 | 139.34 |
| 0.70 | U | 0.327 | 0.390 | 0.717 | 0.310 | 0.9394 | 12.302 | 220.18 |
| 0.70 | F | 0.326 | 0.320 | 0.645 | 0.313 | 0.9394 | 13.678 | 224.86 |
| 0.70 | H | 0.344 | 0.327 | 0.671 | 0.321 | 0.9394 | 12.845 | 228.26 |
| 0.70 | W75 | 0.382 | 0.379 | 0.760 | 0.360 | 0.9394 | 10.776 | 206.42 |
| 0.70 | SLOW | 0.514 | 0.476 | 0.990 | 0.496 | 0.9394 | 8.138 | 194.18 |
| 0.70 | W35 | 0.588 | 0.502 | 1.090 | 0.572 | 0.9394 | 5.652 | 177.52 |
| 0.70 | SLOWER | 0.651 | 0.530 | 1.182 | 0.637 | 0.9394 | 4.132 | 165.16 |
| 0.70 | W15 | 0.723 | 0.559 | 1.282 | 0.710 | 0.9394 | 2.954 | 138.44 |
| 0.70 | W10 | 0.779 | 0.569 | 1.348 | 0.761 | 0.9394 | 2.357 | 122.72 |
| 0.70 | U05 | 0.414 | 0.536 | 0.950 | 0.400 | 0.9394 | 7.030 | 170.40 |
| 0.70 | U025 | 0.553 | 0.673 | 1.226 | 0.538 | 0.9394 | 4.148 | 141.38 |

Modes: U ungated (empathy allocation, drive A = 0.02 weighted by the
world's local disorder, w = 1.0); F phase-locked broadcast (blind
allocation, uniform drive A = 0.02 toward the source's live phase
theta_j, w = 1.0); H hybrid (uniform base A = 0.02, cascade boosts
weighted by the target site's live disorder, linear shape, mean
targeted multiplier 1.5 by construction, w = 1.0); W75 / SLOW / W35 /
SLOWER / W15 / W10 the same hybrid with the world's own dynamics
slowed by world_step w = 0.75 / 0.5 / 0.35 / 0.25 / 0.15 / 0.10
(intrinsic drift ×w, drive at full per-tick strength, noise
sigma_w * sqrt(w * DT)); U05 / U025 the ungated arm with w = 0.5 /
0.25 (controls: does slowing help the ungated arm too?). L =
source–world phase lock, mean cos(theta_j − phi_j) over the measure
window. D_src is 0.9394 in every cell: no arm touches the source.

## Claims

- **W1 — PASS.** Best-w hybrid (W10) minus ungated on P at sigma_w
  0.50: 0.880 − 0.584 = +0.296 unrounded (+0.296101, bar >= +0.05).
  The P gain is four times H's +0.069 and twice SLOW's +0.146.
  Per-seed W10 − U on P at 0.50: +0.271, +0.386, +0.342, +0.339,
  +0.346, +0.155, +0.233, +0.290, +0.228, +0.370 — 10/10 positive.
  Per-seed W10 P at 0.50: 0.906, 0.880, 0.858, 0.890, 0.847, 0.880,
  0.851, 0.898, 0.892, 0.896 (10/10 >= 0.60, against H 7/10 and
  ungated 5/10) — the tightest spread in the arc (0.847–0.906).
  Seed 42, the lowest-D* seed (0.899), is at 0.858 under W10,
  against 0.516 ungated, 0.695 under SLOWER and 0.527 under SLOW:
  the slowest world lifts the weakest seed the most. See Reading.
- **W2 — PASS.** Best-w hybrid (W10) minus ungated on P+W at
  sigma_w 0.50: 1.484 − 1.345 = +0.138 unrounded (+0.138127, bar
  >= +0.03). The sum fix holds — and grows: the best-w sum gap
  over ungated per sigma_w is −0.024 at 0.20, +0.056 at 0.40,
  +0.091 at 0.45, +0.138 at 0.50, +0.210 at 0.55, +0.439 at 0.60,
  +0.581 at 0.65, +0.632 at 0.70. The only negative cell is at
  0.20, where W10's W loss (−0.238) outweighs its P gain (+0.214).
  See Reading.
- **W3 — FAIL, by 0.001.** Best-w hybrid (W10) P+W at sigma_w 0.50
  minus frozen SLOWER's 1.454623560175344: 1.484 − 1.455 = +0.029
  unrounded (+0.028932, bar >= +0.03). The tuning beats the coarse
  pick by 0.029 — one thousandth short of the bar, which is not
  moved. The sum curve at 0.50 across w is 1.349 (H, w = 1.0),
  1.377 (W75), 1.407 (SLOW), 1.434 (W35), 1.455 (SLOWER), 1.477
  (W15), 1.484 (W10): the steps are +0.028, +0.030, +0.027,
  +0.020, +0.023, +0.006 — the last step buys only 0.006, so the
  curve is flattening hard as it approaches the boundary, and the
  +0.03 bar sits just past what the sweep reaches. See Reading.
- **W4 — PASS.** Best-w hybrid (W10) P at sigma_w 0.50: 0.880
  (bar >= 0.65, margin +0.230). W10's P is above the 0.65 band at
  every grid point (0.954, 0.912, 0.897, 0.880, 0.860, 0.838,
  0.809, 0.779) — including 0.779 at the hottest grid point, still
  above 0.60 there.
- **W5 — PASS.** Cliff (P crosses 0.60 downward, interpolated):
  ungated 0.478 (bracket 0.45–0.50), W10 0.700 (edge — see below).
  Difference W10 − U = 0.700 − 0.478 = +0.222 unrounded
  (+0.221880, bar >= +0.05). The W10 cliff value is the GRID EDGE
  under the frozen edge rule: W10's P never crosses 0.60 within
  the grid (0.779 at 0.70, still above 0.60), so the rule returns
  grid[-1] = 0.70 — conservative, the true cliff is at or beyond
  0.70 and the grid would need to extend to find it. The cliff
  moves right monotonically with slowing for every tuned arm: H
  0.550, W75 0.589 (bracket 0.55–0.60), SLOW 0.641 (0.60–0.65),
  W35 0.692 (0.65–0.70), SLOWER/W15/W10 0.700 (edge). The ungated
  controls move the same way: U05 0.566 (0.55–0.60), U025 0.657
  (0.65–0.70) — U025's cliff alone beats H's 0.550.
- **W6 — FAIL.** The optimum w at 0.50 is NOT interior: the
  best-w arm IS w = 0.10, so the first leg is
  (P+W)[W10] − (P+W)[W10] = +0.000 (bar >= +0.02) while the
  second leg is (P+W)[W10] − (P+W)[W75] = +0.107. The sum rises
  monotonically as w falls at the main condition — H 1.349, W75
  1.377, SLOW 1.407, W35 1.434, SLOWER 1.455, W15 1.477, W10
  1.484 — and the smallest w wins everywhere at 0.50 and above
  (best w per sigma_w: 0.20 → W75, 0.40 → W35, 0.45 → W10/W15
  tie to 0.0003, 0.50 → W10, 0.55 → W10, 0.60 → W10, 0.65 →
  W10, 0.70 → W10). The tuning does not find a turn inside the
  sweep; it finds a boundary. The flattening last step (+0.006)
  says the turn may be just past the boundary, but the sweep
  does not show it. See Reading.

## Reading: the sum rises to the boundary and flattens there; slowing is a world lever, not a hybrid lever (W1–W6)

**The w curve is monotone and flattening, not turning (W3, W6).**
At 0.50 the sum rises at every step down in w — +0.028, +0.030,
+0.027, +0.020, +0.023, +0.006 — and the P steps do the same:
+0.041, +0.037, +0.044, +0.036, +0.047, +0.023. The last step
(0.15 → 0.10) buys only +0.006 of sum and +0.023 of P, roughly a
third of the earlier steps, while the W cost per step stays
steady (−0.013, −0.007, −0.016, −0.015, −0.025, −0.017): the
flattening is a P flattening, not a W acceleration. The curve is
running out of P to buy, not running into W to pay. That is why
W3 misses by 0.001 and W6 fails outright: the sweep ends where
the curve is flattening, and the +0.03 bar over SLOWER sits just
past the boundary. One more step (w = 0.05) would settle whether
the sum turns or asymptotes — the prereg's decision rule says
extend first, and the flattening says the extension is cheap: if
the step size keeps halving, w = 0.05 buys ~+0.003 and the
asymptote is ~1.487, still short of W3's bar; if it does not turn
by 0.05, the tuned w is effectively the boundary itself.

**The optimum is heat-dependent, exactly as v0.12.0 predicted
(diagnostic).** Best w by sum: W75 at 0.20 (1.667, beating SLOW
1.655 by +0.012), W35 at 0.40 (1.532, beating SLOWER 1.531 by
+0.001 — a flat top across 0.25–0.35 there), W10/W15 tied at 0.45
(1.503 vs 1.503, W10 first by +0.0003), W10 from 0.50 up. At low
heat the slowest world loses the sum: W10 − U on P+W is −0.024
at 0.20, its only negative cell, because the W loss (−0.238)
outweighs the P gain (+0.214); at 0.40 and above the P gain
dominates and the smallest w wins by growing margins (+0.056 at
0.40, +0.138 at 0.50, +0.632 at 0.70). The tuning must therefore
be judged against sigma_w, as the prereg required — a single
"best w" is a main-condition artifact, and the honest summary is
a curve: w* ≈ 0.75 at 0.20, ≈ 0.35 at 0.40, ≤ 0.10 at 0.50 and
above.

**Slowing helps the ungated arm too — most of the sum gain is a
world effect, not a hybrid effect (diagnostic, and the finding
that matters most).** The U-at-w controls separate the two: at
0.50, slowing the ungated arm alone buys +0.070 of sum at w =
0.5 (U05 1.416 vs U 1.345) and +0.115 at w = 0.25 (U025 1.461),
against the hybrid's +0.062 (SLOW) and +0.109 (SLOWER) over the
same ungated baseline. At matched w the hybrid's sum edge over
ungated is ZERO or negative: SLOW − U05 = −0.009 and SLOWER −
U025 = −0.006 at 0.50, and across the grid the matched-w hybrid
edge on the sum is −0.052 to +0.052, negative at 0.50, 0.55, 0.60
and 0.65 for SLOWER−U025. The hybrid still wins P at matched w
(SLOWER − U025 on P at 0.50 is +0.105, 10/10 seeds positive for
W10 − U025 on P, +0.122 to +0.272) but it loses W by more
(SLOWER − U025 on W at 0.50 is −0.111). The sum win of W10 over
U (+0.138) decomposes as +0.115 from slowing the world alone
(U025 − U) and only +0.023 from the hybrid at the slower w
(W10 − U025, at unmatched w). At 0.70 the decomposition is
starker: slowing the ungated arm alone buys +0.509 of sum (U025
1.226 vs U 0.717) — more than any hybrid arm's total gain over
ungated at any grid point — while the hybrid at matched w loses
the sum (SLOWER − U025 = −0.044). The w lever belongs to the
world: a slow world follows ANY drive better, including the
empathy drive the hybrid was built to beat. The hybrid's
allocation advantage, which was +0.004 on the sum at w = 1.0,
does not survive slowing — it is a w = 1.0 effect. This reframes
the arc's biggest lever: the sum fix of v0.12.0 was never
primarily about the hybrid; it was about the world.

**The lock still carries the gain, and W75 is the odd one out
(diagnostic).** The lock gap at 0.50 rises monotonically as w
falls: H +0.066, W75 +0.116, SLOW +0.147, W35 +0.192, SLOWER
+0.230, W15 +0.281, W10 +0.306 — the largest lock gap in the arc
— and per grid point the W10 lock gap peaks at 0.65 (+0.458).
The per-seed lock-gain / P-gain correlation at 0.50 stays
0.93–0.95 for SLOW, W35, SLOWER, W15 and W10 (10/10 dL and 10/10
dP positive for every tuned arm), but drops to r = 0.7411 for
W75 — the only tuned arm below 0.90. At w = 0.75 the lock and P
do not yet move together seed by seed; from w = 0.5 down they
do. The lock is the mechanism, and it engages fully only once
the world is slow enough.

**The cascades are nearly gone at w = 0.10, and the rate falls
with w at every grid point (diagnostic).** W10's chain mean at
0.50 is 1.868 (H 14.199, SLOWER 2.941) and its rate is 97.80
(H 236.76) — fewer eurekae than the ungated arm at w = 1.0
(203.22). The chains shorten monotonically with slowing at
every sigma_w (W10: 1.717 at 0.20 rising only to 2.357 at 0.70,
against H's 6.165 to 12.845), and the rate falls monotonically
too (W10: 35.16 at 0.20 to 122.72 at 0.70, against H's 149.16
to 228.26). The v0.12.0 reading stands and strengthens: the
world sits close to psi and stays above threshold instead of
crossing it, so it fires fewer eurekae and builds shorter
chains while scoring a higher P. The cascades are not the
mechanism at any w; the lock is.

**The normalization check passes (diagnostic).** The mean
targeted multiplier is exactly 1.500000 for H and every tuned-w
arm at 0.50, and the realized q ranges narrow with slowing: H
[0.000, 11.866], W75 [0.000, 11.124], SLOW [0.000, 10.265],
W35 [0.000, 9.622], SLOWER [0.000, 8.770], W15 [0.000, 8.774],
W10 [0.000, 8.891]. The world sits closer to psi when slowed,
so its disorder shape is flatter and the boost weights have less
to redistribute — consistent with the redistribution story. Gate
15 proves the code path is H with only the world step changed.
The failures of W3 and W6 are in the sweep's reach, not in the
implementation.

## Decision rule: W3 fails but W2 passes — extend below 0.10 first, then combine

W3 failed (+0.029 < +0.03) while W2 passed (+0.138 >= +0.03), so
the prereg's decision rule sends the arc to the combination
anyway — but W6 ALSO failed with the smallest w winning
everywhere, and the prereg's rule for that case is explicit: the
arc must first extend the sweep below 0.10 before combining,
because the tuned w is not yet found. The next candidate, named
here and NOT built here: **EXTEND w BELOW 0.10 — w = 0.05 (and
0.075 if the step size warrants it) — to find whether the sum
turns or asymptotes.** The flattening last step (+0.006) says
the extension is likely to find the asymptote, not a new
cliff-edge gain, and the heat-dependent optimum says the
extension should be judged at the main condition and above,
where the smallest w wins. After the extension, the candidate
is the combination the prereg named: **the tuned w with the
steepest boost shape (H3 cubic boosts at the tuned w).** One
caveat the U-at-w controls add to the combination: at matched w
the hybrid's sum edge over ungated is ~0, so the combination's
expected sum gain over the tuned-w hybrid alone is small — the
shape bought +0.022 at w = 1.0 and may buy less at w = 0.10,
where the boost weights have less to redistribute (q range
[0.000, 8.891] vs [0.000, 11.866]). The combination is still
the next candidate after the extension, but its bar should be
judged against the tuned-w hybrid, not against ungated.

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
  (0.847–0.906 at 0.50) — while missing the tuning bar by 0.001
  (W3, +0.029) and finding no interior optimum (W6, best-w is
  the boundary w = 0.10).
- The arc's levers now have a clear ranking by what they do to the
  sum at the main condition: the tuned world +0.138 (W10) and
  +0.132 (W15), the slower world +0.062 (SLOW) and +0.109
  (SLOWER), the steeper shape +0.022 (H2) and +0.025 (H3), the
  hybrid +0.004, the uniform drive −0.064, the smaller drive
  −0.039 (H15), the gates negative throughout, the weights zero.
  Only slowing the world clears the +0.03 bar — and the tuning
  clears it four times over at w = 0.10.
- The lock L is a real mechanism, not a label: per-seed ΔL and ΔP
  correlate at r = 0.92–0.95 for H, H2, H3, SLOW, W35, SLOWER,
  W15 and W10 alike, and the correlation rises as the lever
  strengthens (0.9469 for SLOW, the highest yet) — except W75 at
  0.7411, where the lock has not yet engaged seed by seed. When a
  lever shades the lock, P follows, seed by seed; when it
  strengthens the lock, P follows upward.
- The cliff is no longer where levers die: the shape helped most
  where hottest, and slowing the world helps most where hottest by
  a far larger margin — W10's sum advantage over ungated is
  +0.138 at 0.50 and +0.632 at 0.70. Any future mechanism that
  assumes the cliff is where levers die must reckon with two
  levers that live there, and the second one lives there hardest.
- The deepest reframing in this version is not about w: it is
  about what w acts on. The U-at-w controls show that slowing
  the world alone — with the empathy drive the hybrid was built
  to beat — buys +0.115 of sum at 0.50 and +0.509 at 0.70, and
  that at matched w the hybrid's sum edge over ungated is zero
  or negative. The arc's biggest lever is a property of the
  world, not of the drive. The hybrid's allocation advantage was
  a w = 1.0 effect. Any future lever that claims to improve the
  projection must now be tested at matched w, not only at w =
  1.0 — otherwise it may be measuring the world's speed, not
  its own effect.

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
