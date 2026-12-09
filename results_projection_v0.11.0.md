# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Results — A steeper disorder weight on the boosts than the linear empathy shape, at the full A = 0.02: projection-holographic-world, v0.11.0

Measured 2026-12-08 (~20:52 EST). Run time ~3m44 s, exit 0. Tests 79/79
pass on Python 3.12 and 3.11. All thirteen regression gates passed first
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
the frozen v0.9.0 hybrid values (gate 13, NEW: both H2 and H3 code
paths, 10-seed mean and seed-7 at 0.50), arm V reproduces the frozen
v0.4.0 gated seed-7 P/W at 0.50 (P = 0.563402, W = 0.614590), the
pooled-threshold run reproduces the frozen v0.5.0 Arm B values
(10-seed mean P = 0.522016 / W = 0.717419 and seed-7 P = 0.605443 /
W = 0.650172 at 0.50), and the ungated arm reproduces the frozen
v0.4.0 ungated values (seed 7 at 0.20; 10-seed mean P 0.583621 /
W 0.761808 at 0.50) while the re-measured F arm reproduces the frozen
v0.8.0 Arm F 10-seed mean at 0.50 (gate 6c). 522 runs. Targets D*
from the frozen v0.1.0 Phase 1 reference (never re-measured).

**Score: 3/6 claims PASS. The shape buys W at a small P cost — half
the W the bar asked for, and the sum rises but not enough.**

## Main condition (source sigma 0.20, spooky+blend, cascades ON, drive A = 0.02, gamma 0, 10-seed means)

| sigma_w | mode | P | W | P+W | L | D_src | chain mean | rate/100t |
|---|---|---|---|---|---|---|---|---|
| 0.20 | U | 0.740 | 0.862 | 1.601 | 0.722 | 0.9394 | 4.466 | 98.12 |
| 0.20 | F | 0.835 | 0.839 | 1.674 | 0.803 | 0.9394 | 6.304 | 158.66 |
| 0.20 | H | 0.821 | 0.844 | 1.666 | 0.792 | 0.9394 | 6.165 | 149.16 |
| 0.20 | H2 | 0.814 | 0.849 | 1.663 | 0.785 | 0.9394 | 5.856 | 145.62 |
| 0.20 | H3 | 0.810 | 0.852 | 1.662 | 0.782 | 0.9394 | 6.034 | 143.76 |
| 0.40 | U | 0.652 | 0.812 | 1.464 | 0.628 | 0.9394 | 7.344 | 175.96 |
| 0.40 | F | 0.756 | 0.742 | 1.498 | 0.725 | 0.9394 | 9.577 | 224.32 |
| 0.40 | H | 0.727 | 0.770 | 1.497 | 0.698 | 0.9394 | 9.056 | 211.70 |
| 0.40 | H2 | 0.715 | 0.783 | 1.498 | 0.686 | 0.9394 | 8.915 | 206.48 |
| 0.40 | H3 | 0.709 | 0.791 | 1.500 | 0.679 | 0.9394 | 8.854 | 204.66 |
| 0.45 | U | 0.621 | 0.791 | 1.412 | 0.596 | 0.9394 | 9.943 | 191.44 |
| 0.45 | F | 0.705 | 0.683 | 1.388 | 0.671 | 0.9394 | 11.713 | 230.34 |
| 0.45 | H | 0.695 | 0.741 | 1.435 | 0.665 | 0.9394 | 11.601 | 225.86 |
| 0.45 | H2 | 0.681 | 0.758 | 1.439 | 0.652 | 0.9394 | 11.171 | 221.90 |
| 0.45 | H3 | 0.675 | 0.766 | 1.441 | 0.645 | 0.9394 | 10.515 | 218.68 |
| 0.50 | U | 0.584 | 0.762 | 1.345 | 0.559 | 0.9394 | 10.952 | 203.22 |
| 0.50 | F | 0.659 | 0.623 | 1.282 | 0.636 | 0.9394 | 13.367 | 239.26 |
| 0.50 | H | 0.652 | 0.697 | 1.349 | 0.625 | 0.9394 | 14.199 | 236.76 |
| 0.50 | H2 | 0.645 | 0.722 | 1.367 | 0.617 | 0.9394 | 13.520 | 234.90 |
| 0.50 | H3 | 0.638 | 0.732 | 1.370 | 0.610 | 0.9394 | 12.795 | 231.80 |
| 0.55 | U | 0.530 | 0.721 | 1.251 | 0.506 | 0.9394 | 12.033 | 208.74 |
| 0.55 | F | 0.599 | 0.571 | 1.169 | 0.578 | 0.9394 | 15.310 | 245.74 |
| 0.55 | H | 0.600 | 0.642 | 1.242 | 0.579 | 0.9394 | 14.353 | 242.86 |
| 0.55 | H2 | 0.581 | 0.642 | 1.224 | 0.560 | 0.9394 | 13.188 | 235.68 |
| 0.55 | H3 | 0.579 | 0.655 | 1.234 | 0.556 | 0.9394 | 13.499 | 233.96 |
| 0.60 | U | 0.403 | 0.593 | 0.995 | 0.381 | 0.9394 | 11.682 | 197.82 |
| 0.60 | F | 0.508 | 0.512 | 1.020 | 0.481 | 0.9394 | 15.708 | 240.86 |
| 0.60 | H | 0.497 | 0.525 | 1.023 | 0.470 | 0.9394 | 15.294 | 238.08 |
| 0.60 | H2 | 0.488 | 0.560 | 1.048 | 0.457 | 0.9394 | 14.839 | 234.62 |
| 0.60 | H3 | 0.480 | 0.569 | 1.049 | 0.449 | 0.9394 | 14.393 | 229.76 |
| 0.65 | U | 0.355 | 0.463 | 0.818 | 0.334 | 0.9394 | 12.807 | 209.06 |
| 0.65 | F | 0.410 | 0.413 | 0.823 | 0.389 | 0.9394 | 14.868 | 229.70 |
| 0.65 | H | 0.406 | 0.429 | 0.835 | 0.381 | 0.9394 | 15.758 | 233.76 |
| 0.65 | H2 | 0.420 | 0.446 | 0.866 | 0.393 | 0.9394 | 15.320 | 237.10 |
| 0.65 | H3 | 0.419 | 0.447 | 0.867 | 0.393 | 0.9394 | 15.288 | 235.66 |
| 0.70 | U | 0.327 | 0.390 | 0.717 | 0.310 | 0.9394 | 12.302 | 220.18 |
| 0.70 | F | 0.326 | 0.320 | 0.645 | 0.313 | 0.9394 | 13.678 | 224.86 |
| 0.70 | H | 0.344 | 0.327 | 0.671 | 0.321 | 0.9394 | 12.845 | 228.26 |
| 0.70 | H2 | 0.367 | 0.382 | 0.749 | 0.350 | 0.9394 | 14.417 | 236.48 |
| 0.70 | H3 | 0.353 | 0.387 | 0.739 | 0.332 | 0.9394 | 14.241 | 234.32 |

Modes: U ungated (empathy allocation, drive A = 0.02 weighted by the
world's local disorder); F phase-locked broadcast (blind allocation,
uniform drive A = 0.02 toward the source's live phase theta_j); H
hybrid (uniform base A = 0.02, cascade boosts weighted by the target
site's live disorder, linear shape, mean targeted multiplier 1.5 by
construction); H2 the same hybrid with a QUADRATIC disorder weight
(q ∝ d²); H3 the same hybrid with a CUBIC disorder weight (q ∝ d³).
L = source–world phase lock, mean cos(theta_j − phi_j) over the
measure window. D_src is 0.9394 in every cell: no arm touches the
source.

## Claims

- **U1 — PASS.** H2 minus ungated on P at sigma_w 0.50: 0.645 −
  0.584 = +0.061 unrounded (+0.061142, bar >= +0.05). The P gain
  survives the steeper shape. Per-seed H2 − U on P at 0.50: +0.048,
  +0.064, +0.082, +0.060, +0.039, +0.056, +0.058, +0.066, +0.064,
  +0.074 — 10/10 positive, the same clean record as H (10/10) and F
  (10/10 at 0.50 in v0.8.0). Per-seed H2 P at 0.50: 0.683, 0.558,
  0.599, 0.611, 0.540, 0.780, 0.676, 0.674, 0.728, 0.600 (6/10 >=
  0.60, against H 7/10 and ungated 5/10). See Reading.
- **U2 — FAIL.** H2 minus ungated on P+W at sigma_w 0.50: 1.367 −
  1.345 = +0.022 unrounded (+0.021568, bar >= +0.03). The sum rises
  but not enough — short by 0.0084. H3 does slightly better on the
  sum (+0.024662) and also fails. The P+W gap H2 − U per sigma_w:
  +0.062 at 0.20, +0.034 at 0.40, +0.027 at 0.45, +0.022 at 0.50,
  −0.028 at 0.55, +0.053 at 0.60, +0.048 at 0.65, +0.032 at 0.70 —
  positive everywhere except 0.55, the one grid point where even H
  loses on the sum (−0.009). The shape fixes the sum everywhere
  except the cliff's near side. See Reading.
- **U3 — FAIL.** H2 W minus frozen H W at sigma_w 0.50: 0.722 −
  0.697 = +0.025 unrounded (+0.025255, bar >= +0.05). The steeper
  shape buys W — half the bar. H3 buys more (+0.034859) and still
  falls short. Per-seed H2 − H on W at 0.50: +0.028, +0.008, +0.018,
  +0.011, +0.005, +0.023, +0.027, +0.023, +0.037, +0.072 — 10/10
  positive: every seed's W rises with the steeper shape, and the
  largest gain is on seed 31 (+0.072), the weakest seed. The W
  recovery is real and universal across seeds; it is just smaller
  than the bar. See Reading.
- **U4 — FAIL, by 0.005.** Best steeper P at sigma_w 0.50:
  max(0.645, 0.638) = 0.645 (bar >= 0.65). H2 misses the band by
  five thousandths; H3 by 0.012. The band Q3 opened (F 0.659, H
  0.652) does not survive the steeper shape — the P cost, though
  small, is exactly the margin the band had. See Reading.
- **U5 — PASS.** Cliff (P crosses 0.60 downward, interpolated):
  ungated 0.478 (bracket 0.45–0.50), H2 0.535 (bracket 0.50–0.55),
  H3 0.532 (bracket 0.50–0.55). Difference H2 − U = 0.535 −
  0.478 = +0.057 unrounded (+0.057071, bar >= +0.05). The cliff
  still moves right by more than the bar — but note H2's cliff
  (0.535) sits LEFT of H's (0.550): the steeper shape gives back
  0.015 of H's +0.072 cliff move. H3 gives back 0.018. The cliff
  survives; the shape does not extend it.
- **U6 — PASS.** |H2 P at 0.50 − frozen H P|: |0.645 − 0.652| =
  0.008 unrounded (0.007599, bar <= 0.01). The steeper shape keeps
  the P win: H2's P is within eight thousandths of H's. Per-seed
  H2 − H on P at 0.50: −0.006, −0.020, −0.015, −0.019, −0.011,
  −0.008, −0.007, −0.017, 0.000, +0.028 — 9/10 negative, one
  positive (seed 31, +0.028, the weakest seed, which also gains the
  most W). The P cost is small and nearly uniform across seeds; it
  is not a starvation. H3's P cost is larger on every seed but one
  (H3 − H on P: −0.008, −0.031, −0.023, −0.029, −0.016, −0.013,
  −0.012, −0.026, −0.000, +0.018). The mechanism falsifier passes:
  the shape is close to a free lunch, but U4 says it is not quite
  one — the P cost is real, and it is exactly the band's margin.

## Reading: the shape trades P for W at ~3:1, with diminishing returns — and it helps most where the world is hottest (U1–U6)

**The exchange rate is measured, and it falls as the shape steepens
(U2, U3, U6).** At 0.50, going H → H2 → H3: P 0.652 → 0.645 → 0.638
(−0.0076, −0.0065) while W 0.697 → 0.722 → 0.732 (+0.0253, +0.0096).
The first step buys W at 3.3 W per P; the second at 1.5 W per P.
The sum follows the same curve: H 1.349, H2 1.367 (+0.018), H3 1.370
(+0.021) — the sum rises with the exponent and then flattens, 0.003
from the second step against 0.018 from the first. The q ranges
tell the same story from the implementation side: at 0.50 the
realized ranges are H [0.000, 11.866], H2 [0.000, 27.666], H3
[0.000, 35.914] — the quadratic more than doubles the top weight,
the cubic adds only a further 30% — and the mean targeted multiplier
is exactly 1.500000 for all three, so the comparison is clean: the
shape, not the budget, does the work. The shape lever is real but
it is a compromise dial with diminishing returns, not the free lunch
U6's pass might suggest: U6 passes because the P cost is small in
absolute terms (0.008), while U4 fails because that same 0.008 is
the whole margin the band had. Both claims are true at once — the
shape costs almost nothing, and almost nothing is what the band was
worth.

**The W recovery is universal across seeds, and the weakest seed
gains most (U3).** H2 − H on W at 0.50 is positive on all 10 seeds,
and the largest gain (+0.072) is on seed 31, the seed F lost and the
seed that collapsed under the smaller drive in v0.10.0. H3 − H on W
is likewise positive on all 10 seeds (+0.008 to +0.076). This is the
opposite shape from v0.5.0's starvation and v0.10.0's collapse: the
shape does not take from the weak to give to the strong; it gives
most to the weak. The mechanism is the one the prereg reasoned: the
steeper weight spares ordered sites harder, and the weak seeds are
the ones whose worlds are most disordered — so they are the ones the
redistribution helps. The W bill is not uniform across seeds, and
the shape pays it where it is largest.

**The shape helps most where the world is hottest (diagnostic).**
At 0.65 and 0.70 the steeper arms beat H on BOTH P and W: at 0.65,
H2 − H is +0.014 on P and +0.017 on W; at 0.70, +0.023 on P and
+0.054 on W — and H2's W at 0.70 (0.382) is nearly ungated's
(0.390) while its P (0.367) beats ungated's (0.327) by +0.040. The
H2 − H P gap per sigma_w: −0.007 at 0.20, −0.012 at 0.40, −0.013
at 0.45, −0.008 at 0.50, −0.019 at 0.55, −0.009 at 0.60, +0.014
at 0.65, +0.023 at 0.70 — negative everywhere below the cliff,
positive above it. The H2 − H W gap is positive at every grid point
(+0.005 to +0.054), largest at 0.70. The shape's benefit grows with
heat, the opposite pattern to the gates (which helped most at low
heat and died at the cliff) and to the amplitude (which the W-vs-A
slope flip killed at the cliff). Where the world is hottest, the
disordered sites are the most disordered, so the steeper weight has
the most to redistribute. The cliff region (0.50–0.55) is where the
shape is weakest on the sum: H2 − U on P+W is +0.022 at 0.50 and
−0.028 at 0.55 — the only negative cell — because the P cost is
largest there relative to the W gain (H2 − H on P −0.019 at 0.55,
the worst cell, against a W gain of only +0.001).

**The lock still carries the gain, and the rate does not explain
W (diagnostic).** The lock gap at 0.50: H +0.066, H2 +0.058,
H3 +0.051 — the lock follows P down slightly with the exponent,
and the per-seed lock-gain / P-gain correlation at 0.50 is
r = 0.9236 for H2 (10/10 dL positive, 10/10 dP positive), against
0.9185 for H and 0.9029 for H3. The lock is still the mechanism
that carries the P gain; the shape does not break it, it shades it.
The eureka rate at 0.50 falls slightly with the exponent (H 236.76,
H2 234.90, H3 231.80 per 100 ticks) and chains shorten (14.199,
13.520, 12.795) — the shape throttles the cascades a little, as
v0.9.0's S6 hoped — but at 0.65 and 0.70 the rates RISE above F
(H2 − F +7.40 and +11.62) while W still rises, so the rate fall
does not explain the W recovery. The W recovery comes from WHERE
the boosts land, not how many there are — the same lesson as S6,
now from the other side: the count moves both ways while W moves
one way.

**The normalization check passes (diagnostic).** The mean targeted
multiplier is exactly 1.500000 for H, H2 and H3 at 0.50, and the
realized q ranges widen with the exponent as designed. Gate 13
proves the code path is H with only the exponent changed. The
failure of U2/U3/U4 is in the idea's reach, not in the
implementation.

## Decision rule: the second branch fires — the shape does not fix the sum either

U2 failed (+0.022 < +0.03) while U1 passed (+0.061 >= +0.05), so
the prereg's decision rule fires the second branch: **the shape
does not fix the sum either, and the arc moves on to a different
mechanism.** The leading next candidate, named here and NOT built
here: **SLOWING THE WORLD (a smaller world dt, so it follows clear
spells instead of averaging them away)** — the v0.7.0 second
candidate, still unbuilt. The shape lever is not dead in the way
gating and weighting were: it buys real W at a small P cost, helps
most where the world is hottest, and gives most to the weakest
seeds — but its returns diminish (3.3:1, then 1.5:1), its sum gain
flattens (+0.018, then +0.003), and at the main condition it lands
0.008 short of the sum bar and 0.005 short of the band. Tuning the
exponent further would chase a flattening curve. The scoreboard
across versions is now v0.1.0 5/7, v0.2.0 2/6, v0.3.0 5/6, v0.4.0
2/6, v0.5.0 1/6, v0.6.0 1/6, v0.7.0 0/6, v0.8.0 3/6, v0.9.0 4/6,
v0.10.0 0/6, v0.11.0 3/6 — and H3 (P+W 1.370) is the best joint
order the arc has measured at the main condition, ahead of H2
(1.367), H (1.349) and ungated (1.345), even though it fails the frozen bar.

## What it means for the arc

- Projection works (v0.1.0), love works (C6), spooky extends the band
  relatively (H1), chains peak at intermediate heat (H6) — and now
  the feed-forward works on P (Q1), breaks the band (Q3) and moves
  the cliff right (Q4), the hybrid keeps the P win (S1), holds the
  band (S4) and the cliff (S5), while recovering 53% of the W bill
  (S3), and the steeper shape keeps the P win (U1), moves the cliff
  (U5) and holds P within 0.008 of the linear hybrid (U6), while
  buying half the W the bar asked (U3) and lifting the joint order
  to the arc's best at the main condition — but the band
  (U4) and the sum bar (U2) both fail by less than 0.01. The arc's
  margins are now thinner than its bars.
- The shape lever's signature is the opposite of the gates': it helps
  most where the world is hottest and gives most to the weakest
  seeds. Any future mechanism that assumes the cliff is where
  levers die must reckon with this one, which lives there.
- The lock L is a real mechanism, not a label: per-seed ΔL and ΔP
  correlate at r = 0.92 for H, H2 and H3 alike — and the correlation
  survives the exponent, which is what makes it diagnostic rather
  than decorative. When the shape shades the lock, P follows, seed
  by seed.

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
sites — not attention or awareness. The lock L is mean cos(theta_j −
phi_j) over the measure window — a geometric phase relation between
two rings, not a measurement of any mind following anything. A eureka
is a threshold crossing (local cos >= 0.9), not a discovery; a chain
is threshold crossings linked within 20 ticks through ring
neighbours, not a chain of insights. "World" is a second ring of
oscillators, not a place. No claim about real minds, brains, or living
organisms. A FAIL is a result about the toy.
