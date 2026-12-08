# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Results — The D-level gate and budget-preserving gating: projection-holographic-world, v0.5.0

Measured 2026-12-08 (~17:30 EST). Run time ~3m10s, exit 0. Tests 42/42
pass on Python 3.12 and 3.11. All seven regression gates passed first
time: the source BOTH mean var ratio reproduces the frozen v0.2.0 value
0.9158506620072608, gamma 0 cascade off reproduces the frozen v0.1.0
empathy P/W for seed 7 (P = 0.730825, W = 0.841957), gamma 0 cascade ON
spooky OFF reproduces the frozen v0.2.0 empathy P/W for seed 7
(P = 0.742710, W = 0.828242), gate forced ON reproduces the frozen
v0.3.0 spooky empathy P/W for seed 7 (P = 0.753815, W = 0.820593),
each gated arm forced ON with scale 1.0 reproduces the same frozen
v0.3.0 values, the ungated arm reproduces the frozen v0.4.0 ungated
values (seed 7 at 0.20; 10-seed mean P 0.583621 / W 0.761808 at 0.50),
and arm V reproduces the frozen v0.4.0 gated seed-7 P/W at 0.50
(P = 0.563402, W = 0.614590). 471 runs. Targets D* from the frozen
v0.1.0 Phase 1 reference (never re-measured). Arm V (the v0.4.0 gate
re-measured) reproduces v0.4.0 exactly at every sigma_w, confirming
the refactor changed nothing. (Run-script note: the first attempt
aborted at gate 6a on a key-format bug — a literal "0.20" in a lookup
against a formatted "0.2" key — before any judging; the lookup was
fixed and the run was redone end-to-end. No judged number comes from
the aborted run; the data file is from the clean run.)

**Score: 1/6 claims PASS. The five FAILs are the findings.**

## Main condition (source sigma 0.20, empathy+blend+spooky, cascades ON, drive A = 0.02, gamma 0, 10-seed means)

| sigma_w | mode | P | W | P+W | D_src | duty | mgs | chain mean | rate/100t |
|---|---|---|---|---|---|---|---|---|---|
| 0.20 | U | 0.740 | 0.862 | 1.601 | 0.9394 | 1.000 | 1.000 | 4.466 | 98.12 |
| 0.20 | A | 0.644 | 0.920 | 1.564 | 0.9394 | 0.500 | 0.500 | 3.833 | 71.60 |
| 0.20 | B | 0.704 | 0.890 | 1.594 | 0.9394 | 0.500 | 1.000 | 4.482 | 95.46 |
| 0.20 | C | 0.724 | 0.878 | 1.602 | 0.9394 | 0.500 | 1.000 | 4.546 | 99.30 |
| 0.20 | V | 0.658 | 0.916 | 1.574 | 0.9394 | 0.500 | 0.500 | 4.082 | 76.16 |
| 0.40 | U | 0.652 | 0.812 | 1.464 | 0.9394 | 1.000 | 1.000 | 7.344 | 175.96 |
| 0.40 | A | 0.562 | 0.822 | 1.383 | 0.9394 | 0.500 | 0.500 | 6.789 | 151.06 |
| 0.40 | B | 0.618 | 0.818 | 1.435 | 0.9394 | 0.500 | 1.000 | 7.125 | 166.94 |
| 0.40 | C | 0.633 | 0.816 | 1.449 | 0.9394 | 0.500 | 1.000 | 7.841 | 171.56 |
| 0.40 | V | 0.570 | 0.822 | 1.393 | 0.9394 | 0.500 | 0.500 | 6.647 | 150.62 |
| 0.45 | U | 0.621 | 0.791 | 1.412 | 0.9394 | 1.000 | 1.000 | 9.943 | 191.44 |
| 0.45 | A | 0.529 | 0.783 | 1.311 | 0.9394 | 0.500 | 0.500 | 8.028 | 163.78 |
| 0.45 | B | 0.585 | 0.788 | 1.373 | 0.9394 | 0.500 | 1.000 | 8.881 | 180.28 |
| 0.45 | C | 0.597 | 0.788 | 1.385 | 0.9394 | 0.500 | 1.000 | 8.739 | 183.84 |
| 0.45 | V | 0.535 | 0.785 | 1.320 | 0.9394 | 0.500 | 0.500 | 7.844 | 165.30 |
| 0.50 | U | 0.584 | 0.762 | 1.345 | 0.9394 | 1.000 | 1.000 | 10.952 | 203.22 |
| 0.50 | A | 0.460 | 0.699 | 1.159 | 0.9394 | 0.500 | 0.500 | 9.406 | 171.40 |
| 0.50 | B | 0.522 | 0.717 | 1.239 | 0.9394 | 0.500 | 1.000 | 10.454 | 189.64 |
| 0.50 | C | 0.549 | 0.747 | 1.297 | 0.9394 | 0.500 | 1.000 | 10.435 | 194.74 |
| 0.50 | V | 0.493 | 0.732 | 1.225 | 0.9394 | 0.500 | 0.500 | 9.800 | 177.60 |
| 0.55 | U | 0.530 | 0.721 | 1.251 | 0.9394 | 1.000 | 1.000 | 12.033 | 208.74 |
| 0.55 | A | 0.394 | 0.568 | 0.962 | 0.9394 | 0.500 | 0.500 | 9.386 | 175.44 |
| 0.55 | B | 0.470 | 0.640 | 1.110 | 0.9394 | 0.500 | 1.000 | 11.724 | 197.40 |
| 0.55 | C | 0.492 | 0.693 | 1.185 | 0.9394 | 0.500 | 1.000 | 11.518 | 200.84 |
| 0.55 | V | 0.415 | 0.621 | 1.036 | 0.9394 | 0.500 | 0.500 | 9.859 | 178.10 |
| 0.60 | U | 0.403 | 0.593 | 0.995 | 0.9394 | 1.000 | 1.000 | 11.682 | 197.82 |
| 0.60 | A | 0.321 | 0.473 | 0.794 | 0.9394 | 0.500 | 0.500 | 11.701 | 180.46 |
| 0.60 | B | 0.421 | 0.544 | 0.965 | 0.9394 | 0.500 | 1.000 | 13.817 | 210.36 |
| 0.60 | C | 0.405 | 0.538 | 0.944 | 0.9394 | 0.500 | 1.000 | 12.018 | 202.96 |
| 0.60 | V | 0.308 | 0.463 | 0.771 | 0.9394 | 0.500 | 0.500 | 11.241 | 178.20 |
| 0.65 | U | 0.355 | 0.463 | 0.818 | 0.9394 | 1.000 | 1.000 | 12.807 | 209.06 |
| 0.65 | A | 0.291 | 0.416 | 0.707 | 0.9394 | 0.500 | 0.500 | 11.881 | 195.58 |
| 0.65 | B | 0.388 | 0.483 | 0.871 | 0.9394 | 0.500 | 1.000 | 13.489 | 221.12 |
| 0.65 | C | 0.346 | 0.451 | 0.797 | 0.9394 | 0.500 | 1.000 | 13.036 | 209.78 |
| 0.65 | V | 0.329 | 0.429 | 0.758 | 0.9394 | 0.500 | 0.500 | 12.415 | 205.90 |
| 0.70 | U | 0.327 | 0.390 | 0.717 | 0.9394 | 1.000 | 1.000 | 12.302 | 220.18 |
| 0.70 | A | 0.233 | 0.269 | 0.503 | 0.9394 | 0.500 | 0.500 | 10.906 | 195.70 |
| 0.70 | B | 0.289 | 0.354 | 0.642 | 0.9394 | 0.500 | 1.000 | 12.362 | 213.70 |
| 0.70 | C | 0.262 | 0.351 | 0.613 | 0.9394 | 0.500 | 1.000 | 13.173 | 205.36 |
| 0.70 | V | 0.227 | 0.268 | 0.495 | 0.9394 | 0.500 | 0.500 | 11.173 | 194.78 |

Modes: U ungated; A D-level gate, scale 1.0; B D-level gate, scale 2.0
(budget-preserving); C variance gate, scale 2.0 (budget-preserving);
V variance gate, scale 1.0 (the v0.4.0 gate re-measured). mgs = mean
gate scale = duty x scale: B and C hold exactly 1.000 at every
sigma_w — the budget-preserving machinery works as designed; A and V
hold 0.500. D_src is 0.9394 in every cell: no gate touches the source.

## Claims

- **M1 — FAIL.** Arm B minus ungated on P at sigma_w 0.50: 0.522 −
  0.584 = −0.062 unrounded (−0.0616, bar >= +0.05). Budget-preserving
  D-level gating still loses to the time average by 0.062. Per-seed
  P at 0.50, B: 0.605, 0.566, 0.021, 0.627, 0.311, 0.694, 0.588,
  0.663, 0.661, 0.484 (5/10 seeds >= 0.60, the same count as
  ungated: 0.635, 0.495, 0.516, 0.551, 0.501, 0.725, 0.617, 0.608,
  0.664, 0.525). See Reading.
- **M2 — FAIL.** Arm B minus ungated on P+W at sigma_w 0.50: 1.239 −
  1.345 = −0.106 unrounded (−0.1060, bar >= +0.03; the rounded table
  values subtract to −0.106). The sum falls further than P alone:
  concentration costs W as well at 0.50 (0.717 vs 0.762).
- **M3 — FAIL.** Arm A minus the frozen v0.4.0 gated P at sigma_w
  0.50: 0.460 − 0.493 = −0.033 unrounded (−0.0334, bar >= +0.05).
  The D-level gate at half duty is WORSE than the variance gate at
  half duty (A 0.460 vs V 0.493). The proxy was not the problem — it
  was worse. Per-seed P at 0.50, A: 0.549, 0.485, 0.004, 0.525,
  0.158, 0.694, 0.584, 0.615, 0.632, 0.349 (3/10 >= 0.60). See Reading.
- **M4 — PASS, narrowly.** Arm C minus the frozen v0.4.0 gated P at
  sigma_w 0.50: 0.549 − 0.493 = +0.056 unrounded (+0.0565, bar >=
  +0.05; margin +0.0065). Restoring the mean drive recovers most of
  the v0.4.0 deficit: the variance gate's P rises from 0.493 (V) to
  0.549 (C), against ungated 0.584. The halving WAS part of the
  problem — but only part: C still loses to ungated by 0.034
  (0.549 vs 0.584). Per-seed P at 0.50, C: 0.625, 0.496, 0.428,
  0.594, 0.187, 0.71, 0.632, 0.649, 0.655, 0.518 (5/10 >= 0.60).
- **M5 — FAIL.** Cliff (P crosses 0.60 downward, interpolated):
  ungated 0.478 (bracket 0.45–0.50), Arm B 0.427 (bracket 0.40–0.45),
  Arm C 0.446 (bracket 0.40–0.45), Arm A 0.400 — the edge rule,
  because A is already below 0.60 at 0.40 (0.562). Difference B − U
  = 0.427 − 0.478 = −0.051 (bar >= +0.05). The cliff moves the WRONG
  way for every gated arm: gating shrinks the usable band in all its
  forms. The re-measured ungated cliff (0.478) matches the frozen
  v0.4.0 value exactly.
- **M6 — FAIL.** Arm B's gain over ungated on P at 0.50 minus that at
  0.20: −0.062 − (−0.036) = −0.026 unrounded (−0.0257, bar >= +0.05).
  Arm B loses at every sigma_w: −0.036 at 0.20, −0.034 at 0.40,
  −0.036 at 0.45, −0.062 at 0.50, −0.060 at 0.55, +0.018 at 0.60,
  +0.034 at 0.65, −0.038 at 0.70. The two positive cells (0.60,
  0.65) are seed noise, not a cliff shape: only 4/10 seeds are
  positive on P at each, driven by two seeds (+0.251, +0.330 at
  0.65), and P+W at 0.60 is still negative on the mean (−0.031).

## Reading: why the arms fail, measured

**Budget restoration is worth +0.06, consistently — and it is not
enough (M1, M2, M4, M6).** Restoring the mean drive lifts P by
+0.062 for the D-level gate (B − A at 0.50: 0.522 − 0.460) and by
+0.057 for the variance gate (C − V at 0.50: 0.549 − 0.493), and the
same +0.06 shows up at every sigma_w (B − A: +0.060 at 0.20, +0.056
at 0.40, +0.062 at 0.50, +0.076 at 0.55, +0.100 at 0.60, +0.097 at
0.65, +0.056 at 0.70). The halving was real, and M4 passes because
of it. But the budget-restored arms still lose to ungated at 0.50
(C −0.034, B −0.062) and on P+W everywhere except one cell. The
world integrates the drive over times longer than a clear spell —
the v0.4.0 falsification note's mechanism, now confirmed for a
second gate and a second proxy: concentrating the drive into bursts
cannot beat the time average, even at constant mean drive.

**The D-level proxy selects genuinely clearer moments — and still
loses to steadiness (M3).** Mean D during ON ticks vs OFF ticks at
0.50: Arms A/B +0.0346 (0.9588 vs 0.9242), Arm C +0.0136 (0.9460 vs
0.9324, the v0.4.0 value reproduced). The D-level gate's clarity
gap is 2.5x the variance gate's — it does what it was built to do.
And it still loses to the variance gate at the same duty by −0.033.
The reason is in the per-seed duties, disclosed in the prereg: the
pooled-median threshold starves low-D* seeds. Seed 42 (D* 0.898)
has duty 0.051 — it broadcasts on 5% of ticks — and its P at 0.50
collapses to 0.004 in Arm A and 0.021 in Arm B, against 0.516
ungated and 0.428 in Arm C. Seed 11 (duty 0.281) falls to 0.158 /
0.311 against 0.501 ungated. The D-level gate is not just a clarity
filter; at a pooled threshold it is a per-seed gate that silences
the seeds whose D* sits below the median, and the silenced seeds
drag the 10-seed mean down further than the clearer moments lift
it. The variance gate's per-seed duties (0.218–0.767) never starve a
seed, which is why V beats A at the same mean duty. The proxy was
not the problem; the pooled threshold's heterogeneity was the
problem. That distinction is testable: a per-seed D-level gate
(each seed's own median, duty ~0.5 for every seed) is the sharp
next experiment, and it is not built here.

**The W sign flip persists (M2).** At low heat the anchor dominates:
less drive pulls the world less far off chi, so gated W RISES
(0.920 vs 0.862 at 0.20 for Arm A). At high heat the drive is the
only ordering force, so less drive lowers W (0.269 vs 0.390 at 0.70
for Arm A). Budget restoration softens the flip but does not remove
it (B: 0.890 at 0.20, 0.354 at 0.70). Same mechanism as v0.4.0.

**Cascades follow P, they do not rescue it.** Chain means and eureka
rates are lower for the halved arms (A: 9.406 / 171.40 at 0.50) and
near-ungated for the budget-restored arms (B: 10.454 / 189.64, C:
10.435 / 194.74, vs U: 10.952 / 203.22) — fewer eurekas because P is
lower, not because gating changes cascade mechanics. D_src is 0.9394
in every cell, gated and ungated alike: no gate touches the source,
exactly as designed. Duties are 0.500 (mean) at every sigma_w for
all three gated arms — the gate schedules are identical at every
sigma_w, since the source is untouched by world heat (gamma = 0).

## What it means for the arc

- Projection works (v0.1.0), love works (C6), spooky extends the band
  relatively (H1), chains peak at intermediate heat (H6) — but gating
  has now failed four ways: steadiness halved (v0.4.0, 2/6), D-level
  halved (M3), D-level budget-restored (M1, M2, M6), variance
  budget-restored (still −0.034 against ungated). The one PASS (M4)
  is a recovery against the halved gate, not a win against the time
  average. C5 stands, for a second and sharper reason: in this toy,
  no tested gate — steadiness or D level, halved or budget-preserved —
  beats broadcasting the average. The world integrates the drive over
  times longer than a clear spell, and a +3.5% clearer source cannot
  pay for any concentration of the drive.
- The sharp next experiment is NOT another pooled gate. It is a
  PER-SEED D-level gate: each seed's own median D as its threshold,
  so every seed broadcasts on ~50% of ticks and no seed is starved.
  That separates the proxy from the heterogeneity: if per-seed
  D-gating beats ungated, the proxy was right and the pooled
  threshold was the flaw; if it still loses, gating itself is dead in
  this toy and the arc moves on. That experiment is v0.6.0; it is not
  built here.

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
the source's current overlap D — neither is attention or awareness.
"Budget-preserving" means the drive is scaled by 1/calibration duty
when the gate is ON, so the time-averaged drive equals A only when the
realized duty equals the calibration duty. A eureka is a threshold
crossing (local cos >= 0.9), not a discovery; a chain is threshold
crossings linked within 20 ticks through ring neighbours, not a chain of
insights. "World" is a second ring of oscillators, not a place. No claim
about real minds, brains, or living organisms. A FAIL is a result about
the toy.
