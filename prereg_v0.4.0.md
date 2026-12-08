# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Preregistration — Coherence-gated projection, plus a finer cliff sweep: projection-holographic-world, v0.4.0

**Frozen before measurement, December 8, 2026. No bar in this file was fitted
to measured data. The bars K1–K6 are the task's, unchanged. v0.1.0's, v0.2.0's
and v0.3.0's preregs and results are untouched; this file extends them, it
does not revise them.**

## The idea (Jean's directive)

"Do all logic for maximum scientific outcomes" — run the experiment v0.1.0,
v0.2.0 and v0.3.0 all named and never ran: coherence-gated projection, plus
a finer sweep to pin the cliff. The reason it should work is C5 (v0.1.0):
stabilize-first changed nothing (P 0.704 vs 0.704) because the loop holds
mean D and cuts variance but does not raise mean clarity, and a
time-averaged projection inherits the mean. If the projection is broadcast
only while the source is steady — in clear bursts — the world should
receive the intention at its clearest moments instead of its average, and
P should hold higher into the heat. v0.3.0 pinned the cliff only loosely:
the win-win box breaks between sigma_w 0.40 (P 0.652) and 0.70 (P 0.327),
not at the 1.10 melt point. v0.4.0 pins the cliff on a fine grid and asks
whether the gate moves it.

## Operational definitions (toy parameters, named as Jean named them)

- **Coherence gate.** At each tick t in the projection window
  (t >= TRANSIENT = 500), compute the source's short-window steadiness:
  the population variance of D over the last GATE_K = 50 ticks,
  including the current tick's D. The projection drive is ON only while
  that variance is below GATE_VAR (the source is "clear"); otherwise the
  drive is zero for that tick. The gate multiplies the final per-site
  drive (after empathy allocation and cascade/spooky multipliers) by 1
  (ON) or 0 (OFF). Eureka detection and boost bookkeeping continue
  regardless of gate state. The gate consumes no RNG: it reads D values
  already computed, and it changes no RNG stream. With gate_var =
  infinity the gate is always ON and the run reproduces the ungated
  trajectory exactly (regression-gated below).
- **Gate threshold (calibrated, then frozen).** GATE_VAR =
  4.8905517883035454e-05. How it was set: a calibration diagnostic (not
  a judged run) computed the rolling 50-tick population variance of D
  over ticks 500–1999 for the 10 frozen seeds at source sigma 0.20
  (empathy, gamma 0, cascade off — the source dynamics are the frozen
  v0.1.0 machinery, identical with or without projection since gamma =
  0). The pooled median over 15,000 windows is 4.8905517883035454e-05
  (per-seed medians 2.5e-05–7.6e-05; quartiles 2.53e-05 / 8.36e-05).
  GATE_VAR is that median, so the gate fires on about half the ticks by
  construction (duty 0.500 in calibration). The calibration used only
  the source D dynamics; no projection outcome (P/W) was consulted, so
  no judged claim is fitted. The threshold is one frozen number for all
  sigma_w: the gate is on the SOURCE (sigma fixed at 0.20), and world
  heat does not touch the source (gamma = 0).
- **Contrast.** Gated vs ungated, same configuration throughout:
  empathy+blend+spooky, cascades ON (recursive chains as in v0.3.0),
  gamma 0, drive budget A = 0.02, source sigma 0.20, same 10 seeds.
  "Ungated" is the v0.3.0 spooky configuration re-measured in this run.
- **Cliff sweep.** sigma_w in {0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70},
  gated and ungated, 10 seeds each. The cliff for a mode is the sigma_w
  where the 10-seed mean P crosses 0.60 downward, linearly interpolated
  on the fine grid: find the first adjacent pair (s_lo, s_hi) with
  P(s_lo) >= 0.60 > P(s_hi); cliff = s_lo + (P(s_lo) − 0.60) /
  (P(s_lo) − P(s_hi)) * (s_hi − s_lo). Edge rules (frozen): if P < 0.60
  already at 0.40, cliff = 0.40 (reported as <= 0.40; 0.40 is used
  conservatively for the K3 difference). If P >= 0.60 at 0.70, cliff =
  0.70 (reported as >= 0.70; 0.70 is used conservatively for the
  difference).
- **Duty cycle.** Fraction of projection-window ticks (1500 ticks,
  t = 500–1999) with the drive ON, per run; K4 is judged on the 10-seed
  mean duty at sigma_w 0.50, gated (per-seed range reported).
- **Main condition for K1/K2/K4/K5:** sigma_w 0.50, gated vs ungated.
  K6 also uses sigma_w 0.20 (gated and ungated, re-measured in this run).

## Toy (classical only; v0.1.0–v0.3.0 machinery unchanged)

- Two rings, N = 48. Source pattern psi_i = 2*pi*i/N. World native pattern
  chi_i = psi_i + 1.0 rad. Same dynamics as v0.1.0–v0.3.0 (Euler, dt = 0.1,
  kappa = 0.5, kp = 0.03, fixed detuning ~ N(0, 0.02) drawn once per seed,
  Gaussian phase noise, init pattern + N(0, 0.1)). Same RNG streams
  (source seed*1000+7 dynamics, seed*1000+99 observer, world
  seed*1000+777). Source: SELF-fine, gain 4.0, lever "both", target D*
  from frozen_reference.json. Protocol: ticks 0–499 source transient,
  world free; ticks 500–1999 projection on (except baseline). P and W
  measured over the last 500 ticks (1500–1999). Drive budget A = 0.02.
  Spooky: antipode boost x1.5 + global field x1.1 for 20 ticks after a
  eureka (v0.3.0). Chains counted recursively, no cap, in the same
  measure window as P/W (v0.3.0).
- Seeds (frozen): {7, 21, 42, 3, 11, 13, 17, 23, 29, 31}.

## Claims (frozen bars)

- **K1 — the gate rescues P at sigma_w 0.50.** P[gated, 0.50] −
  P[ungated, 0.50] >= +0.10. Reasoning: at 0.50 the ungated projection
  is already failing (v0.3.0: P 0.652 at 0.40, 0.327 at 0.70 — 0.50 sits
  inside the collapse), so clear bursts should recover a large part of
  the lost fidelity: the world receives the intention when the source
  is at its clearest instead of its average.
- **K2 — the gate rescues the sum at sigma_w 0.50.** (P+W)[gated, 0.50]
  − (P+W)[ungated, 0.50] >= +0.05. Reasoning: the rescue must not be
  bought entirely with W — the bursts carry intention while the world
  rests between them, so the joint order should rise, not just trade.
- **K3 — the gate moves the cliff to higher sigma_w.** cliff[gated] −
  cliff[ungated] >= +0.05 in sigma_w units (cliffs interpolated as
  defined above). Reasoning: if the gate holds P higher into the heat,
  the 0.60 crossing must move right; +0.05 is one full fine-grid step.
- **K4 (sanity) — the gate is a real gate.** Mean duty cycle at
  sigma_w 0.50, gated, between 0.20 and 0.80. Reasoning: a duty near
  1.0 would mean the gate is always ON (not a gate); near 0.0 it would
  mean the gate never fires (not a projection). The threshold was
  calibrated to the median, so ~0.50 is expected; the bar is wide on
  purpose — it guards against a degenerate gate, not a tuned one.
- **K5 — the world is preserved while the gate rescues P.**
  W[gated, 0.50] >= 0.70. Reasoning: love (the anchor) still holds the
  world's own pattern; the bursts must not drag the world off chi the
  way overwrite does (v0.1.0: overwrite W 0.755 at matched P).
- **K6 (genuine falsifier) — the gate helps MOST near the cliff, not
  at low heat.** (P[gated] − P[ungated]) at sigma_w 0.50 minus that at
  sigma_w 0.20 >= +0.05. Reasoning: at low heat the ungated projection
  is already clear (P 0.740 spooky at 0.20), so gating adds nothing;
  near the cliff the bursts are what survive. This is the claim most
  likely to be wrong, and it is allowed to fail: the gate could help
  everywhere equally (a general drive-shaping effect), or nowhere (the
  bursts are too short for the world to follow).

## What would falsify the idea in this toy

- K1 failing: the bursts are too short for the world to follow — the
  world integrates the drive over times longer than a clear spell, so
  gating to ~50% duty just halves the effective drive and P falls (or
  stays flat) instead of rising. The time-average would then be the
  right model after all, and C5's "inherits the mean" would stand
  unchallenged.
- K2 failing while K1 passes: the rescue is bought with W — the bursts
  push the world toward psi so hard during ON ticks that the world
  loses chi faster than the OFF ticks let it recover.
- K3 failing: the cliff does not move — the gate lifts P at every
  sigma_w by the same amount (a vertical shift, not a rightward one),
  or lifts nothing, so the crossing stays put.
- K4 failing: the threshold is miscalibrated for the actual runs — the
  source's steadiness distribution in the gated runs differs from the
  calibration (it should not: same source, same sigma), or the gate
  logic is degenerate.
- K5 failing: the world collapses at 0.50 even with the gate — the
  anchor cannot hold chi against the bursts plus the heat.
- K6 failing: the gate's advantage is flat across heat (it helps at
  0.20 as much as at 0.50 — a general effect, not a cliff effect), or
  reversed (it helps most at low heat, where the source is clearest
  and the gate fires in long spells).

## Diagnostics (measured, not judged)

- P/W/P+W per sigma_w on the fine grid, gated vs ungated (10-seed
  means, per-seed P at 0.50 for both modes).
- Cliff positions (interpolated) for both modes, with the bracketing
  pair shown.
- Duty cycle per seed at 0.50 (gated), mean and range; duty at 0.20
  and 0.70 (gated) for shape.
- Chain means and eureka rates, gated vs ungated, at 0.50 and 0.70
  (does gating change the cascades?).
- D_src per mode (the gate must not touch the source: gamma = 0).

## Regression gates (the run aborts before judging if any fails)

1. The source BOTH mean var ratio over sigma > 0 (empathy, gamma 0,
   cascade off, gate off) reproduces the frozen v0.2.0 calibrator value
   0.9158506620072608 within 1e-9 (the v0.1.0 gate, unchanged).
2. gamma 0, cascade off, gate off reproduces the frozen v0.1.0 empathy
   P/W for seed 7 at the main condition (P = 0.7308253922269918,
   W = 0.841957478658132) within 1e-12.
3. gamma 0, cascade ON, spooky OFF, gate off reproduces the frozen
   v0.2.0 empathy P/W for seed 7 at the main condition
   (P = 0.742710110077931, W = 0.8282418247383567) within 1e-12.
4. NEW: gate forced ON (gated = True, gate_var = infinity), cascade ON,
   spooky ON, gate off in effect, reproduces the frozen v0.3.0 spooky
   empathy P/W for seed 7 at the main condition
   (P = 0.7538153190229306, W = 0.8205925202488346) within 1e-12.
   (Tolerance, not ==: Python 3.12's sum() uses compensated summation,
   so the last ulp differs on 3.11.)

## Limits (restated, plus the gate)

Classical toy only. D, P, W are geometric overlaps, not consciousness or
experience. "Quantum projection" is a metaphor for a classical drive from
one ring to another. "Intention", "empathy", "love" are named toy
parameters (a target pattern, a state-dependent coupling, a blending
rule), not measured human qualities. **"Gravity" is a coupling term
(gamma * sin(phi − theta)) between two rings of oscillators, not physical
gravity. "Spooky" is nonlocal coupling in the toy (an antipode boost
plus a global field), not quantum entanglement. "Hot" is phase noise
sigma_w, not physical temperature. "The gate" is a variance threshold on
the source (50-tick rolling variance of D below 4.8905517883035454e-05),
not attention or awareness.** A eureka is a threshold crossing (local
cos >= 0.9), not a discovery; a chain is threshold crossings linked
within 20 ticks through ring neighbours, not a chain of insights.
"World" is a second ring of oscillators, not a place. No claim about real
minds, brains, or living organisms. A FAIL is a result about the toy.
