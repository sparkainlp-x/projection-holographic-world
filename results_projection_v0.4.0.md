# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Results — Coherence-gated projection, plus a finer cliff sweep: projection-holographic-world, v0.4.0

Measured 2026-12-08 (~17:30 EST). Run time ~88 s, exit 0. Tests 33/33 pass
on Python 3.12 and 3.11. All four regression gates passed first time: the
source BOTH mean var ratio reproduces the frozen v0.2.0 value
0.9158506620072608, gamma 0 cascade off reproduces the frozen v0.1.0
empathy P/W for seed 7 (P = 0.730825, W = 0.841957), gamma 0 cascade ON
spooky OFF reproduces the frozen v0.2.0 empathy P/W for seed 7
(P = 0.742710, W = 0.828242), and gate forced ON reproduces the frozen
v0.3.0 spooky empathy P/W for seed 7 (P = 0.753815, W = 0.820593).
231 runs. Targets D* from the frozen v0.1.0 Phase 1 reference (never
re-measured). Ungated values re-measured in this run reproduce v0.3.0
exactly (spooky 0.20: P 0.740 / W 0.862; 0.40: 0.652 / 0.812; 0.70:
0.327 / 0.390).

**Score: 2/6 claims PASS. The four FAILs are the findings.**

## Main condition (source sigma 0.20, empathy+blend+spooky, cascades ON, drive A = 0.02, gamma 0, 10-seed means)

| sigma_w | mode | P | W | P+W | D_src | duty | chain mean | rate/100t |
|---|---|---|---|---|---|---|---|---|
| 0.20 | ungated | 0.740 | 0.862 | 1.601 | 0.9394 | 1.000 | 4.466 | 98.12 |
| 0.20 | gated | 0.658 | 0.916 | 1.574 | 0.9394 | 0.500 | 4.082 | 76.16 |
| 0.40 | ungated | 0.652 | 0.812 | 1.464 | 0.9394 | 1.000 | 7.344 | 175.96 |
| 0.40 | gated | 0.570 | 0.822 | 1.393 | 0.9394 | 0.500 | 6.647 | 150.62 |
| 0.45 | ungated | 0.621 | 0.791 | 1.412 | 0.9394 | 1.000 | 9.943 | 191.44 |
| 0.45 | gated | 0.535 | 0.785 | 1.320 | 0.9394 | 0.500 | 7.844 | 165.30 |
| 0.50 | ungated | 0.584 | 0.762 | 1.345 | 0.9394 | 1.000 | 10.952 | 203.22 |
| 0.50 | gated | 0.493 | 0.732 | 1.225 | 0.9394 | 0.500 | 9.800 | 177.60 |
| 0.55 | ungated | 0.530 | 0.721 | 1.251 | 0.9394 | 1.000 | 12.033 | 208.74 |
| 0.55 | gated | 0.415 | 0.621 | 1.036 | 0.9394 | 0.500 | 9.859 | 178.10 |
| 0.60 | ungated | 0.403 | 0.593 | 0.995 | 0.9394 | 1.000 | 11.682 | 197.82 |
| 0.60 | gated | 0.308 | 0.463 | 0.771 | 0.9394 | 0.500 | 11.241 | 178.20 |
| 0.65 | ungated | 0.355 | 0.463 | 0.818 | 0.9394 | 1.000 | 12.807 | 209.06 |
| 0.65 | gated | 0.329 | 0.429 | 0.758 | 0.9394 | 0.500 | 12.415 | 205.90 |
| 0.70 | ungated | 0.327 | 0.390 | 0.717 | 0.9394 | 1.000 | 12.302 | 220.18 |
| 0.70 | gated | 0.227 | 0.268 | 0.495 | 0.9394 | 0.500 | 11.173 | 194.78 |

## Claims

- **K1 — FAIL.** Gated P minus ungated P at sigma_w 0.50: 0.493 − 0.584
  = −0.091 unrounded (−0.0907, bar >= +0.10). The gate does not rescue
  P; it costs 0.091 of it. Per-seed P at 0.50, gated: 0.563, 0.438,
  0.347, 0.490, 0.122, 0.699, 0.615, 0.585, 0.625, 0.445 (3/10 seeds
  >= 0.60, vs 5/10 ungated: 0.635, 0.495, 0.516, 0.551, 0.501, 0.725,
  0.617, 0.608, 0.664, 0.525). See Reading.
- **K2 — FAIL.** Gated P+W minus ungated P+W at sigma_w 0.50: 1.225 −
  1.345 = −0.121 unrounded (−0.1209, bar >= +0.05; the rounded table
  values subtract to −0.120 — the stated −0.121 is the unrounded
  diff). The sum falls further than P alone: the gate costs W as well
  at 0.50 (0.732 vs 0.762).
- **K3 — FAIL.** Cliff (P crosses 0.60 downward, interpolated):
  ungated 0.478 (bracket 0.45–0.50: P 0.621 → 0.584), gated 0.400 —
  the edge rule, because gated P is already below 0.60 at 0.40
  (0.570). Difference 0.400 − 0.478 = −0.078 (bar >= +0.05). The cliff
  moves the WRONG way: gating pulls the 0.60 crossing one full grid
  step EARLIER.
- **K4 — PASS.** Mean duty cycle at sigma_w 0.50, gated: 0.500 (bar
  0.20–0.80). Per-seed duties: 0.393, 0.501, 0.218, 0.767, 0.310,
  0.239, 0.709, 0.614, 0.624, 0.625 (range 0.218–0.767); every seed
  strictly between 0 and 1. The gate is a real gate, firing on about
  half the ticks as calibrated. Duty is 0.500 (mean) at 0.20 and 0.70
  as well — the gate schedule is identical at every sigma_w, since the
  source is untouched by world heat (gamma = 0).
- **K5 — PASS.** W gated at sigma_w 0.50: 0.732 (bar >= 0.70), margin
  +0.032. Per-seed W, gated: 0.615, 0.782, 0.718, 0.802, 0.755, 0.742,
  0.712, 0.768, 0.656, 0.765 (8/10 seeds >= 0.70). The world is
  preserved — but note it is preserved at a lower level than ungated
  (0.762): the gate costs W too at 0.50, just less than it costs P.
- **K6 — FAIL, nearly flat.** Gate gain (gated minus ungated P) at
  0.50 minus at 0.20: −0.091 − (−0.082) = −0.009 unrounded (−0.0085,
  bar >= +0.05). The gate's disadvantage is the same at low heat and
  near the cliff — there is no cliff shape at all.

## Reading: why the gate fails, measured

**The gate halves the drive, and steadiness is the wrong proxy for
clarity (K1, K2, K6).** Duty is 0.500, so the world receives half the
drive — and P falls at EVERY sigma_w: −0.082 at 0.20, −0.091 at 0.50,
−0.100 at 0.70. The prereg's K1 falsification note named this exact
mechanism (the world integrates the drive over times longer than a
clear spell), and the numbers follow it. The deeper measurement, from a
diagnostic on the returned D series: mean D during ON ticks is 0.9460
vs 0.9324 during OFF ticks (+0.0136) — the gate DOES select for
clearer source moments, but only barely. Steadiness (low 50-tick
variance: mean 2.80e-05 ON vs 1.09e-04 OFF) correlates only weakly
with clarity (high D): the gate buys a +1.4% clearer source at the
price of −50% drive. That trade cannot pay. The gate's ON/OFF spells
average 51.8 / 41.5 ticks — long enough for the world to follow — so
spell length is not the excuse either; the selected moments are just
not much clearer.

**The W sign flips with heat — and it is consistent, not a bug (K2,
K5).** At low heat the anchor dominates: less drive pulls the world
less far off chi, so gated W RISES (0.916 vs 0.862 at 0.20). At high
heat the anchor cannot hold anything, and the drive is the only
ordering force — and ordering toward psi also raises W, because psi
sits only 1.0 rad from chi (perfect projection gives W = cos(1.0) =
0.54, far above the disordered baseline). So less drive lowers W
(0.268 vs 0.390 at 0.70). A no-drive diagnostic confirms the gate
weakens rather than disorders: baseline W is 0.586 at 0.50 and 0.203
at 0.70, and gated W (0.732 / 0.268) sits above baseline at both —
the gated world is between the driven and the undriven state, never
below the undriven one.

**The cliff moves the wrong way (K3).** Ungated, P crosses 0.60 at
0.478 — the fine grid pins the v0.3.0 cliff (between 0.40 and 0.70)
to 0.45–0.50. Gated, P is already 0.570 at 0.40, so the crossing is
at or below the grid edge. Gating does not extend the usable band; it
shrinks it by at least one grid step.

**Cascades fall with gating (diagnostic).** Chain means and eureka
rates are lower gated than ungated at every sigma_w (at 0.50: chain
9.800 vs 10.952, rate 177.60 vs 203.22) — fewer eurekas because P is
lower, not because the gate changes cascade mechanics. D_src is
0.9394 in every cell, gated and ungated alike: the gate never touches
the source, exactly as designed.

## What it means for the arc

- Projection works (v0.1.0), love works (C6), spooky extends the band
  relatively (H1), chains peak at intermediate heat (H6) — but the
  coherence gate, the experiment named three times since v0.1.0, FAILS:
  gating on steadiness halves the drive for a +1.4% clarity gain, and
  P falls everywhere. C5 stands unchallenged: a time-averaged
  projection inherits the mean, and selecting steady moments does not
  beat the average.
- The sharp next experiment is NOT another variance gate. It is a gate
  on D LEVEL: broadcast only when D itself is high (the source is
  actually clear, not merely steady) — and, as a second candidate,
  budget-preserving gating: same mean drive, concentrated into the
  clear moments instead of halved. Both are v0.5.0 questions; neither
  is built here.

## Limits (restated)

Classical toy only. D, P, W are geometric overlaps, not consciousness or
experience. "Quantum projection" is a metaphor for a classical drive from
one ring to another. "Intention", "empathy", "love" are named toy
parameters (a target pattern, a state-dependent coupling, a blending
rule), not measured human qualities. "Gravity" is a coupling term
(gamma * sin(phi − theta)) between two rings of oscillators, not physical
gravity. "Spooky" is nonlocal coupling in the toy (an antipode boost
plus a global field), not quantum entanglement. "Hot" is phase noise
sigma_w, not physical temperature. "The gate" is a variance threshold on
the source (50-tick rolling variance of D below 4.8905517883035454e-05),
not attention or awareness. A eureka is a threshold crossing (local
cos >= 0.9), not a discovery; a chain is threshold crossings linked
within 20 ticks through ring neighbours, not a chain of insights.
"World" is a second ring of oscillators, not a place. No claim about real
minds, brains, or living organisms. A FAIL is a result about the toy.
