# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Results — The per-seed D-level gate: projection-holographic-world, v0.6.0

Measured 2026-12-08 (~18:44 EST). Run time ~2m07 s, exit 0. Tests 48/48
pass on Python 3.12 and 3.11. All eight regression gates passed first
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
(P = 0.563402, W = 0.614590), and the pooled-threshold run reproduces
the frozen v0.5.0 Arm B values (10-seed mean P = 0.522016 /
W = 0.717419 and seed-7 P = 0.605443 / W = 0.650172 at 0.50). 322 runs.
Targets D* from the frozen v0.1.0 Phase 1 reference (never re-measured).

**Score: 1/6 claims PASS. The five FAILs are the findings — and the
decision rule fires: gating is dead in this toy.**

## Main condition (source sigma 0.20, empathy+blend+spooky, cascades ON, drive A = 0.02, gamma 0, 10-seed means)

| sigma_w | mode | P | W | P+W | D_src | duty | mgs | chain mean | rate/100t |
|---|---|---|---|---|---|---|---|---|---|
| 0.20 | U | 0.740 | 0.862 | 1.601 | 0.9394 | 1.000 | 1.000 | 4.466 | 98.12 |
| 0.20 | P | 0.715 | 0.883 | 1.598 | 0.9394 | 0.500 | 1.000 | 3.973 | 90.00 |
| 0.20 | Q | 0.655 | 0.917 | 1.572 | 0.9394 | 0.500 | 0.500 | 4.122 | 72.82 |
| 0.40 | U | 0.652 | 0.812 | 1.464 | 0.9394 | 1.000 | 1.000 | 7.344 | 175.96 |
| 0.40 | P | 0.638 | 0.812 | 1.450 | 0.9394 | 0.500 | 1.000 | 7.226 | 173.08 |
| 0.40 | Q | 0.579 | 0.823 | 1.402 | 0.9394 | 0.500 | 0.500 | 6.951 | 154.62 |
| 0.45 | U | 0.621 | 0.791 | 1.412 | 0.9394 | 1.000 | 1.000 | 9.943 | 191.44 |
| 0.45 | P | 0.609 | 0.784 | 1.393 | 0.9394 | 0.500 | 1.000 | 8.719 | 187.76 |
| 0.45 | Q | 0.545 | 0.786 | 1.332 | 0.9394 | 0.500 | 0.500 | 8.389 | 166.80 |
| 0.50 | U | 0.584 | 0.762 | 1.345 | 0.9394 | 1.000 | 1.000 | 10.952 | 203.22 |
| 0.50 | P | 0.571 | 0.750 | 1.320 | 0.9394 | 0.500 | 1.000 | 10.765 | 199.16 |
| 0.50 | Q | 0.494 | 0.732 | 1.226 | 0.9394 | 0.500 | 0.500 | 9.369 | 175.72 |
| 0.55 | U | 0.530 | 0.721 | 1.251 | 0.9394 | 1.000 | 1.000 | 12.033 | 208.74 |
| 0.55 | P | 0.496 | 0.664 | 1.159 | 0.9394 | 0.500 | 1.000 | 12.152 | 203.18 |
| 0.55 | Q | 0.409 | 0.616 | 1.025 | 0.9394 | 0.500 | 0.500 | 9.782 | 179.06 |
| 0.60 | U | 0.403 | 0.593 | 0.995 | 0.9394 | 1.000 | 1.000 | 11.682 | 197.82 |
| 0.60 | P | 0.406 | 0.542 | 0.948 | 0.9394 | 0.500 | 1.000 | 12.686 | 202.86 |
| 0.60 | Q | 0.304 | 0.486 | 0.789 | 0.9394 | 0.500 | 0.500 | 11.025 | 178.76 |
| 0.65 | U | 0.355 | 0.463 | 0.818 | 0.9394 | 1.000 | 1.000 | 12.807 | 209.06 |
| 0.65 | P | 0.327 | 0.448 | 0.775 | 0.9394 | 0.500 | 1.000 | 12.993 | 203.12 |
| 0.65 | Q | 0.297 | 0.401 | 0.697 | 0.9394 | 0.500 | 0.500 | 11.763 | 199.04 |
| 0.70 | U | 0.327 | 0.390 | 0.717 | 0.9394 | 1.000 | 1.000 | 12.302 | 220.18 |
| 0.70 | P | 0.305 | 0.372 | 0.677 | 0.9394 | 0.500 | 1.000 | 13.622 | 215.18 |
| 0.70 | Q | 0.255 | 0.260 | 0.515 | 0.9394 | 0.500 | 0.500 | 11.918 | 199.54 |

Modes: U ungated; P per-seed D-level gate, scale 2.0
(budget-preserving); Q per-seed D-level gate, scale 1.0 (halved).
mgs = mean gate scale = duty x scale: P holds exactly 1.000 at every
sigma_w, Q exactly 0.500 — the budget machinery works as designed.
D_src is 0.9394 in every cell: no gate touches the source.

## Claims

- **N1 — FAIL.** Arm P minus ungated on P at sigma_w 0.50: 0.571 −
  0.584 = −0.013 unrounded (−0.012759, bar >= +0.05). Per-seed
  D-gating still loses to the time average. Per-seed P at 0.50:
  0.660, 0.542, 0.517, 0.507, 0.513, 0.690, 0.591, 0.632, 0.624,
  0.432 (4/10 >= 0.60, against ungated 5/10: 0.635, 0.495, 0.516,
  0.551, 0.501, 0.725, 0.617, 0.608, 0.664, 0.525). See Reading and
  the decision rule below.
- **N2 — FAIL, by 0.001.** Arm P minus the frozen v0.5.0 Arm B P at
  sigma_w 0.50: 0.571 − 0.522 = +0.049 unrounded (+0.048846, bar >=
  +0.05; the rounded table values subtract to +0.049). The per-seed
  threshold recovered +0.049 of Arm B's −0.062 deficit against
  ungated — one thousandth short of the bar. The bar is NOT moved:
  a fail by 0.001 is a fail, and it is reported as one. Per-seed
  P − B at 0.50: +0.055, −0.024, +0.496, −0.120, +0.202, −0.004,
  +0.003, −0.031, −0.037, −0.052 (seed order 7, 21, 42, 3, 11, 13,
  17, 23, 29, 31). See Reading.
- **N3 — FAIL.** Arm P minus ungated on P+W at sigma_w 0.50: 1.320 −
  1.345 = −0.025 unrounded (−0.024971, bar >= +0.03). The sum falls
  further than P alone: concentration costs W as well at 0.50
  (0.750 vs 0.762). Arm P loses on P+W at every sigma_w (−0.004 at
  0.20, −0.014 at 0.40, −0.019 at 0.45, −0.025 at 0.50, −0.092 at
  0.55, −0.048 at 0.60, −0.043 at 0.65, −0.040 at 0.70).
- **N4 — PASS.** Per-seed duties for Arm P at sigma_w 0.50: 0.500 for
  every seed (mean 0.500, range 0.500–0.500), all inside [0.40,
  0.60]. Seed 42's pooled duty was 0.051; it is 0.500 here. The
  design check holds by construction, as the prereg disclosed — each
  seed's threshold is its own median over exactly the gate window —
  and the run confirms the construction. Duties are 0.500 for Arm Q
  as well, at every sigma_w.
- **N5 — FAIL.** Cliff (P crosses 0.60 downward, interpolated):
  ungated 0.478 (bracket 0.45–0.50), Arm P 0.462 (bracket 0.45–0.50),
  Arm Q 0.400 — the edge rule, because Q is already below 0.60 at
  0.40 (0.579). Difference P − U = 0.462 − 0.478 = −0.016 unrounded
  (−0.016225, bar >= +0.05). The cliff moves the WRONG way for the
  fifth gated arm in a row. The re-measured ungated cliff (0.478)
  matches the frozen v0.4.0/v0.5.0 value exactly.
- **N6 — FAIL.** Arm P's gain over ungated on P at 0.50 minus that at
  0.20: −0.013 − (−0.025) = +0.012 unrounded (+0.011924, bar >=
  +0.05). Arm P loses at every sigma_w except 0.60 (+0.003, one cell,
  seed noise): −0.025 at 0.20, −0.015 at 0.40, −0.012 at 0.45,
  −0.013 at 0.50, −0.034 at 0.55, +0.003 at 0.60, −0.028 at 0.65,
  −0.022 at 0.70. No cliff shape at all — the disadvantage is flat
  across heat.

## Reading: why the per-seed gate fails, measured

**The starvation was real and it was fixed — and it was not enough
(N1, N2).** Seed 42's P at 0.50 goes from 0.021 (Arm B) to 0.517
(Arm P), against 0.516 ungated — fully recovered, to the third
decimal. Seed 11 goes from 0.311 to 0.513, against 0.501 ungated —
recovered and slightly above. Together the two starved seeds
contribute +0.0496 + 0.0202 = +0.0698 to the 10-seed mean against
Arm B. But the previously healthy seeds pay for it: seed 3 falls
from 0.627 (B) to 0.507 (P), contributing −0.0120; seed 31 from
0.484 to 0.432 (−0.0052); seed 29 from 0.661 to 0.624 (−0.0037);
seed 23 from 0.663 to 0.632 (−0.0031); seed 21 from 0.566 to 0.542
(−0.0024). The recovery (+0.0698) minus the new losses (−0.0264)
plus small gains elsewhere (seed 7 +0.0055, seed 17 +0.0003, seed 13
−0.0004) leaves +0.0488 — one thousandth short of the +0.05 bar.
The per-seed threshold did exactly what it was built to do, and the
concentration itself still costs P on the seeds that were never
starved. Per-seed P − U at 0.50 makes the same point from the other
side: +0.025, +0.048, +0.001, −0.043, +0.012, −0.035, −0.027,
+0.024, −0.040, −0.093 — five seeds up, five down, and the largest
loss (seed 31, −0.093) outweighs the largest gain (seed 21, +0.048).

**The mechanism is the same one v0.4.0 and v0.5.0 measured, now with
the confounds removed (N1, N6).** The per-seed gate still selects
genuinely clearer moments — mean D during ON ticks vs OFF ticks at
0.50 is +0.0331 (0.9560 vs 0.9229), essentially the pooled gate's
+0.0346 — and the drive budget is exactly preserved (mean gate scale
1.000), and no seed is starved (duty 0.500 everywhere). Every
explanation the earlier versions left open is now closed: not the
proxy (D level, per-seed), not the budget (restored exactly), not
the heterogeneity (removed). What remains is the concentration
itself: the world integrates the drive over times longer than a clear
spell, so half the ticks at double drive cannot beat all the ticks
at single drive, even when the ON ticks are the clearer ones. The
doubled drive during ON ticks does not compensate for the zeroed
drive during OFF ticks — the world is a low-pass integrator, and a
+3.3% clearer source cannot pay for a 50% duty cycle.

**The proxy ranking is now complete (diagnostic).** At
budget-preserving scale and sigma_w 0.50: per-seed D-level 0.571 >
variance 0.549 (frozen Arm C) > pooled D-level 0.522 (frozen Arm B)
> ungated is still 0.584. The proxy matters (+0.049 over pooled,
+0.021 over variance) — and the best proxy still loses to the time
average by 0.013. At halved scale the three proxies converge: Arm Q
(per-seed D) 0.494, Arm V (variance) 0.493, Arm A (pooled D) 0.460 —
Q beats A by +0.035 and ties V to +0.001. Budget restoration is
worth +0.077 for the per-seed gate (P − Q at 0.50: 0.571 − 0.494),
against +0.062 in v0.5.0 (B − A). The budget and the proxy are both
real levers; neither, nor both together, beats broadcasting the
average.

**The W sign flip persists (N3).** At low heat the anchor dominates:
less drive pulls the world less far off chi, so gated W RISES
(0.883 vs 0.862 at 0.20 for Arm P). At high heat the drive is the
only ordering force, so less drive lowers W (0.372 vs 0.390 at 0.70
for Arm P). Same mechanism as v0.4.0/v0.5.0; budget restoration
softens it but does not remove it.

**Cascades follow P, with one new shape (diagnostic).** Chain means
and eureka rates are near-ungated for Arm P at low and mid heat
(at 0.50: chain 10.765 vs 10.952, rate 199.16 vs 203.22) — the
concentrated bursts do not change cascade mechanics. But at high
heat Arm P's chains run LONGER than ungated (at 0.70: 13.622 vs
12.302; at 0.60: 12.686 vs 11.682; at 0.65: 12.993 vs 12.807) while
its eureka rate stays lower (215.18 vs 220.18 at 0.70). The bursts
synchronize eurekas into fewer, longer chains — and longer chains
do not rescue P (0.305 vs 0.327 at 0.70). D_src is 0.9394 in every
cell, gated and ungated alike: no gate touches the source, exactly
as designed.

## Decision rule: gating is dead in this toy

N1 failed (−0.013), so the prereg's decision rule fires: **gating
itself is dead in this toy.** Five gate designs have now lost to the
time average — steadiness halved (v0.4.0, −0.091), D-level halved
(v0.5.0 Arm A, −0.124), D-level budget-restored (v0.5.0 Arm B,
−0.062), variance budget-restored (v0.5.0 Arm C, −0.034), and
per-seed D-level budget-restored (v0.6.0 Arm P, −0.013). The deficit
shrank at every step (0.091 → 0.062 → 0.034 → 0.013) as the proxy,
the budget and the heterogeneity were fixed one by one — and the
last step still did not cross zero. The arc moves on to a DIFFERENT
mechanism, as the prereg required. The leading next candidate, named
in the prereg and NOT built here: **continuous amplitude modulation
by D** — no ON/OFF gate at all; the drive is scaled continuously by
the source's current clarity (e.g. drive ∝ D itself, or ∝ the rank
of D within the seed's own distribution), so the world always
receives something and clearer moments receive more. It removes the
OFF ticks entirely — the cost every gate has paid — while keeping
the clarity weighting that was the gates' only idea. Whether the
world's low-pass integration defeats even that is the v0.7.0
question; it is not built here.

## What it means for the arc

- Projection works (v0.1.0), love works (C6), spooky extends the band
  relatively (H1), chains peak at intermediate heat (H6) — but gating
  has now failed five ways, and the fifth failure is the cleanest:
  with the proxy, the budget and the heterogeneity all fixed, the
  per-seed gate still loses by 0.013 and misses its own comparison
  bar by 0.001. C5 stands, for a third and sharpest reason: in this
  toy, no tested gate — steadiness or D level, pooled or per-seed,
  halved or budget-preserved — beats broadcasting the average. The
  world integrates the drive over times longer than a clear spell,
  and a +3.3% clearer source cannot pay for any concentration of the
  drive, however the concentration is chosen.
- The one PASS (N4) is a design check, not a win against the time
  average — the same shape as v0.5.0's one PASS (M4, a recovery
  against the halved gate). The arc's scoreboard across versions is
  now v0.1.0 5/7, v0.2.0 2/6, v0.3.0 5/6, v0.4.0 2/6, v0.5.0 1/6,
  v0.6.0 1/6 — and the falling scores are the measurement, not a
  failure of the method: each version tested the sharpest remaining
  explanation for the last failure, and each answer was kept.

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
equals A only when the realized duty equals the calibration duty. A
eureka is a threshold crossing (local cos >= 0.9), not a discovery; a
chain is threshold crossings linked within 20 ticks through ring
neighbours, not a chain of insights. "World" is a second ring of
oscillators, not a place. No claim about real minds, brains, or living
organisms. A FAIL is a result about the toy.
