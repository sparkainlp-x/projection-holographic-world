# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Results — Slowing the world: projection-holographic-world, v0.12.0

Measured 2026-12-08 (~21:58 EST). Run time ~2m50 s, exit 0. Tests 84/84
pass on Python 3.12 and 3.11. All fourteen regression gates passed first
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
values (gate 14, NEW: both SLOW and SLOWER code paths, 10-seed mean
and seed-7 at 0.50), arm V reproduces the frozen v0.4.0 gated
seed-7 P/W at 0.50 (P = 0.563402, W = 0.614590), the
pooled-threshold run reproduces the frozen v0.5.0 Arm B values
(10-seed mean P = 0.522016 / W = 0.717419 and seed-7 P = 0.605443 /
W = 0.650172 at 0.50), and the ungated arm reproduces the frozen
v0.4.0 ungated values (seed 7 at 0.20; 10-seed mean P 0.583621 /
W 0.761808 at 0.50) while the re-measured F arm reproduces the frozen
v0.8.0 Arm F 10-seed mean at 0.50 (gate 6c). 542 runs. Targets D*
from the frozen v0.1.0 Phase 1 reference (never re-measured).

**Score: 5/6 claims PASS. Slowing the world fixes the sum — the first
joint-order pass since v0.3.0 — and the advantage grows with heat.**

## Main condition (source sigma 0.20, spooky+blend, cascades ON, drive A = 0.02, gamma 0, 10-seed means)

| sigma_w | mode | P | W | P+W | L | D_src | chain mean | rate/100t |
|---|---|---|---|---|---|---|---|---|
| 0.20 | U | 0.740 | 0.862 | 1.601 | 0.722 | 0.9394 | 4.466 | 98.12 |
| 0.20 | F | 0.835 | 0.839 | 1.674 | 0.803 | 0.9394 | 6.304 | 158.66 |
| 0.20 | H | 0.821 | 0.844 | 1.666 | 0.792 | 0.9394 | 6.165 | 149.16 |
| 0.20 | SLOW | 0.896 | 0.759 | 1.655 | 0.874 | 0.9394 | 3.323 | 108.00 |
| 0.20 | SLOWER | 0.934 | 0.685 | 1.618 | 0.917 | 0.9394 | 2.218 | 68.82 |
| 0.40 | U | 0.652 | 0.812 | 1.464 | 0.628 | 0.9394 | 7.344 | 175.96 |
| 0.40 | F | 0.756 | 0.742 | 1.498 | 0.725 | 0.9394 | 9.577 | 224.32 |
| 0.40 | H | 0.727 | 0.770 | 1.497 | 0.698 | 0.9394 | 9.056 | 211.70 |
| 0.40 | SLOW | 0.812 | 0.717 | 1.529 | 0.789 | 0.9394 | 4.056 | 170.16 |
| 0.40 | SLOWER | 0.869 | 0.661 | 1.531 | 0.851 | 0.9394 | 2.669 | 127.06 |
| 0.45 | U | 0.621 | 0.791 | 1.412 | 0.596 | 0.9394 | 9.943 | 191.44 |
| 0.45 | F | 0.705 | 0.683 | 1.388 | 0.671 | 0.9394 | 11.713 | 230.34 |
| 0.45 | H | 0.695 | 0.741 | 1.435 | 0.665 | 0.9394 | 11.601 | 225.86 |
| 0.45 | SLOW | 0.783 | 0.701 | 1.484 | 0.759 | 0.9394 | 4.646 | 181.06 |
| 0.45 | SLOWER | 0.846 | 0.654 | 1.500 | 0.827 | 0.9394 | 2.695 | 137.52 |
| 0.50 | U | 0.584 | 0.762 | 1.345 | 0.559 | 0.9394 | 10.952 | 203.22 |
| 0.50 | F | 0.659 | 0.623 | 1.282 | 0.636 | 0.9394 | 13.367 | 239.26 |
| 0.50 | H | 0.652 | 0.697 | 1.349 | 0.625 | 0.9394 | 14.199 | 236.76 |
| 0.50 | SLOW | 0.730 | 0.677 | 1.407 | 0.706 | 0.9394 | 5.748 | 187.22 |
| 0.50 | SLOWER | 0.809 | 0.645 | 1.455 | 0.789 | 0.9394 | 2.941 | 146.34 |
| 0.55 | U | 0.530 | 0.721 | 1.251 | 0.506 | 0.9394 | 12.033 | 208.74 |
| 0.55 | F | 0.599 | 0.571 | 1.169 | 0.578 | 0.9394 | 15.310 | 245.74 |
| 0.55 | H | 0.600 | 0.642 | 1.242 | 0.579 | 0.9394 | 14.353 | 242.86 |
| 0.55 | SLOW | 0.684 | 0.636 | 1.320 | 0.666 | 0.9394 | 6.033 | 191.00 |
| 0.55 | SLOWER | 0.787 | 0.633 | 1.420 | 0.767 | 0.9394 | 3.305 | 155.92 |
| 0.60 | U | 0.403 | 0.593 | 0.995 | 0.381 | 0.9394 | 11.682 | 197.82 |
| 0.60 | F | 0.508 | 0.512 | 1.020 | 0.481 | 0.9394 | 15.708 | 240.86 |
| 0.60 | H | 0.497 | 0.525 | 1.023 | 0.470 | 0.9394 | 15.294 | 238.08 |
| 0.60 | SLOW | 0.658 | 0.618 | 1.277 | 0.638 | 0.9394 | 7.580 | 201.14 |
| 0.60 | SLOWER | 0.741 | 0.606 | 1.347 | 0.726 | 0.9394 | 3.729 | 162.42 |
| 0.65 | U | 0.355 | 0.463 | 0.818 | 0.334 | 0.9394 | 12.807 | 209.06 |
| 0.65 | F | 0.410 | 0.413 | 0.823 | 0.389 | 0.9394 | 14.868 | 229.70 |
| 0.65 | H | 0.406 | 0.429 | 0.835 | 0.381 | 0.9394 | 15.758 | 233.76 |
| 0.65 | SLOW | 0.588 | 0.542 | 1.130 | 0.568 | 0.9394 | 8.159 | 198.78 |
| 0.65 | SLOWER | 0.699 | 0.564 | 1.263 | 0.684 | 0.9394 | 4.051 | 164.32 |
| 0.70 | U | 0.327 | 0.390 | 0.717 | 0.310 | 0.9394 | 12.302 | 220.18 |
| 0.70 | F | 0.326 | 0.320 | 0.645 | 0.313 | 0.9394 | 13.678 | 224.86 |
| 0.70 | H | 0.344 | 0.327 | 0.671 | 0.321 | 0.9394 | 12.845 | 228.26 |
| 0.70 | SLOW | 0.514 | 0.476 | 0.990 | 0.496 | 0.9394 | 8.138 | 194.18 |
| 0.70 | SLOWER | 0.651 | 0.530 | 1.182 | 0.637 | 0.9394 | 4.132 | 165.16 |

Modes: U ungated (empathy allocation, drive A = 0.02 weighted by the
world's local disorder); F phase-locked broadcast (blind allocation,
uniform drive A = 0.02 toward the source's live phase theta_j); H
hybrid (uniform base A = 0.02, cascade boosts weighted by the target
site's live disorder, linear shape, mean targeted multiplier 1.5 by
construction); SLOW the same hybrid with the world's own dynamics
slowed by world_step w = 0.5 (intrinsic drift ×0.5, drive at full
per-tick strength, noise sigma_w * sqrt(0.5 * DT)); SLOWER the same
with w = 0.25. L = source–world phase lock, mean cos(theta_j −
phi_j) over the measure window. D_src is 0.9394 in every cell: no arm
touches the source.

## Claims

- **V1 — PASS.** SLOW minus ungated on P at sigma_w 0.50: 0.730 −
  0.584 = +0.146 unrounded (+0.146179, bar >= +0.05). The P gain
  more than doubles H's +0.069. Per-seed SLOW − U on P at 0.50:
  +0.142, +0.211, +0.011, +0.187, +0.167, +0.096, +0.131, +0.170,
  +0.126, +0.222 — 10/10 positive. The smallest gain is on seed 42
  (+0.011), the lowest-D* seed (0.899), which SLOW barely lifts
  (0.516 → 0.527, the only SLOW seed below 0.60 at 0.50); SLOWER
  lifts it to 0.695 (+0.178) and is 10/10 >= 0.60. Per-seed SLOW P
  at 0.50: 0.777, 0.705, 0.527, 0.738, 0.667, 0.820, 0.749, 0.778,
  0.790, 0.748 (9/10 >= 0.60, against H 7/10 and ungated 5/10).
  See Reading.
- **V2 — PASS.** SLOW minus ungated on P+W at sigma_w 0.50: 1.407 −
  1.345 = +0.062 unrounded (+0.061752, bar >= +0.03). The sum fix
  — the first joint-order bar to pass since v0.3.0's H1, after
  v0.8.0 (−0.064), v0.9.0 (+0.004), v0.10.0 (−0.039) and v0.11.0
  (+0.022) all missed it. SLOWER does better still: 1.455 vs 1.345
  = +0.109, the best joint order the arc has measured at the main
  condition (previous best H3 1.370). The SLOW − U P+W gap per
  sigma_w: +0.054 at 0.20, +0.064 at 0.40, +0.072 at 0.45, +0.062
  at 0.50, +0.069 at 0.55, +0.281 at 0.60, +0.312 at 0.65, +0.274
  at 0.70 — positive at every grid point, and roughly four times
  larger above the cliff than below it. See Reading.
- **V3 — FAIL.** SLOW W minus frozen H W at sigma_w 0.50: 0.677 −
  0.697 = −0.020 unrounded (−0.019599, bar >= +0.05). The slower
  world costs W against H, it does not save it. Per-seed SLOW − H
  on W at 0.50: +0.018, −0.011, −0.087, −0.013, −0.006, −0.036,
  −0.035, −0.035, −0.019, +0.028 — 2 positive, 8 negative: the W
  loss is broad-based, not a starvation. SLOWER − H on W at 0.50
  is −0.052 (9/10 negative). The prereg's steady-state analysis
  predicted exactly this (P up, W down) and the spell-retention
  reasoning behind V3 was wrong — but V2 passes anyway, because
  the P gain (+0.146) is ~7× the W loss against H (−0.020): the
  trade is lopsided in P's favour, unlike F's (+0.075 P for
  −0.139 W). See Reading.
- **V4 — PASS.** Best slower-world P at sigma_w 0.50:
  max(0.730, 0.809) = 0.809 (SLOWER, margin +0.159 over the 0.65
  bar). SLOW alone clears it by +0.080. The band Q3 opened (F
  0.659, H 0.652) is not just held — SLOWER's P at 0.70 is 0.651,
  still above 0.60 at the hottest grid point.
- **V5 — PASS.** Cliff (P crosses 0.60 downward, interpolated):
  ungated 0.478 (bracket 0.45–0.50), SLOW 0.641 (bracket 0.60–
  0.65), SLOWER 0.700 (edge — see below). Difference SLOWER − U =
  0.700 − 0.478 = +0.222 unrounded (+0.221880, bar >= +0.05).
  SLOW alone moves it +0.163. The SLOWER cliff value is the GRID
  EDGE under the frozen edge rule: SLOWER's P never crosses 0.60
  within the grid (0.651 at 0.70, still above 0.60), so the rule
  returns grid[-1] = 0.70 — conservative, the true cliff is at or
  beyond 0.70 and the grid would need to extend to find it. The
  bar passes by a wide margin on either arm's value.
- **V6 — PASS.** SLOW eureka rate at sigma_w 0.50: 187.22 per 100
  ticks, against the bar 0.9 × 236.76 = 213.08 — a 20.9% fall
  against frozen H. SLOWER's rate is 146.34 (−38.2%). The rate
  falls at every grid point (SLOW − F: −50.66 at 0.20, −52.04 at
  0.50, −30.68 at 0.70; SLOWER − F: −89.84, −92.92, −59.70). But
  the "longer, cleaner chains" half of the mechanism reading is
  WRONG: the chains SHORTEN drastically — at 0.50, H 14.199 →
  SLOW 5.748 → SLOWER 2.941 — so the P gain does not come from
  longer chains. It comes from the world sitting closer to psi
  (the lock, see below) with fewer eureka events: the world stays
  above threshold instead of crossing it. The rate bar passes; the
  mechanism sentence behind it does not. See Reading.

## Reading: the sum fix is real, it grows with heat, and the P gain swamps the W cost — but the mechanism is lock, not chains (V1–V6)

**The advantage grows with heat, the opposite of every previous
lever (V2, V5).** SLOW − U on P: +0.157 at 0.20, +0.160 at 0.40,
+0.162 at 0.45, +0.146 at 0.50, +0.154 at 0.55, +0.256 at 0.60,
+0.233 at 0.65, +0.188 at 0.70. SLOWER − U on P: +0.194, +0.217,
+0.225, +0.226, +0.257, +0.339, +0.344, +0.324 — the P gain is
largest above the cliff, where every earlier lever died (the gates
lost most at high heat, the amplitude's W-vs-A slope flipped at
the cliff, the shape was weakest at 0.50–0.55). The W loss against
ungated SHRINKS with heat and turns into a W GAIN above the cliff:
SLOW − U on W is −0.103 at 0.20, −0.095 at 0.40, −0.090 at 0.45,
−0.084 at 0.50, −0.085 at 0.55, then +0.025 at 0.60, +0.079 at
0.65, +0.086 at 0.70; SLOWER − U on W is −0.177, −0.151, −0.137,
−0.116, −0.088, +0.013, +0.102, +0.141. Against H the same sign
flip holds: SLOW − H on W is −0.086 at 0.20, −0.053 at 0.40,
−0.040 at 0.45, −0.020 at 0.50, −0.006 at 0.55, +0.093 at 0.60,
+0.113 at 0.65, +0.149 at 0.70. At the main condition the slower
world still pays W (V3 fails); above the cliff it is paid back
with interest. The shape showed the same sign (helps most where
hottest) at a fraction of the size (H2 − H on W +0.054 at 0.70);
slowing the world shows it at +0.149 against H and +0.086 against
ungated, with a P gain alongside it.

**V3's failure and V2's pass are both true, and the prereg said so
in advance (V2, V3).** The prereg's steady-state analysis
predicted P up and W down, and flagged the tension with V3's
reasoning explicitly: V3 was the claim that spell-retention beats
the steady-state trade. It does not — W falls against H at the
main condition (−0.020 for SLOW, −0.052 for SLOWER). But the
trade is lopsided: SLOW buys +0.146 P for −0.020 W against H (and
+0.146 P for −0.084 W against ungated), where F bought +0.075 P
for −0.139 W against ungated. The drive-dominance raises P far
more than it costs W, so the sum rises even though W falls. The
mechanism behind V3 was wrong; the lever works for a different
reason than the one V3 named. That distinction is the finding:
slowing the world is not a W-saving lever at the main condition,
it is a P lever so strong it swamps its own W cost.

**The lock carries the gain, strongest yet (diagnostic).** The
lock gap at 0.50: H +0.066, SLOW +0.147, SLOWER +0.230 — the lock
rises monotonically as w falls, at every grid point (SLOWER − U
on L: +0.194 at 0.20, +0.223 at 0.40, +0.231 at 0.45, +0.230 at
0.50, +0.261 at 0.55, +0.346 at 0.60, +0.350 at 0.65, +0.327 at
0.70). The per-seed lock-gain / P-gain correlation at 0.50 is
r = 0.9469 for SLOW and r = 0.9354 for SLOWER — the highest in
the arc (H 0.9185, H2 0.9236) — with 10/10 dL and 10/10 dP
positive for both. When the world is slowed, it locks to the
source harder, seed by seed, and P follows the lock. The lock is
still the mechanism that carries the P gain; slowing the world
is the strongest lock lever the arc has found.

**The rate falls, the chains shorten, and the P gain is not a
chain effect (V6).** The eureka rate at 0.50 falls from H's
236.76 to SLOW's 187.22 (−20.9%) and SLOWER's 146.34 (−38.2%),
and the chain mean collapses from H's 14.199 to 5.748 and 2.941.
The slow world's chains are short at every grid point (SLOW
3.323 at 0.20 rising to 8.159 at 0.65; SLOWER 2.218 to 4.132),
while H's peak mid-grid (14.199 at 0.50). A world that sits
close to psi crosses the 0.9 threshold rarely — it stays above
it — so it fires fewer eurekae and builds shorter chains, and
still scores a higher P. The prereg's V6 sentence ("longer,
cleaner chains") is falsified by the chain column even as the
rate bar passes. The P gain is a lock effect, not a cascade
effect: the cascades get quieter while P rises. This also
reconciles with v0.9.0's S6 (the rate is not the W lever) and
v0.11.0's shape finding (the rate moves both ways while W moves
one way): the count is not the mechanism in any version; the
lock is.

**The w curve is still rising at w = 0.25 on P and the sum, but
not everywhere (diagnostic for the tuning).** SLOWER beats SLOW
on P at every grid point (+0.079 at 0.50) and on P+W at every
grid point except 0.20, where SLOW's sum (1.655) beats SLOWER's
(1.618): at low heat SLOWER's deeper W loss (−0.177 vs ungated)
outweighs its P gain, while at 0.40 and above SLOWER wins the
sum by growing margins (+0.002 at 0.40, +0.047 at 0.50, +0.100
at 0.55, +0.070 at 0.60, +0.133 at 0.65, +0.192 at 0.70). The
optimum w is heat-dependent: w = 0.5 at low heat, w <= 0.25 at
the main condition and above. The tuning must therefore sweep w
against sigma_w, not at the main condition alone. SLOWER also
costs more W than SLOW against H at every grid point below 0.55
(−0.052 vs −0.020 at 0.50), so the w curve trades W for P
monotonically — the sum is what decides, and the sum still
rises at w = 0.25.

**The normalization check passes (diagnostic).** The mean
targeted multiplier is exactly 1.500000 for H, SLOW and SLOWER
at 0.50, and the realized q ranges NARROW with slowing: H
[0.000, 11.866], SLOW [0.000, 10.265], SLOWER [0.000, 8.770].
The world sits closer to psi when slowed, so its disorder shape
is flatter and the boost weights have less to redistribute —
consistent with the redistribution story: the boost shape does
less work when the world is already ordered. Gate 14 proves the
code path is H with only the world step changed. The failure of
V3 is in the idea's reach, not in the implementation.

## Decision rule: the first branch fires — slowing the world fixes the sum

V2 passed (+0.062 >= +0.03), so the prereg's decision rule fires
the first branch: **slowing the world fixes the sum, and the arc
moves to tuning w.** The next candidate, named here and NOT built
here: **TUNE w — find the optimum.** Finer w between 0.25 and 1.0
(0.75, 0.5, 0.35, 0.25) and below 0.25 (0.15, 0.10), judged by the
same bars (V1–V6 with the slower-world arm replaced by the tuned
arm), swept against sigma_w and not at the main condition alone —
because the optimum is heat-dependent (w = 0.5 wins the sum at
0.20, w = 0.25 wins it at 0.40 and above). The U-at-w<1 control
named in the prereg belongs in that tuning: it separates w's
effect on the hybrid drive from w's effect alone. The scoreboard
across versions is now v0.1.0 5/7, v0.2.0 2/6, v0.3.0 5/6, v0.4.0
2/6, v0.5.0 1/6, v0.6.0 1/6, v0.7.0 0/6, v0.8.0 3/6, v0.9.0 4/6,
v0.10.0 0/6, v0.11.0 3/6, v0.12.0 5/6 — the joint-best score in the
arc (with v0.1.0's 5/7 and v0.3.0's 5/6), and the first version to
pass the sum bar since v0.3.0.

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
  edge), while firing fewer eurekae (V6) — and still pays W at the
  main condition (V3, −0.020), the one claim it misses.
- The arc's levers now have a clear ranking by what they do to the
  sum at the main condition: slowing the world +0.062 (SLOW) and
  +0.109 (SLOWER), the steeper shape +0.022 (H2) and +0.025 (H3),
  the hybrid +0.004, the uniform drive −0.064, the smaller drive
  −0.039 (H15), the gates negative throughout, the weights zero.
  Only slowing the world clears the +0.03 bar — and it clears it
  twice over at w = 0.25.
- The lock L is a real mechanism, not a label: per-seed ΔL and ΔP
  correlate at r = 0.92–0.95 for H, H2, H3, SLOW and SLOWER alike,
  and the correlation rises as the lever strengthens (0.9469 for
  SLOW, the highest yet). When a lever shades the lock, P follows,
  seed by seed; when it strengthens the lock, P follows upward.
- The cliff is no longer where levers die: the shape helped most
  where hottest, and slowing the world helps most where hottest by
  a far larger margin — its sum advantage over ungated roughly
  quadruples above the cliff. Any future mechanism that assumes the
  cliff is where levers die must reckon with two levers that live
  there, and the second one lives there hardest.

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
