# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Results — Feed-forward with the empathy shape restored on the cascade boosts only: projection-holographic-world, v0.9.0

Measured 2026-12-08 (~20:21 EST). Run time ~2m17 s, exit 0. Tests 69/69
pass on Python 3.12 and 3.11. All eleven regression gates passed first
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
(gate 11, NEW: 10-seed mean P = 0.658876 / W = 0.622898 and seed-7
P = 0.702842 / W = 0.500284 at 0.50), arm V reproduces the frozen
v0.4.0 gated seed-7 P/W at 0.50 (P = 0.563402, W = 0.614590), the
pooled-threshold run reproduces the frozen v0.5.0 Arm B values
(10-seed mean P = 0.522016 / W = 0.717419 and seed-7 P = 0.605443 /
W = 0.650172 at 0.50), and the ungated arm reproduces the frozen
v0.4.0 ungated values (seed 7 at 0.20; 10-seed mean P 0.583621 /
W 0.761808 at 0.50) while the re-measured F arm reproduces the frozen
v0.8.0 Arm F 10-seed mean at 0.50 (gate 6c). 342 runs. Targets D*
from the frozen v0.1.0 Phase 1 reference (never re-measured).

**Score: 4/6 claims PASS. The hybrid keeps the P win, recovers half
the W bill, and ties ungated on the joint order — while the mechanism
it was built on (throttling the cascades) does not fire.**

## Main condition (source sigma 0.20, spooky+blend, cascades ON, drive A = 0.02, gamma 0, 10-seed means)

| sigma_w | mode | P | W | P+W | L | D_src | chain mean | rate/100t |
|---|---|---|---|---|---|---|---|---|
| 0.20 | U | 0.740 | 0.862 | 1.601 | 0.722 | 0.9394 | 4.466 | 98.12 |
| 0.20 | F | 0.835 | 0.839 | 1.674 | 0.803 | 0.9394 | 6.304 | 158.66 |
| 0.20 | H | 0.821 | 0.844 | 1.666 | 0.792 | 0.9394 | 6.166 | 149.16 |
| 0.40 | U | 0.652 | 0.812 | 1.464 | 0.628 | 0.9394 | 7.344 | 175.96 |
| 0.40 | F | 0.756 | 0.742 | 1.498 | 0.725 | 0.9394 | 9.577 | 224.32 |
| 0.40 | H | 0.727 | 0.770 | 1.497 | 0.698 | 0.9394 | 9.056 | 211.70 |
| 0.45 | U | 0.621 | 0.791 | 1.412 | 0.596 | 0.9394 | 9.943 | 191.44 |
| 0.45 | F | 0.705 | 0.683 | 1.388 | 0.671 | 0.9394 | 11.713 | 230.34 |
| 0.45 | H | 0.695 | 0.741 | 1.435 | 0.665 | 0.9394 | 11.601 | 225.86 |
| 0.50 | U | 0.584 | 0.762 | 1.345 | 0.559 | 0.9394 | 10.952 | 203.22 |
| 0.50 | F | 0.659 | 0.623 | 1.282 | 0.636 | 0.9394 | 13.367 | 239.26 |
| 0.50 | H | 0.652 | 0.697 | 1.349 | 0.625 | 0.9394 | 14.199 | 236.76 |
| 0.55 | U | 0.530 | 0.721 | 1.251 | 0.506 | 0.9394 | 12.033 | 208.74 |
| 0.55 | F | 0.599 | 0.571 | 1.169 | 0.578 | 0.9394 | 15.310 | 245.74 |
| 0.55 | H | 0.600 | 0.642 | 1.242 | 0.579 | 0.9394 | 14.353 | 242.86 |
| 0.60 | U | 0.403 | 0.593 | 0.995 | 0.381 | 0.9394 | 11.682 | 197.82 |
| 0.60 | F | 0.508 | 0.512 | 1.020 | 0.481 | 0.9394 | 15.708 | 240.86 |
| 0.60 | H | 0.497 | 0.525 | 1.023 | 0.470 | 0.9394 | 15.294 | 238.08 |
| 0.65 | U | 0.355 | 0.463 | 0.818 | 0.334 | 0.9394 | 12.807 | 209.06 |
| 0.65 | F | 0.410 | 0.413 | 0.823 | 0.389 | 0.9394 | 14.868 | 229.70 |
| 0.65 | H | 0.406 | 0.429 | 0.835 | 0.381 | 0.9394 | 15.758 | 233.76 |
| 0.70 | U | 0.327 | 0.390 | 0.717 | 0.310 | 0.9394 | 12.302 | 220.18 |
| 0.70 | F | 0.326 | 0.320 | 0.645 | 0.313 | 0.9394 | 13.678 | 224.86 |
| 0.70 | H | 0.344 | 0.327 | 0.671 | 0.321 | 0.9394 | 12.845 | 228.26 |

Modes: U ungated (empathy allocation, drive weighted by the world's
local disorder); F phase-locked broadcast (blind allocation, uniform
drive A toward the source's live phase theta_j at every site); H
hybrid (uniform base as F, cascade boosts weighted by the target
site's live disorder, mean targeted multiplier 1.5 by construction).
L = source–world phase lock, mean cos(theta_j − phi_j) over the
measure window. D_src is 0.9394 in every cell: no arm touches the
source.

## Claims

- **S1 — PASS.** Hybrid minus ungated on P at sigma_w 0.50: 0.652 −
  0.584 = +0.069 unrounded (+0.068740, bar >= +0.05). The P gain
  survives the throttled boosts — H keeps 92% of F's +0.075.
  Per-seed P at 0.50: H 0.689, 0.578, 0.614, 0.630, 0.551, 0.789,
  0.683, 0.691, 0.728, 0.571 (7/10 >= 0.60, against F 8/10 and
  ungated 5/10). Per-seed H − U on P at 0.50: +0.054, +0.084,
  +0.098, +0.079, +0.050, +0.064, +0.066, +0.083, +0.064, +0.046 —
  ALL 10 seeds positive, the first arm in the arc with no losing
  seed on the decisive claim (F lost seed 31 by −0.049).
- **S2 — FAIL.** Hybrid minus ungated on P+W at sigma_w 0.50: 1.349 −
  1.345 = +0.004 unrounded (+0.003912, bar >= +0.03). The joint
  order does not rise: the P gain (+0.069) is almost exactly
  cancelled by the remaining W loss (−0.065). The hybrid ties
  ungated on the sum. The P+W gap per sigma_w: +0.064 at 0.20,
  +0.032 at 0.40, +0.024 at 0.45, +0.004 at 0.50, −0.009 at 0.55,
  +0.027 at 0.60, +0.018 at 0.65, −0.046 at 0.70 — positive at low
  and mid heat except the 0.50 tie and 0.55, negative at the melt.
  Against F, H wins the sum by +0.068 at 0.50 (1.349 vs 1.282) and
  at 6/8 grid points (all except 0.20 and 0.40, where it ties at
  −0.008 and −0.001).
- **S3 — PASS.** Hybrid W minus frozen Arm F W at sigma_w 0.50:
  0.697 − 0.623 = +0.074 unrounded (+0.074081, bar >= +0.05). The W
  cost shrinks by more than half: F's W bill against ungated was
  −0.139; H's is −0.065. The W recovery vs F is positive at every
  sigma_w (+0.006 at 0.20, +0.028 at 0.40, +0.058 at 0.45, +0.074
  at 0.50, +0.071 at 0.55, +0.013 at 0.60, +0.016 at 0.65, +0.008
  at 0.70) and on ALL 10 seeds at 0.50 (+0.010 to +0.157). The
  recovery is systematic, not seed noise.
- **S4 — PASS, narrowly.** Hybrid P at sigma_w 0.50 = 0.652
  unrounded (0.652361, bar >= 0.65). The band Q3 opened is held —
  but the margin is +0.002, narrower than Q3's +0.009. 7/10 seeds
  clear 0.60 (seeds 21, 11 and 31 below: 0.578, 0.551, 0.571).
- **S5 — PASS.** Cliff (P crosses 0.60 downward, interpolated):
  ungated 0.4781197 (bracket 0.45–0.50), Arm F 0.5488126 (bracket
  0.50–0.55), hybrid 0.5501634 (bracket 0.55–0.60). Difference
  H − U = +0.072 unrounded (+0.0720437, bar >= +0.05). The
  re-measured ungated cliff (0.478) matches the frozen v0.4.0–v0.8.0
  value exactly, and the re-measured F cliff (0.549) matches the
  frozen v0.8.0 value. Note the bracket: H's P at 0.55 is 0.600336,
  a hair above the 0.60 threshold — but the cliff value is stable
  either way, because the interpolation is continuous across the
  threshold (had the 0.55 cell sat just below 0.60, the cliff would
  be ≈0.549, the same to the second decimal).
- **S6 — FAIL.** Hybrid eureka rate at sigma_w 0.50: 236.76 per 100
  ticks, against the bar of 10% below frozen F's 239.26 (<=
  215.334). The rate falls by only −2.50, −1.0% (ratio 0.9896).
  The rate gap H − F per sigma_w: −9.50 at 0.20 (−6.0%), −12.62 at
  0.40 (−5.6%), −4.48 at 0.45, −2.50 at 0.50, −2.88 at 0.55, −2.78
  at 0.60, +4.06 at 0.65 (+1.8%), +3.40 at 0.70 (+1.5%). The
  empathy-weighted boosts do NOT throttle the cascades in count —
  at high heat they raise the rate. The mechanism reading is wrong,
  and S6's failure is the finding.

## Reading: the W recovery comes from redistribution, not throttling (S2, S3, S6)

**The boosts are not throttled in count — they are redistributed in
amplitude (S6, S3).** The mean targeted multiplier is exactly 1.5
by construction (diagnostic: 1.500000 at every sigma_w), but the
realized disorder weights q span [0.000, 11.866] at 0.50 — some
boosted sites get q ≈ 0 (multiplier ≈ 1.0, i.e. no boost at all)
and some get q ≈ 11.9 (multiplier ≈ 6.9). The boosts are
concentrated onto the most disordered sites. The eureka rate
barely moves at 0.50 (−1.0%) and rises at high heat, yet W
recovers +0.074 — so the recovery cannot come from fewer eurekas.
It comes from WHERE the boost lands: ordered sites, which the
uniform drive used to drag off chi at full amplitude, are now
spared (q ≈ 0), while disordered sites — already far from chi —
absorb the extra amplitude. The W cost of a boost is paid where
the world is ordered, not where it is disordered. The rate is set
by the uniform base pushing sites over the 0.9 threshold, not by
the boosts: the boosts are a second-order effect on the count, and
a first-order effect on W. The prereg's mechanism ("throttle the
cascades") is therefore wrong in its predicted form, and S6's
failure says so — while S3's pass says the W bill is still
sensitive to the boost shape. Both are kept.

**The W bill is split, not structural to one place (S2, S3).** The
frozen decision rule's middle branch says the W cost lives in the
base drive, not in the boosts. The measurement refines that: the
boosts carry about half the bill (S3: +0.074 of F's −0.139
recovered) and the base drive carries the rest (H still loses
−0.065 W to ungated). Throttling the boosts bought 0.074 W for
0.007 P — an 11:1 trade in favour of W — yet the joint order
still ties ungated (+0.004), because F's sum was −0.064 and H
improved it by +0.068. The hybrid is a strictly better arm than F
on P+W at 6/8 grid points, and it ties U on the sum while winning
P by +0.069. The remaining W bill (−0.065) is what the base drive
costs, and it is what the smaller-A candidate must address.

**The hybrid fixes seed 31 (S1).** Seed 31 was the only seed where
F lost P to ungated (−0.049) and the only seed where F locked
worse (−0.048). Under H, seed 31 gains +0.046 P over ungated
(0.571 vs 0.525) and locks better (+0.044), and H beats F on P
for seed 31 by +0.095 — the largest H−F P gain of any seed. The
per-seed H − F P gaps are negative on 7/10 seeds (−0.012 to
−0.045) and positive on 3 (seed 13 +0.030, seed 29 +0.005, seed
31 +0.095): the P cost of throttling is concentrated on the
seeds where F was strongest, and the W recovery is spread across
all 10 (H − F W positive on every seed, +0.010 to +0.157).

**The lock still carries the gain, per seed (diagnostic).** The mean
lock gap H − U at 0.50 is +0.066 (F − U +0.077), and the per-seed
lock gap and per-seed P gain correlate at r = 0.9185 for H (F:
0.8910) — the highest correlation in the arc. All 10 seeds are
positive on both ΔL and ΔP for H (ΔL +0.044 to +0.114, ΔP +0.046
to +0.098). The lock gap per sigma_w for H tracks F's closely
(+0.070 at 0.20, +0.069 at 0.40, +0.069 at 0.45, +0.066 at 0.50,
+0.073 at 0.55, +0.089 at 0.60, +0.047 at 0.65, +0.011 at 0.70)
and collapses at the melt, as before.

**Chains run longer with fewer eurekas at 0.50 (diagnostic).** H's
chain mean at 0.50 is 14.199 vs F's 13.367 (+6%) while its rate
is 1% lower — each event pulls more neighbours. The concentrated
boosts (up to ~7x) on disordered sites pull their neighbours over
threshold more effectively, so chains lengthen even as the event
count falls. At 0.20 and 0.55 the chains shorten (6.166 vs 6.304;
14.353 vs 15.310), so the effect is not uniform across heat — it
is strongest at the cliff, where the disordered sites are the
ones that chain.

## Decision rule: the middle branch fires — smaller uniform drive next

S2 failed but S1 passed, so the prereg's decision rule fires the
middle branch: **the W bill is structural to the uniform drive
and the next candidate is the smaller uniform drive (A < 0.02),
named here and NOT built here.** With the refinement the
measurement forces: the bill is split — the boosts carry about
half (S3 recovered +0.074) and the base drive carries the rest
(−0.065 remains). A smaller A scales BOTH: the base drag falls
linearly with A, and the boost amplitude falls with it (the
boosts multiply the base). The P gain has +0.019 of margin above
the +0.05 bar at A = 0.02 (H: +0.069), so a reduced A might keep
S1 while fixing S2 — that is the v0.10.0 question. The second
candidate, if smaller A fails: a stronger disorder weight on the
boosts (a steeper q than the linear empathy shape), since the
11:1 W-for-P trade says the boost shape is a lever worth pulling
harder. The scoreboard across versions is now v0.1.0 5/7, v0.2.0
2/6, v0.3.0 5/6, v0.4.0 2/6, v0.5.0 1/6, v0.6.0 1/6, v0.7.0 0/6,
v0.8.0 3/6, v0.9.0 4/6 — the best score since v0.3.0, and the
first version to beat ungated on P while recovering more than
half the W bill it cost.

## What it means for the arc

- Projection works (v0.1.0), love works (C6), spooky extends the band
  relatively (H1), chains peak at intermediate heat (H6) — and now
  the feed-forward works on P (Q1), breaks the band (Q3) and moves
  the cliff right (Q4), and the hybrid keeps the P win (S1), holds
  the band (S4) and the cliff (S5), while recovering 53% of the W
  bill (S3). C5 stands, for a sixth and different reason: in this
  toy, no redistribution of the drive over time beats broadcasting
  the average — but redistributing it over SITES, from
  disorder-weighted to uniform, does, and restoring the disorder
  weight on the boosts only keeps most of the gain while paying
  back half the W cost.
- The joint order is the binding constraint now, not P: H ties
  ungated on P+W (+0.004) while winning P by +0.069. The arc's
  next question is whether a smaller uniform drive keeps the P
  win while closing the remaining −0.065 W gap — the drive
  amplitude, not the allocation shape, is the remaining lever.
- The lock L is a real mechanism, not a label: per-seed ΔL and ΔP
  correlate at r = 0.92 for H, the highest in the arc, and every
  seed is positive on both. The mean lock gap missed no bar this
  version (no lock claim was frozen for v0.9.0), but the per-seed
  evidence keeps saying the lock carries the gain.
- The one FAIL that matters most is S6, not S2: the rate mechanism
  was wrong. The cascades are not throttled by weighting the
  boosts — they are redistributed, and the rate is set by the
  uniform base. Any future tuning of the boost shape must be
  judged on W, not on the rate.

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
and not a claim that the world "listens" to anything. The lock L is
mean cos(theta_j − phi_j) over the measure window — a geometric phase
relation between two rings, not a measurement of any mind following
anything. A eureka is a threshold crossing (local cos >= 0.9), not a
discovery; a chain is threshold crossings linked within 20 ticks
through ring neighbours, not a chain of insights. "World" is a second
ring of oscillators, not a place. No claim about real minds, brains,
or living organisms. A FAIL is a result about the toy.
