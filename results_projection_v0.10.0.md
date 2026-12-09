# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Results — The smaller uniform drive: projection-holographic-world, v0.10.0

Measured 2026-12-08 (~20:36 EST). Run time ~3m36 s, exit 0. Tests 73/73
pass on Python 3.12 and 3.11. All twelve regression gates passed first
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
P = 0.702842 / W = 0.500284 at 0.50), arm V reproduces the frozen
v0.4.0 gated seed-7 P/W at 0.50 (P = 0.563402, W = 0.614590), the
pooled-threshold run reproduces the frozen v0.5.0 Arm B values
(10-seed mean P = 0.522016 / W = 0.717419 and seed-7 P = 0.605443 /
W = 0.650172 at 0.50), the ungated arm reproduces the frozen v0.4.0
ungated values (seed 7 at 0.20; 10-seed mean P 0.583621 /
W 0.761808 at 0.50) while the re-measured F arm reproduces the frozen
v0.8.0 Arm F 10-seed mean at 0.50 (gate 6c), and each smaller-A arm
with A restored to 0.02 reproduces the frozen v0.9.0 hybrid values
(gate 12, NEW: 10-seed mean P = 0.652361 / W = 0.696979 and seed-7
P = 0.688796 / W = 0.564628 at 0.50, for both H15 and H10 code paths).
522 runs. Targets D* from the frozen v0.1.0 Phase 1 reference (never
re-measured).

**Score: 0/6 claims PASS. All six FAILs are the findings — and the
decision rule fires the third branch: the P gain needs the full
A = 0.02.**

## Main condition (source sigma 0.20, spooky+blend, cascades ON, gamma 0, 10-seed means)

| sigma_w | mode | P | W | P+W | L | D_src | chain mean | rate/100t |
|---|---|---|---|---|---|---|---|---|
| 0.20 | U | 0.740 | 0.862 | 1.601 | 0.722 | 0.9394 | 4.466 | 98.12 |
| 0.20 | F | 0.835 | 0.839 | 1.674 | 0.803 | 0.9394 | 6.304 | 158.66 |
| 0.20 | H | 0.821 | 0.844 | 1.666 | 0.792 | 0.9394 | 6.165 | 149.16 |
| 0.20 | H15 | 0.777 | 0.877 | 1.655 | 0.743 | 0.9394 | 5.671 | 130.94 |
| 0.20 | H10 | 0.714 | 0.909 | 1.623 | 0.674 | 0.9394 | 5.181 | 103.78 |
| 0.40 | U | 0.652 | 0.812 | 1.464 | 0.628 | 0.9394 | 7.344 | 175.96 |
| 0.40 | F | 0.756 | 0.742 | 1.498 | 0.725 | 0.9394 | 9.577 | 224.32 |
| 0.40 | H | 0.727 | 0.770 | 1.497 | 0.698 | 0.9394 | 9.056 | 211.70 |
| 0.40 | H15 | 0.686 | 0.787 | 1.473 | 0.653 | 0.9394 | 8.080 | 194.56 |
| 0.40 | H10 | 0.630 | 0.801 | 1.431 | 0.593 | 0.9394 | 7.790 | 173.80 |
| 0.45 | U | 0.621 | 0.791 | 1.412 | 0.596 | 0.9394 | 9.943 | 191.44 |
| 0.45 | F | 0.705 | 0.683 | 1.388 | 0.671 | 0.9394 | 11.713 | 230.34 |
| 0.45 | H | 0.695 | 0.741 | 1.435 | 0.665 | 0.9394 | 11.601 | 225.86 |
| 0.45 | H15 | 0.651 | 0.749 | 1.400 | 0.617 | 0.9394 | 10.923 | 207.80 |
| 0.45 | H10 | 0.579 | 0.735 | 1.314 | 0.539 | 0.9394 | 9.171 | 184.10 |
| 0.50 | U | 0.584 | 0.762 | 1.345 | 0.559 | 0.9394 | 10.952 | 203.22 |
| 0.50 | F | 0.659 | 0.623 | 1.282 | 0.636 | 0.9394 | 13.367 | 239.26 |
| 0.50 | H | 0.652 | 0.697 | 1.349 | 0.625 | 0.9394 | 14.199 | 236.76 |
| 0.50 | H15 | 0.610 | 0.697 | 1.307 | 0.579 | 0.9394 | 12.649 | 220.04 |
| 0.50 | H10 | 0.520 | 0.651 | 1.171 | 0.492 | 0.9394 | 10.648 | 189.58 |
| 0.55 | U | 0.530 | 0.721 | 1.251 | 0.506 | 0.9394 | 12.033 | 208.74 |
| 0.55 | F | 0.599 | 0.571 | 1.169 | 0.578 | 0.9394 | 15.310 | 245.74 |
| 0.55 | H | 0.600 | 0.642 | 1.242 | 0.579 | 0.9394 | 14.353 | 242.86 |
| 0.55 | H15 | 0.528 | 0.606 | 1.134 | 0.509 | 0.9394 | 12.945 | 217.44 |
| 0.55 | H10 | 0.446 | 0.577 | 1.023 | 0.427 | 0.9394 | 11.315 | 190.40 |
| 0.60 | U | 0.403 | 0.593 | 0.995 | 0.381 | 0.9394 | 11.682 | 197.82 |
| 0.60 | F | 0.508 | 0.512 | 1.020 | 0.481 | 0.9394 | 15.708 | 240.86 |
| 0.60 | H | 0.497 | 0.525 | 1.023 | 0.470 | 0.9394 | 15.294 | 238.08 |
| 0.60 | H15 | 0.445 | 0.510 | 0.955 | 0.420 | 0.9394 | 13.688 | 218.62 |
| 0.60 | H10 | 0.368 | 0.511 | 0.878 | 0.335 | 0.9394 | 12.348 | 194.96 |
| 0.65 | U | 0.355 | 0.463 | 0.818 | 0.334 | 0.9394 | 12.807 | 209.06 |
| 0.65 | F | 0.410 | 0.413 | 0.823 | 0.389 | 0.9394 | 14.868 | 229.70 |
| 0.65 | H | 0.406 | 0.429 | 0.835 | 0.381 | 0.9394 | 15.758 | 233.76 |
| 0.65 | H15 | 0.327 | 0.389 | 0.717 | 0.316 | 0.9394 | 14.575 | 210.14 |
| 0.65 | H10 | 0.333 | 0.386 | 0.719 | 0.312 | 0.9394 | 12.604 | 209.26 |
| 0.70 | U | 0.327 | 0.390 | 0.717 | 0.310 | 0.9394 | 12.302 | 220.18 |
| 0.70 | F | 0.326 | 0.320 | 0.645 | 0.313 | 0.9394 | 13.678 | 224.86 |
| 0.70 | H | 0.344 | 0.327 | 0.671 | 0.321 | 0.9394 | 12.845 | 228.26 |
| 0.70 | H15 | 0.288 | 0.297 | 0.585 | 0.271 | 0.9394 | 12.040 | 214.40 |
| 0.70 | H10 | 0.246 | 0.320 | 0.567 | 0.221 | 0.9394 | 11.609 | 199.32 |

Modes: U ungated (empathy allocation, drive A = 0.02 weighted by the
world's local disorder); F phase-locked broadcast (blind allocation,
uniform drive A = 0.02 toward the source's live phase theta_j); H
hybrid (uniform base A = 0.02, cascade boosts weighted by the target
site's live disorder, mean targeted multiplier 1.5 by construction);
H15 the same hybrid at A = 0.015; H10 the same hybrid at A = 0.010.
L = source–world phase lock, mean cos(theta_j − phi_j) over the
measure window. D_src is 0.9394 in every cell: no arm touches the
source.

## Claims

- **T1 — FAIL.** H15 minus ungated on P at sigma_w 0.50: 0.610 −
  0.584 = +0.026 unrounded (+0.026485, bar >= +0.05). The P gain
  does not survive at A = 0.015: H15 keeps only 38% of H's +0.069.
  Per-seed P at 0.50: H15 0.651, 0.538, 0.554, 0.569, 0.464, 0.776,
  0.664, 0.678, 0.699, 0.508 (5/10 >= 0.60, against H 7/10 and
  ungated 5/10). Per-seed H15 − U on P at 0.50: +0.017, +0.044,
  +0.037, +0.018, −0.037, +0.052, +0.047, +0.070, +0.035, −0.017 —
  8/10 positive, so H's 10/10 record is broken (seeds 11 and 31
  lose). See Reading.
- **T2 — FAIL.** H15 minus ungated on P+W at sigma_w 0.50: 1.307 −
  1.345 = −0.039 unrounded (−0.038806, bar >= +0.03). The joint
  order does not rise — it falls: the P gain (+0.026) is outweighed
  by the W loss (−0.065), which is exactly the W loss H already
  carried. The P+W gap H15 − U per sigma_w: +0.053 at 0.20, +0.009
  at 0.40, −0.012 at 0.45, −0.039 at 0.50, −0.117 at 0.55, −0.041
  at 0.60, −0.101 at 0.65, −0.132 at 0.70 — positive only at low
  heat. H15 never beats H on the sum at any grid point (H − U:
  +0.064, +0.032, +0.024, +0.004, −0.009, +0.027, +0.018, −0.046).
- **T3 — FAIL, by 0.000.** H15 W minus frozen H W at sigma_w 0.50:
  0.696517 − 0.696979 = −0.000 unrounded (−0.000463, bar >= +0.03).
  Smaller A costs exactly nothing in W at the main condition: the
  W bill is unchanged to the third decimal. Per-seed H15 − H on W
  at 0.50: +0.001, −0.002, +0.008, +0.017, +0.005, +0.015, −0.004,
  −0.003, −0.019, −0.022 — six seeds up, four down, all within
  ±0.022. The mechanism reading is wrong at 0.50, not just short
  of the bar: the W bill does not yield to amplitude there at all.
  See Reading.
- **T4 — FAIL.** H10 minus ungated on P+W at sigma_w 0.50: 1.171 −
  1.345 = −0.174 unrounded (−0.174421, bar >= +0.03). The sum does
  not keep improving as A falls — it collapses: H10 loses P by
  −0.063 and W by −0.111 against ungated at 0.50. The P+W gap
  H10 − U per sigma_w: +0.021 at 0.20, −0.033 at 0.40, −0.098 at
  0.45, −0.174 at 0.50, −0.228 at 0.55, −0.117 at 0.60, −0.098 at
  0.65, −0.150 at 0.70. The optimum is not below 0.015; the sum is
  monotone in A over the tested range, and A = 0.02 is the best of
  the three.
- **T5 — FAIL.** Best smaller-A P at sigma_w 0.50:
  max(0.610106, 0.520259) = 0.610, bar >= 0.65. Neither smaller arm
  holds the band Q3 opened. H10's P at 0.50 (0.520) is below
  ungated's (0.584) — the first hybrid arm to lose to ungated on P
  at the main condition. Per-seed H10 P at 0.50: 0.603, 0.490,
  0.294, 0.481, 0.345, 0.759, 0.637, 0.619, 0.659, 0.313 (5/10
  >= 0.60, but seeds 42 and 31 collapse to 0.294 and 0.313).
- **T6 — FAIL, inverted.** W at sigma_w 0.50: H 0.696979, H15
  0.696517, H10 0.650750. The steps are H15 − H = −0.000463 and
  H10 − H15 = −0.045767 (bar each step >= +0.02). W does not rise
  as A falls — it FALLS. The mechanism reading is wrong in the
  opposite direction at the main condition. See Reading.

## Reading: the W-vs-A slope flips with heat, and P falls accelerating (T1–T6)

**The W bill does not yield to amplitude at the cliff — it falls the
wrong way (T3, T6).** The H15 − H W gap per sigma_w: +0.0328 at
0.20, +0.0170 at 0.40, +0.0079 at 0.45, −0.0005 at 0.50, −0.0352 at
0.55, −0.0157 at 0.60, −0.0397 at 0.65, −0.0304 at 0.70. At low
heat smaller A costs less W, exactly as the prereg reasoned — the
drive pulls the world off chi there, so less drive leaves W higher.
At and above the cliff it costs MORE W: the drive is the only
ordering force there, so less drive leaves the world further from
chi. The main condition sits exactly at the flip point — H15's W
gap at 0.50 is −0.0005, zero to three decimals. This is the same
sign flip v0.4.0 and v0.5.0 measured for gating (less drive raises
W at low heat, lowers it at high heat), now measured for amplitude:
the prereg's mechanism was right about the low-heat half and wrong
about the cliff, because it assumed the 0.50 behaviour would follow
the low-heat direction. The H10 − H15 W gaps tell the same story
one step further down: +0.0320 at 0.20, +0.0146 at 0.40, −0.0141
at 0.45, −0.0458 at 0.50, −0.0298 at 0.55, +0.0008 at 0.60,
−0.0029 at 0.65, +0.0234 at 0.70 — the flip point moves to lower
heat as A falls (between 0.40 and 0.45 for the second step, between
0.45 and 0.50 for the first).

**P falls steeply, and the loss accelerates (T1, T4, T5).** The
H15 − H P gaps per sigma_w: −0.044, −0.041, −0.044, −0.042, −0.072,
−0.052, −0.079, −0.056. The H10 − H15 P gaps: −0.064, −0.056,
−0.072, −0.090, −0.082, −0.078, +0.006, −0.042. At 0.50 the first
0.005 of A costs −0.042 P; the second costs −0.090 — the loss more
than doubles. The P gain over ungated: H +0.069, H15 +0.026, H10
−0.063 at 0.50. Extrapolating the 0.50 gains, the gain crosses zero
around A ≈ 0.013: there is no smaller-A point where the gain
survives at anything like full strength, and H10 loses to ungated
on P at every sigma_w (−0.026, −0.022, −0.042, −0.063, −0.084,
−0.035, −0.022, −0.081). The cliff tells the same story: H15
0.506149 (+0.028 vs ungated 0.478120 — less than H's +0.072), H10
0.429596 (−0.048 vs ungated — the cliff moves the WRONG way, the
first wrong-way cliff move since the gates of v0.4.0–v0.6.0).

**The weak seeds collapse when A falls (per-seed).** H10's P loss
against ungated at 0.50 is concentrated: seeds 42 (−0.222) and 31
(−0.212) collapse, while seeds 13, 17 and 23 stay positive (+0.035,
+0.020, +0.012). The W loss is concentrated the same way: H10 − H15
on W at 0.50 is −0.281 on seed 42 and −0.098 on seed 31, against a
mean of −0.046. Seed 42 is the lowest-D* seed (0.899); seed 31 was
already the weakest seed for F (the only seed F lost, by −0.049).
The drive holds the weak seeds; cutting A lets them fall. The mean
hides a concentrated collapse — the same shape as the v0.5.0
starvation, but caused by amplitude rather than by a threshold.

**The lock follows P down, and the correlation survives with the
sign flipped (diagnostic).** The lock gap at 0.50: H +0.066, H15
+0.020, H10 −0.066. H10 locks WORSE than ungated — the first arm in
the arc to do so at the main condition, at every sigma_w from 0.20
(−0.048) to 0.70 (−0.089) except 0.65 (−0.022). The per-seed
lock-gain / P-gain correlation at 0.50 RISES as A falls (H 0.9185,
H15 0.9630, H10 0.9714) — but with ΔL and ΔP both negative
together (H10: 2/10 ΔL positive, 3/10 ΔP positive). The correlation
is not a mechanism for winning; it is a mechanism for losing in
the same direction. The lock still carries the gain — it just
carries it downward now. H15 keeps 8/10 seeds positive on both ΔL
and ΔP; H10 keeps 2/10 and 3/10.

**The rate falls with A and buys nothing (diagnostic).** The eureka
rate at 0.50: U 203.22, F 239.26, H 236.76, H15 220.04 (−7% vs H),
H10 189.58 (−20% vs H). Chains shorten with A too (14.199, 12.649,
10.648; H10 below U's 10.952). Unlike the boost weighting (S6),
the rate DOES fall when A falls — and W still does not recover.
So the rate fall does not buy W in either direction: throttling
the count (S6) and thinning the drive (T6) both fail to pay W.
The rate is not the W lever, confirmed twice over, from opposite
sides.

**The normalization check passes (diagnostic).** The mean targeted
multiplier is exactly 1.500000 at every A, and the realized q
ranges are [0.000, 11.866] for H, [0.000, 12.315] for H15 and
[0.000, 12.455] for H10 at 0.50. The A change did not touch the
boost shape — the comparison is clean, and gate 12 proves the
code path is H with only the amplitude changed. The failure is
in the idea, not in the implementation.

## Decision rule: the third branch fires — the P gain needs the full A = 0.02

T1 failed (+0.026 < +0.05), so the prereg's decision rule fires the
third branch: **the P gain needs the full A = 0.02, and the arc
moves on to a different mechanism.** The amplitude lever is dead:
no smaller A keeps the P win (T1), fixes the sum (T2, T4), holds
the band (T5), or raises W at the cliff (T3, T6) — and at A = 0.010
the hybrid loses to ungated on P, on W and on the sum at the main
condition. The leading next candidate, named here and NOT built
here: **a STEEPER disorder weight on the boosts than the linear
empathy shape, at the full A = 0.02** — the shape lever, which is
the one the v0.9.0 11:1 W-for-P trade says has room, and which
operates where the P gain lives. The second candidate, if the
shape also fails: slowing the world (a smaller world dt, so it
follows clear spells instead of averaging them away) — the v0.7.0
second candidate, still unbuilt. The scoreboard across versions is
now v0.1.0 5/7, v0.2.0 2/6, v0.3.0 5/6, v0.4.0 2/6, v0.5.0 1/6,
v0.6.0 1/6, v0.7.0 0/6, v0.8.0 3/6, v0.9.0 4/6, v0.10.0 0/6 — the
best score (v0.9.0) still stands at A = 0.02, and the smaller
drive did not improve on it at any grid point.

## What it means for the arc

- Projection works (v0.1.0), love works (C6), spooky extends the band
  relatively (H1), chains peak at intermediate heat (H6) — and now
  the feed-forward works on P (Q1), breaks the band (Q3) and moves
  the cliff right (Q4), and the hybrid keeps the P win (S1), holds
  the band (S4) and the cliff (S5), while recovering 53% of the W
  bill (S3). But the smaller drive does not extend the hybrid: the
  W bill at the cliff is not an amplitude cost — it is the cost of
  holding the world against its own noise, and cutting the drive
  cuts the hold, not the cost.
- The joint order is still the binding constraint, and A = 0.02 is
  still the best amplitude tested: H ties ungated on P+W (+0.004)
  while winning P by +0.069, and no smaller A beats H on the sum
  at any of the eight grid points. The arc's next question is
  whether the boost SHAPE can buy W at full amplitude, where the
  P gain lives — the amplitude is settled, the shape is not.
- The lock L is a real mechanism, not a label: per-seed ΔL and ΔP
  correlate at r = 0.92 for H, 0.96 for H15 and 0.97 for H10 — and
  the correlation survives the sign flip, which is what makes it
  diagnostic rather than decorative. When the drive is too weak to
  lock the world, P and L fall together, seed by seed.
- The one FAIL that matters most is T6, not T2: the W mechanism
  was wrong in the opposite direction. The W-vs-A slope flips with
  heat, and the main condition sits exactly on the flip. Any
  future tuning that assumes "less drive costs less W" must first
  say which side of the flip it is on.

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
a sound level. The lock L is mean cos(theta_j − phi_j) over the
measure window — a geometric phase relation between two rings, not a
measurement of any mind following anything. A eureka is a threshold
crossing (local cos >= 0.9), not a discovery; a chain is threshold
crossings linked within 20 ticks through ring neighbours, not a chain
of insights. "World" is a second ring of oscillators, not a place. No
claim about real minds, brains, or living organisms. A FAIL is a
result about the toy.
