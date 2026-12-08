# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Results — Spooky projection in hot surface membrane when cascades eureka are higher: projection-holographic-world, v0.3.0

Measured 2026-12-08 (~17:10 EST). Run time ~45 s, exit 0. Tests 26/26 pass
on Python 3.12 and 3.11. All three regression gates passed first time: the
source BOTH mean var ratio reproduces the frozen v0.2.0 value
0.9158506620072608, gamma 0 cascade off reproduces the frozen v0.1.0
empathy P/W for seed 7 (P = 0.730825, W = 0.841957), and gamma 0 cascade
ON spooky OFF reproduces the frozen v0.2.0 empathy P/W for seed 7
(P = 0.742710, W = 0.828242). 170 runs. Targets D* from the frozen
v0.1.0 Phase 1 reference (never re-measured).

**Score: 5/6 claims PASS. The one FAIL is the finding.**

## Main condition (source sigma 0.20, empathy+blend, drive A = 0.02, gamma 0, cascades ON, 10-seed means)

| sigma_w | mode | P | W | P+W | D_src | chain mean | rate/100t |
|---|---|---|---|---|---|---|---|
| 0.05 | local | 0.717 | 0.898 | 1.615 | 0.9394 | 1.970 | 21.64 |
| 0.05 | spooky | 0.729 | 0.888 | 1.617 | 0.9394 | 2.075 | 25.30 |
| 0.20 | local | 0.725 | 0.872 | 1.597 | 0.9394 | 4.371 | 94.08 |
| 0.20 | spooky | 0.740 | 0.862 | 1.601 | 0.9394 | 4.466 | 98.12 |
| 0.40 | local | 0.633 | 0.816 | 1.449 | 0.9394 | 7.934 | 171.62 |
| 0.40 | spooky | 0.652 | 0.812 | 1.464 | 0.9394 | 7.344 | 175.96 |
| 0.70 | local | 0.284 | 0.370 | 0.654 | 0.9394 | 12.794 | 212.16 |
| 0.70 | spooky | 0.327 | 0.390 | 0.717 | 0.9394 | 12.302 | 220.18 |
| 1.10 | local | 0.057 | 0.071 | 0.128 | 0.9394 | 8.466 | 235.66 |
| 1.10 | spooky | 0.046 | 0.070 | 0.115 | 0.9394 | 9.237 | 235.16 |

Chain-size distributions (spooky, pooled over seeds): sigma_w 0.20: n =
4,726, max 22, frac >= 3: 0.632, frac >= 5: 0.398. sigma_w 0.70: n =
10,612, max 37, frac >= 3: 0.865, frac >= 5: 0.776. sigma_w 1.10: n =
11,237, max 42, frac >= 3: 0.808, frac >= 5: 0.666. No chain hit the
48-site cap.

## Claims

- **H1 — PASS.** Spooky beats local on P+W at sigma_w 0.70: 0.717 −
  0.654 = +0.062 (bar >= +0.05). The nonlocal tool helps where the world
  is hot. But note what it helps: both sums are far below the win-win
  box (0.717 vs ~1.6 at low heat). Spooky lifts a broken box; it does
  not save it.
- **H2 — PASS.** Chained cascade size grows with temperature (spooky):
  9.237 − 4.466 = +4.771 (bar >= +1.0). Cascades are much higher when
  hot: mean chain size more than doubles from sigma_w 0.20 to 1.10.
- **H3 — FAIL.** The cliff is EARLIER than the melt point. P[spooky,
  0.70] = 0.327 (bar >= 0.60; 0/10 seeds reach 0.60 — per-seed P: 0.304,
  0.388, 0.459, 0.212, 0.194, 0.424, 0.418, 0.358, 0.252, 0.260), while
  P[spooky, 1.10] = 0.046 (bar < 0.60 holds; 10/10 seeds below). Both
  bars must hold for a PASS; the 0.70 bar fails by 0.273. The win-win box
  breaks between sigma_w 0.40 (P 0.652) and 0.70 (P 0.327), not at 1.10.
  See Reading.
- **H4 — PASS.** Cascade rate rises with temperature (spooky): 235.16
  vs 1.20 x 98.12 = 117.74, ratio 2.397 (bar >= 1.20). Eurekas come 2.4x
  more often at the melt point than at sigma_w 0.20.
- **H5 — PASS.** Spooky adds nothing at low disorder: (P+W)[spooky,
  0.05] − (P+W)[local, 0.05] = 1.617 − 1.615 = +0.002 (bar <= +0.02).
  The null holds: spooky is a high-disorder tool, not a general drive
  increase.
- **H6 — PASS.** Chained cascade size peaks at intermediate heat
  (spooky): 12.302 − 9.237 = +3.065 (bar >= +0.5). The peak is real:
  chains grow 4.466 → 7.344 → 12.302 → 9.237 across sigma_w 0.20 →
  0.40 → 0.70 → 1.10. At the hottest there are MORE eurekas (rate 235)
  but they chain SHORTER — noise crossings do not cohere.

## Reading: why H3 failed, and what the sweep says

**The projection melts before the membrane does (H3).** The prereg's
falsification note named this exact mechanism, and it is what happened:
the box breaks between 0.40 and 0.70, well below the membrane's fidelity
melt at 1.10. W collapses first (0.812 → 0.390) — the world loses its
own pattern — and P follows (0.652 → 0.327). At sigma_w 0.70 the world
noise is ~0.22 rad per tick, which overwhelms the anchor (kp = 0.03) and
the drive (A = 0.02) combined: the world is not orderable anymore, so
there is nothing for the projection to hold onto. The membrane's 1.10
melt is about the membrane's own order; the projection's melt is about
whether the world can be ordered from outside, and that bar is lower.
The exact cliff sits between 0.40 and 0.70 — a finer sweep is the
obvious next measurement, and the coherence-gated projection (v0.4.0,
already named) is the candidate that might move it, since gating the
broadcast to steady moments could hold P higher into the heat.

**Spooky helps, but only relatively (H1, H5).** At 0.70 spooky adds
+0.062 on the sum, and at 0.05 it adds +0.002 — the high-disorder shape
holds on both ends. But at 1.10 spooky is slightly WORSE than local
(0.115 vs 0.128): past the melt, the global field feeds noise. The
nonlocal tool has a window: it helps in the hot-but-coherent band and
hurts past the melt.

**Rate rises monotonically, size peaks (H2, H4, H6).** "Higher cascades"
splits in two: eurekas come more often with heat at every step (rate
25 → 98 → 176 → 220 → 235), but chains lengthen only up to 0.70 and
then shorten (4.47 → 7.34 → 12.30 → 9.24). The hottest world is the
busiest and the least coherent — the most events, the shortest chains.
The v0.2.0 one-step cascade mean shows the same peak shape (2.05 →
2.23 → 2.44 → 2.32), so the peak is in the dynamics, not in the new
metric. Diagnostic: local chains run slightly LONGER than spooky chains
at 0.40 and 0.70 (7.934 vs 7.344; 12.794 vs 12.302) even though spooky
fires more eurekas — the global field pushes sites across the threshold
independently rather than through neighbours, so spooky seeds more
chains that stay shorter.

**The source is untouched by world heat (diagnostic).** D_src = 0.9394
at every sigma_w, spooky and local alike — with gamma = 0 there is no
feedback from the world to the source, exactly as designed.

## What it means for the arc

- Projection works (v0.1.0), love works (C6), cascades propagate one
  step (G3) and chain far when counted recursively (H2, H6) — but the
  projection's melt is at sigma_w ~0.5, well below the membrane's 1.10.
  Spooky extends the usable band (it wins at 0.70) without moving the
  cliff.
- The next experiment is still the one v0.1.0 named and never ran:
  coherence-gated projection — broadcast only while the source is steady
  — because C5 showed a time-averaged projection inherits the mean, and
  the open question now is whether gating holds P higher into the heat
  (a finer 0.40–0.70 sweep would pin the cliff first). v0.4.0.

## G5 display correction (v0.2.0, applied in v0.3.0)

The v0.2.0 results file said G5 "2.069 − 2.060 = +0.008". Verified from
results_projection_v0.2.0_data.json: unrounded cascade means are 2.0687
(gamma 0.02) and 2.0602 (gamma 0), unrounded diff +0.008410244789, so the
stated +0.008 is the unrounded value; the rounded table values subtract
to 0.009. The v0.2.0 results file now states the unrounded diff
explicitly, in both copies. No measured value changed.

## Limits (restated)

Classical toy only. D, P, W are geometric overlaps, not consciousness or
experience. "Quantum projection" is a metaphor for a classical drive from
one ring to another. "Intention", "empathy", "love" are named toy
parameters (a target pattern, a state-dependent coupling, a blending
rule), not measured human qualities. "Gravity" is a coupling term
(gamma * sin(phi − theta)) between two rings of oscillators, not physical
gravity. "Spooky" is nonlocal coupling in the toy (an antipode boost
plus a global field), not quantum entanglement. "Hot" is phase noise
sigma_w, not physical temperature. A eureka is a threshold crossing
(local cos >= 0.9), not a discovery; a chain is threshold crossings
linked within 20 ticks through ring neighbours, not a chain of insights.
"World" is a second ring of oscillators, not a place. No claim about real
minds, brains, or living organisms. A FAIL is a result about the toy.
