# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Results — Continuous amplitude modulation by D: projection-holographic-world, v0.7.0

Measured 2026-12-08 (~19:10 EST). Run time ~2m20 s, exit 0. Tests 58/58
pass on Python 3.12 and 3.11. All nine regression gates passed first
time: the source BOTH mean var ratio reproduces the frozen v0.2.0 value
0.9158506620072608, gamma 0 cascade off reproduces the frozen v0.1.0
empathy P/W for seed 7 (P = 0.730825, W = 0.841957), gamma 0 cascade ON
spooky OFF reproduces the frozen v0.2.0 empathy P/W for seed 7
(P = 0.742710, W = 0.828242), gate forced ON reproduces the frozen
v0.3.0 spooky empathy P/W for seed 7 (P = 0.753815, W = 0.820593),
each gated arm forced ON with scale 1.0 (A, B, C, P, Q) reproduces the
same frozen v0.3.0 values, the ungated arm reproduces the frozen v0.4.0
ungated values (seed 7 at 0.20; 10-seed mean P 0.583621 / W 0.761808 at
0.50), arm V reproduces the frozen v0.4.0 gated seed-7 P/W at 0.50
(P = 0.563402, W = 0.614590), the pooled-threshold run reproduces the
frozen v0.5.0 Arm B values (10-seed mean P = 0.522016 /
W = 0.717419 and seed-7 P = 0.605443 / W = 0.650172 at 0.50), and each
modulation variant with its weight frozen to a constant 1.0 reproduces
the frozen v0.3.0 spooky seed-7 P/W (gate 9, new). The calibration
recomputes the frozen per-seed medians (D_GATE_PER_SEED, diff 0.0),
per-seed means (MOD_MEAN_PER_SEED, within 1e-12) and pooled median
(D_GATE, diff 0.0) before judging. 322 runs. Targets D* from the frozen
v0.1.0 Phase 1 reference (never re-measured). (Run-script note: the
first attempt crashed at the printing stage — a TypeError averaging the
None modulation diagnostics of the ungated arm — AFTER the data file
was written and all gates had passed; the printing helper was fixed
(ungated arms report no modulation diagnostics) and the run was redone
end-to-end. No judged number comes from the aborted run; the data file
is from the clean run.)

**Score: 0/6 claims PASS. All six FAILs are the findings — and the
decision rule fires: even clarity-weighted continuous drive cannot beat
the time average.**

## Main condition (source sigma 0.20, empathy+blend+spooky, cascades ON, drive A = 0.02, gamma 0, 10-seed means)

| sigma_w | mode | P | W | P+W | D_src | meanW | contrast | chain mean | rate/100t |
|---|---|---|---|---|---|---|---|---|---|
| 0.20 | U | 0.740 | 0.862 | 1.601 | 0.9394 | — | — | 4.466 | 98.12 |
| 0.20 | M1 | 0.740 | 0.862 | 1.602 | 0.9394 | 1.0000 | 1.036 | 4.504 | 98.44 |
| 0.20 | M2 | 0.728 | 0.875 | 1.603 | 0.9394 | 1.0000 | 3.000 | 3.960 | 95.10 |
| 0.40 | U | 0.652 | 0.812 | 1.464 | 0.9394 | — | — | 7.344 | 175.96 |
| 0.40 | M1 | 0.652 | 0.812 | 1.465 | 0.9394 | 1.0000 | 1.036 | 7.776 | 176.40 |
| 0.40 | M2 | 0.646 | 0.815 | 1.461 | 0.9394 | 1.0000 | 3.000 | 7.769 | 174.82 |
| 0.45 | U | 0.621 | 0.791 | 1.412 | 0.9394 | — | — | 9.943 | 191.44 |
| 0.45 | M1 | 0.621 | 0.791 | 1.412 | 0.9394 | 1.0000 | 1.036 | 9.890 | 191.60 |
| 0.45 | M2 | 0.617 | 0.790 | 1.407 | 0.9394 | 1.0000 | 3.000 | 9.050 | 189.86 |
| 0.50 | U | 0.584 | 0.762 | 1.345 | 0.9394 | — | — | 10.952 | 203.22 |
| 0.50 | M1 | 0.584 | 0.762 | 1.346 | 0.9394 | 1.0000 | 1.036 | 11.011 | 203.32 |
| 0.50 | M2 | 0.571 | 0.738 | 1.309 | 0.9394 | 1.0000 | 3.000 | 10.911 | 201.44 |
| 0.55 | U | 0.530 | 0.721 | 1.251 | 0.9394 | — | — | 12.033 | 208.74 |
| 0.55 | M1 | 0.530 | 0.721 | 1.251 | 0.9394 | 1.0000 | 1.036 | 12.035 | 208.12 |
| 0.55 | M2 | 0.507 | 0.706 | 1.212 | 0.9394 | 1.0000 | 3.000 | 12.053 | 204.04 |
| 0.60 | U | 0.403 | 0.593 | 0.995 | 0.9394 | — | — | 11.682 | 197.82 |
| 0.60 | M1 | 0.411 | 0.612 | 1.023 | 0.9394 | 1.0000 | 1.036 | 11.946 | 198.64 |
| 0.60 | M2 | 0.407 | 0.544 | 0.950 | 0.9394 | 1.0000 | 3.000 | 13.422 | 203.74 |
| 0.65 | U | 0.355 | 0.463 | 0.818 | 0.9394 | — | — | 12.807 | 209.06 |
| 0.65 | M1 | 0.354 | 0.465 | 0.819 | 0.9394 | 1.0000 | 1.036 | 12.777 | 208.68 |
| 0.65 | M2 | 0.384 | 0.480 | 0.864 | 0.9394 | 1.0000 | 3.000 | 13.564 | 216.90 |
| 0.70 | U | 0.327 | 0.390 | 0.717 | 0.9394 | — | — | 12.302 | 220.18 |
| 0.70 | M1 | 0.321 | 0.391 | 0.712 | 0.9394 | 1.0000 | 1.036 | 12.259 | 216.78 |
| 0.70 | M2 | 0.317 | 0.405 | 0.722 | 0.9394 | 1.0000 | 3.000 | 12.178 | 218.34 |

Modes: U ungated; M1 drive ∝ D (linear, mean-preserving); M2 drive ∝
2 × rank of D (mean-preserving). meanW = mean realized weight (must be
1.000); contrast = mean weight above the calibration median D divided
by mean weight below it. D_src is 0.9394 in every cell: no modulation
touches the source.

## Claims

- **O1 — FAIL, exactly zero.** M1 minus ungated on P at sigma_w 0.50:
  0.584 − 0.584 = +0.000 unrounded (+0.0000020, bar >= +0.05). The
  linear weight changes nothing measurable: per-seed P at 0.50 for M1
  vs ungated differs by at most 0.001 on every seed (M1: 0.635, 0.496,
  0.517, 0.550, 0.501, 0.724, 0.617, 0.608, 0.663, 0.524; ungated:
  0.635, 0.495, 0.516, 0.551, 0.501, 0.725, 0.617, 0.608, 0.664,
  0.525). A 1.036x contrast is, for this world, no contrast at all.
- **O2 — FAIL.** M2 minus ungated on P at sigma_w 0.50: 0.571 −
  0.584 = −0.013 unrounded (−0.012899, bar >= +0.05). The strong
  rank weight (3.0x contrast, mean drive exactly preserved) still
  loses by the same 0.013 as the per-seed gate Arm P (0.571): M2's
  mean P at 0.50 is 0.5707220813057167 against Arm P's frozen
  0.5708618945040917 — a difference of 0.00014. Per-seed P − U at
  0.50: +0.019, +0.034, +0.002, −0.023, +0.016, −0.018, −0.013,
  −0.091, −0.023, −0.030 (5 up, 5 down; the largest loss, seed 23,
  −0.091, outweighs the largest gain, seed 21, +0.034). See Reading.
- **O3 — FAIL.** M2 minus M1 on P at sigma_w 0.50: 0.571 − 0.584 =
  −0.013 unrounded (−0.012901, bar >= +0.02). Stronger contrast is
  not better — it is worse by exactly the M2 deficit, because M1 is
  a null. Contrast strength does not help; it costs.
- **O4 — FAIL, exactly zero.** Better variant (M1, the larger P at
  0.50) minus ungated on P+W at sigma_w 0.50: 1.346 − 1.345 = +0.000
  unrounded (+0.0000988, bar >= +0.03). The joint order does not move
  either: M1 is a null on the sum as well as on P.
- **O5 — FAIL.** Cliff (P crosses 0.60 downward, interpolated):
  ungated 0.478 (bracket 0.45–0.50), M1 0.478 (bracket 0.45–0.50), M2
  0.468 (bracket 0.45–0.50). Difference M1 − U = 0.478 − 0.478 =
  −0.000 unrounded (bar >= +0.05). The cliff does not move at all for
  M1 and moves the WRONG way by 0.010 for M2. The re-measured ungated
  cliff (0.478) matches the frozen v0.4.0–v0.6.0 value exactly.
- **O6 — FAIL, exactly zero.** Better variant (M1) gain over ungated
  on P at 0.50 minus that at 0.20: +0.000 − (−0.000) = +0.000
  unrounded (+0.000186, bar >= +0.05). M1's advantage is zero at
  every sigma_w (−0.0002 at 0.20, 0.000 at 0.40, −0.000 at 0.45,
  +0.000 at 0.50, −0.0001 at 0.55, +0.009 at 0.60, −0.001 at 0.65,
  −0.006 at 0.70) except one cell: +0.009 at 0.60, driven by a single
  seed (seed 3, +0.103; only 4/10 seeds positive there) — seed noise,
  not a cliff shape. M2's advantage is likewise flat and negative
  (−0.012 at 0.20, −0.006 at 0.40, −0.004 at 0.45, −0.013 at 0.50,
  −0.023 at 0.55, +0.004 at 0.60, +0.030 at 0.65, −0.010 at 0.70);
  its two positive cells (0.60, 0.65) are 5/10 seeds positive each,
  driven by single seeds (+0.275 seed 11 at 0.60; +0.277 seed 7 at
  0.65) — the same seed-noise shape v0.5.0 already discounted, and
  M2's P+W at 0.60 is still negative on the mean (−0.045).

## Reading: why continuous weighting fails, measured

**M1 is a perfect null — and that is informative (O1, O4, O5, O6).**
The linear weight varies only 0.889–1.063 across all seeds and ticks
(weight range at 0.50), a ±6% wobble around 1.0, and the world does
not notice it: P, W and P+W move by at most 0.001 per seed at 0.50,
the cliff is identical to the third decimal, and the per-seed pattern
is unchanged (5/10 seeds >= 0.60 for both). The world's low-pass
integration does not merely defeat concentration — it defeats a
±6% continuous tilt entirely. The prereg expected M1 to be weak; the
measurement says it is exactly zero, which bounds how much clarity
weighting can matter at all: a 1.036x contrast buys 0.000.

**M2 costs exactly what the best gate cost (O2, O3).** The rank
weight is a real intervention — 3.0x contrast, weights from 0.0007
to 1.9993, mean drive exactly 1.000 — and its deficit against
ungated at 0.50 (−0.0129) reproduces the per-seed gate Arm P's
deficit (−0.0128) to within 0.0002, with the same mean P (0.5707 vs
0.5709). Two different mechanisms for concentrating the drive into
clear moments — a hard ON/OFF gate at double drive, and a continuous
rank weight with the same mean — land on the same P. The world does
not distinguish them: what matters is the time-distribution of the
drive, and any distribution that puts more drive on clear moments
and less on unclear ones costs ~0.013 at 0.50, whether the less-clear
moments get zero or half. The gate's OFF ticks were never the
problem in the way the arc assumed — the problem is the weighting
itself. The v0.6.0 decision rule said gating is dead; v0.7.0 says
weighting is dead too, and for the same measured reason: the world
integrates the drive over times longer than a clear spell, and a
+3.3% clearer source cannot pay for any redistribution of the drive,
hard or soft.

**The mean-drive machinery is verified, not assumed (diagnostic).**
Mean weight is 1.000000 for both variants at 0.50, 0.20 and 0.70
(and at every sigma_w in the data file), and the realized contrasts
are 1.036 (M1) and 3.000 (M2) exactly as designed. The budget did
not drift; the comparison against ungated is unconfounded. The
failure is not a bookkeeping error — it is the measurement.

**Chains follow P, with one repeated shape (diagnostic).** M1's chain
means and eureka rates are near-ungated everywhere (at 0.50: chain
11.011 vs 10.952, rate 203.32 vs 203.22) — the null again. M2's
chains run LONGER than ungated at 0.60/0.65 (13.422 vs 11.682 at
0.60; 13.564 vs 12.807 at 0.65) while its eureka rate stays near or
below ungated — the same shape v0.6.0's Arm P showed (fewer, longer
chains at high heat) — and longer chains do not rescue P (0.407 vs
0.403 at 0.60; 0.384 vs 0.355 at 0.65, the latter on 5/10 seeds and
driven by seed 7). D_src is 0.9394 in every cell, modulated and
ungated alike: no modulation touches the source, exactly as designed.

## Decision rule: weighting is dead in this toy

O1 and O2 both failed, so the prereg's decision rule fires: **even
clarity-weighted continuous drive cannot beat the time average — the
world's low-pass integration defeats weighting entirely, not just
gating.** Six designs have now lost to the time average — steadiness
halved (v0.4.0, −0.091), D-level halved (v0.5.0 Arm A, −0.124),
D-level budget-restored (v0.5.0 Arm B, −0.062), variance
budget-restored (v0.5.0 Arm C, −0.034), per-seed D-level
budget-restored (v0.6.0 Arm P, −0.013), and rank-weighted continuous
(v0.7.0 M2, −0.013) — plus the linear weight, which is not a loss but
a null (+0.000). The arc moves on to a DIFFERENT mechanism, as the
prereg required. The leading next candidate, named in the prereg and
NOT built here: **drive the world with the source's PHASES, not its
clarity — a direct phase-locked broadcast**, i.e. replace the empathy
allocation's drive shape with the source's own instantaneous phases
(a coherent feed-forward of theta_j into the world, rather than a
scalar weight on the existing sin(theta_j − phi_j) drive). The second
candidate: **lengthen the world's integration by slowing the world**
(a smaller world dt, so the world follows the source's clear spells
instead of averaging them away). Whether the world can be made to
follow clarity at all — rather than average it away — is the v0.8.0
question; it is not built here.

## What it means for the arc

- Projection works (v0.1.0), love works (C6), spooky extends the band
  relatively (H1), chains peak at intermediate heat (H6) — but the
  whole clarity-weighting program has now failed six ways plus a null:
  five gates and two continuous weights, and the best of them (the
  per-seed gate and the rank weight, both −0.013) lose by the same
  amount through different mechanisms. C5 stands, for a fourth and
  sharpest reason: in this toy, no redistribution of the drive over
  time — hard or soft, weak or strong, pooled or per-seed — beats
  broadcasting the average. The world integrates the drive over times
  longer than a clear spell, and a +3.3% clearer source cannot pay
  for any concentration of the drive, however the concentration is
  chosen.
- The scoreboard across versions is now v0.1.0 5/7, v0.2.0 2/6,
  v0.3.0 5/6, v0.4.0 2/6, v0.5.0 1/6, v0.6.0 1/6, v0.7.0 0/6 — and
  the falling scores are the measurement, not a failure of the
  method: each version tested the sharpest remaining explanation for
  the last failure, and each answer was kept. The 0/6 is the cleanest
  result of the arc so far: M1's exact zero proves the weak version
  does nothing at all, and M2's −0.013 proves the strong version
  costs exactly what the best gate cost. There is nothing left to
  tune in the weighting; the next step changes what is broadcast,
  not when.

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
real sound. A eureka is a threshold crossing (local cos >= 0.9), not a
discovery; a chain is threshold crossings linked within 20 ticks through
ring neighbours, not a chain of insights. "World" is a second ring of
oscillators, not a place. No claim about real minds, brains, or living
organisms. A FAIL is a result about the toy.
