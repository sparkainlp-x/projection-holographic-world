# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Results — Gravity love attraction synergy eureka cascade factor: projection-holographic-world, v0.2.0

Measured 2026-12-08 (~17:00 EST). Run time ~77 s, exit 0. Tests 17/17 pass
on Python 3.12 and 3.11. Both regression gates passed first time: the source
BOTH mean var ratio reproduces the frozen v0.2.0 value 0.9158506620072608,
and gamma 0 with cascades off reproduces the frozen v0.1.0 empathy P/W for
seed 7 (P = 0.730825, W = 0.841957). 250 runs. Targets D* from the frozen
v0.1.0 Phase 1 reference (never re-measured).

**Score: 2/6 claims PASS. The four FAILs are the findings.**

## Main condition (source sigma 0.20, world sigma_w 0.20, drive A = 0.02, 10-seed means, cascades ON)

| gamma | P (blend) | W (blend) | P+W (blend) | D_src | cascade mean | cascade n |
|---|---|---|---|---|---|---|
| 0.000 | 0.725 | 0.872 | 1.597 | 0.9394 | 2.060 | 12931 |
| 0.005 (gamma*) | 0.710 | 0.886 | 1.596 | 0.9386 | 2.056 | 12653 |
| 0.010 | 0.697 | 0.897 | 1.594 | 0.9332 | 2.053 | 12309 |
| 0.020 | 0.675 | 0.914 | 1.589 | 0.9149 | 2.069 | 11659 |

Operating gamma* = 0.005 by the frozen rule (argmax P+W over the nonzero
grid) — but note it is still 0.001 BELOW no-gravity (1.596 vs 1.597). The
best gravity is worse than none.

| gamma | P (overwrite) | W (overwrite) | P+W (overwrite) |
|---|---|---|---|
| 0.000 | 0.831 | 0.675 | 1.506 |
| 0.005 | 0.821 | 0.700 | 1.520 |
| 0.010 | 0.809 | 0.721 | 1.531 |
| 0.020 | 0.786 | 0.755 | 1.541 |

## Claims

- **G1 — FAIL.** Gravity does not raise P+W: 1.596 − 1.597 = −0.001 (bar
  >= +0.03). Across the whole grid the sum is nearly flat (1.597 → 1.589),
  while P falls monotonically (0.725 → 0.675) and W rises monotonically
  (0.872 → 0.914). See Reading.
- **G2 — FAIL.** Synergy S(gamma*) = −0.015 (bar >= +0.03), and S grows
  MORE negative with gravity: +0.000, −0.015, −0.028, −0.043. Love and
  gravity interfere; they do not synergize. See Reading.
- **G3 — PASS, narrowly.** Mean cascade size 2.056 at gamma* (n = 12,653
  seed events; pooled over all events: 2.065), bar >= 2.0, margin +0.056.
  Distribution at gamma*: size 1: 22.0%, size 2: 49.6%, size 3: 28.4%
  (max 3 by construction — a seed has only two neighbours). 78.0% of
  seeds pull at least one neighbour. Per-seed means range 1.983–2.175.
- **G4 — PASS, narrowly.** Stabilized D 0.9809 at gamma* (sigma 0.00/0.05
  mean), bar >= 0.98, margin +0.0009. But 4/10 seeds are individually
  below the bar (0.9666, 0.9605, 0.9795, 0.9784), and gravity drags D even
  with no noise (seed 42: D = 0.9701 at sigma 0.00, frozen D* 0.9836). The
  guardrail holds on the mean and is already fraying.
- **G5 — FAIL.** Cascade size at gamma 0.02 minus at gamma 0: 2.069 −
  2.060 in the rounded table; unrounded diff +0.008 (2.0687 − 2.0602)
  (bar >= +0.5). [Display correction, 2026-12-08 (v0.3.0): the stated
  diff +0.008 is the unrounded value; the rounded table values subtract
  to 0.009. No measured value changed.] Flat across the grid (2.060,
  2.056, 2.053, 2.069). Gravity does not grow cascades. The eureka count
  itself FALLS with gravity (12,931 → 11,659), because P falls and fewer
  sites reach the 0.9 threshold.
- **G6 — FAIL, exactly.** S(0.40) − S(0.05) = −0.009 − (−0.009) = −0.000
  (bar >= +0.03). S is flat across disorder (−0.009, −0.015, −0.009):
  the synergy has no disorder shape at all, let alone the L6/C7 shape.

## Reading: why the failures failed

**Gravity is a compromise dial, not a meeting in the middle (G1).** The
competing mechanism written in the prereg is exactly what happened: gravity
pulls the source toward the world (chi = psi + 1.0), so theta moves away
from psi, the drive sin(theta − phi) shrinks, and the world relaxes back
toward chi. P falls by 0.050 across the grid while W rises by 0.042 — a
nearly 1:1 trade along the P–W line, sum −0.008. No joint order is created;
the operating point just slides along the tradeoff. The source's own D
falls with gamma too (0.9394 → 0.9149 at the main condition): the loop
cannot fully compensate a pull it was not built to resist.

**Gravity substitutes for love (G2, G6).** Look at the two halves of S.
Love's advantage — (P+W with anchor) minus (P+W without) — shrinks as
gravity grows: +0.091 at gamma 0, +0.076, +0.063, +0.048 at gamma 0.02.
Gravity helps the anchorless (overwrite) condition (+0.035 on P+W) and
barely moves the blend condition (−0.008). Mechanism: an anchorless world
is floppy, so a source that bends toward it settles the pair — the world
gains W (+0.080) faster than it loses P (−0.045). With the anchor already
holding W, gravity's pull mostly drags the source off psi. Gravity does
part of love's job, so love's marginal value falls — interference, S < 0,
monotonically more negative with gamma. And because the interference is
about the anchor, not about noise, it has no disorder gradient: S is flat
across sigma_w, so G6 fails exactly. The calibrator's product-rule lesson
repeats: two good levers need not be more than the sum of their parts —
here they are worth LESS than the sum.

**Cascades propagate, but only one step (G3, G5).** The cascade factor is
real: 78% of eurekas pull at least one neighbour, mean 2.06. But the
factor is flat in gamma (2.06 at every grid value) because cascade size is
set by background correlation — neighbours are coupled by kappa anyway —
not by the gravity-boosted drive. And the factor is capped at 3 by
construction: only immediate neighbours are counted, so a chain
(neighbour's neighbour) is invisible to the metric. G5's failure is a
fact about the metric as much as about the physics: gravity changes the
mean fidelity without changing propagation, and the count of eurekas
itself falls as P falls.

**Cascades alone shift the operating point (diagnostic).** Gamma 0 with
cascades ON vs v0.1.0 with cascades OFF: P 0.725 vs 0.704 (+0.021),
W 0.872 vs 0.890 (−0.018), sum +0.003. The x1.5 boost is extra drive, so
it pushes the world toward psi harder — more intention, less world, a
wash on the sum.

## What it means for the arc

- Projection works (v0.1.0), love works (C6), cascades propagate (G3) —
  but gravity does not add joint order, and love+gravity interfere. The
  "attraction" that helps is the anchor (love), not the mutual pull.
- The next experiment is still the one v0.1.0 named and never ran:
  coherence-gated projection — broadcast only while the source is steady
  — because C5 showed a time-averaged projection inherits the mean, and
  gravity did not rescue that. A natural v0.3.0 question alongside it:
  chained cascades (count neighbours-of-neighbours recursively), since
  the current factor caps propagation at one step by construction.

## Limits (restated)

Classical toy only. D, P, W are geometric overlaps, not consciousness or
experience. "Quantum projection" is a metaphor for a classical drive from
one ring to another. "Intention", "empathy", "love" are named toy
parameters (a target pattern, a state-dependent coupling, a blending
rule), not measured human qualities. "Gravity" is a coupling term
(gamma * sin(phi − theta)) between two rings of oscillators, not physical
gravity. A eureka is a threshold crossing (local cos >= 0.9), not a
discovery; a cascade is neighbour threshold crossings inside 20 ticks,
not a chain of insights. "World" is a second ring of oscillators, not a
place. No claim about real minds, brains, or living organisms. A FAIL is
a result about the toy.
