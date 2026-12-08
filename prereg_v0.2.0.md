# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Preregistration — Gravity love attraction synergy eureka cascade factor: projection-holographic-world, v0.2.0

**Frozen before measurement, December 8, 2026. No bar in this file was fitted
to measured data. The bars G1–G6 are the task's, unchanged. v0.1.0's prereg
and results are untouched; this file extends them, it does not revise them.**

## The idea (Jean's directive)

"+ Gravity love attraction synergy eureka cascade factor." v0.1.0 proved
projection works one-way: the source broadcasts, the world receives, love
(blending) preserves the world. v0.2.0 asks three follow-on questions in
one experiment:

1. **Gravity** — what if the attraction runs both ways? The world pulls the
   source back toward itself, so source and world attract each other.
2. **Love attraction synergy** — does love (blending) help MORE when gravity
   is on than the sum of the two parts alone? The same "is it
   superadditive?" question the calibrator answered with the product rule
   (the levers were multiplicative, not superadditive). Do not assume
   synergy; measure it.
3. **Eureka cascade** — a local breakthrough that triggers its neighbours.
   When one site of the world suddenly locks onto the intention, does it
   pull its neighbours with it? This reuses the membrane's "eureka moments
   as interconnection events" idea, now with an exact counting rule.

## Operational definitions (toy parameters, named as Jean named them)

- **Gravity** = bidirectional attraction. In v0.1.0 the source broadcasts
  to the world one-way. In v0.2.0 the source update gains the term
  `gamma * sin(phi_j - theta_j)`, so the world attracts the source with
  strength gamma. Gravity acts only during the projection window
  (ticks >= TRANSIENT, condition != "none") — it is part of the projection
  interaction, not of the stabilization phase. gamma = 0 with cascades off
  recovers v0.1.0 exactly (regression-gated below). Gamma grid (frozen):
  {0, 0.005, 0.01, 0.02}.
- **Love attraction synergy** = the interaction of love (blend: the world's
  own anchor kp stays on) with gravity, as a 2x2 factorial. Let PW(g, l)
  be the 10-seed mean P+W at gravity g and love l (l = 1 blend, l = 0
  overwrite at the same drive budget A = 0.02 and the same empathy
  allocation), all with cascades ON. Synergy factor
  S = PW(gamma, 1) − PW(gamma, 0) − PW(0, 1) + PW(0, 0).
  S > 0 is synergy (love helps more when gravity is on than the sum of
  the parts), S ≈ 0 is additive, S < 0 is interference. The "neither"
  cell (gamma 0, love 0) is overwrite at drive 0.02, gamma 0 — the same
  cell v0.1.0 swept (P 0.815 / W 0.695 at seed 7; the 10-seed mean is
  re-measured here with cascades ON).
- **Eureka cascade.** Local projection fidelity at site j, tick t:
  c_j(t) = cos(phi_j(t) − psi_j). A eureka event fires at site j at tick t
  when c_j(t) >= 0.9 (frozen threshold) and c_j(t−1) < 0.9 (upward
  crossing), during the projection window (t >= TRANSIENT). When a eureka
  fires at site j at tick t, the projection drive to neighbours j±1 is
  multiplied by BOOST = 1.5 (frozen) for the next WINDOW = 20 ticks
  (t+1 .. t+20). Boosts do NOT stack: a site is either boosted (x1.5) or
  not, however many neighbouring eurekas fired. Cascade factor: for each
  seed event (j, t), the cascade size is 1 + the number of DISTINCT
  immediate neighbours (j−1, j+1, ring-wrapped) that fire their own eureka
  within (t, t+20]. A seed that pulls no neighbour counts as size 1. The
  cascade factor is the mean cascade size over all seed events. Only seed
  events with a full 20-tick window inside the run (t <= 1979) are counted.
  The boost applies to the drive betas only; it adds drive, it does not
  reallocate the budget (unlike empathy, which reallocates a fixed budget).

## Toy (classical only; v0.1.0 machinery unchanged)

- Two rings, N = 48. Source pattern psi_i = 2*pi*i/N. World native pattern
  chi_i = psi_i + 1.0 rad. Same dynamics as v0.1.0 (Euler, dt = 0.1,
  kappa = 0.5, kp = 0.03, fixed detuning ~ N(0, 0.02) drawn once per seed,
  Gaussian phase noise, init pattern + N(0, 0.1)). Same RNG streams
  (source seed*1000+7 dynamics, seed*1000+99 observer, world
  seed*1000+777). Source: SELF-fine, gain 4.0, lever "both", target D*
  from frozen_reference.json. Protocol: ticks 0–499 source transient,
  world free; ticks 500–1999 projection on (except baseline). P and W
  measured over the last 500 ticks (1500–1999). Drive budget A = 0.02.
- Cascades are a switch (`cascade=True/False`, default False). With
  gamma = 0 and cascade off, a run must reproduce v0.1.0 exactly: same
  RNG draws (gravity and cascade detection consume no RNG), same update
  order. The regression gate checks this.
- Seeds (frozen): {7, 21, 42, 3, 11, 13, 17, 23, 29, 31}. Main condition:
  source sigma = 0.20, world sigma_w = 0.20. Disorder sweep for G6:
  sigma_w in {0.05, 0.40} at source sigma 0.20.

## The operating gamma (frozen selection rule, not a fitted value)

gamma* is the grid value in {0.005, 0.01, 0.02} that maximizes the
10-seed mean P+W under empathy+blend with cascades ON at the main
condition. Tie → the smallest gamma. G2, G4 and G6 are all judged at
gamma*. G1 is judged at gamma* by construction (it is the max). If no
gamma raises P+W, gamma* is still defined (the least-bad one) and G1
fails honestly.

## Claims (frozen bars)

- **G1 — small gravity raises P+W.** (P+W)[empathy+blend, cascade ON,
  gamma*] − (P+W)[empathy+blend, cascade ON, gamma 0] >= 0.03 at the
  main condition. Reasoning: a bidirectional attraction should let the
  two rings entrain each other, so the world receives a source that has
  already bent toward it — a meeting in the middle that raises the joint
  order.
- **G2 — love+gravity synergy.** S(gamma*) >= 0.03, with S computed from
  the four factorial cells at the main condition, all cascades ON.
  Reasoning: love preserves the world's anchor and gravity couples the
  rings; together they should be worth more than the sum of the parts.
- **G3 — eureka cascades propagate.** Mean cascade size (empathy+blend,
  cascade ON, gamma*, main condition) >= 2.0. Reasoning: a site that
  locks onto the intention boosts its neighbours' drive by half again,
  so a eureka should typically pull at least one neighbour with it.
- **G4 (guardrail) — gravity does not destabilize the source.**
  Stabilized D (mean over sigma in {0.00, 0.05}, same definition as C1:
  the loop's achievable clarity at low noise) >= 0.98 at gamma*,
  empathy+blend, cascade ON. Reasoning: the guardrail is about the loop
  still holding the thought while the world pulls on it; at higher sigma
  the target D* itself falls below 0.98, so a global bar would test the
  noise, not the loop.
- **G5 — cascade factor grows with gravity.** Mean cascade size at
  gamma 0.02 minus mean cascade size at gamma 0 (empathy+blend, cascade
  ON, main condition) >= 0.5. Reasoning: stronger mutual attraction
  should make a locked site drag its neighbours harder.
- **G6 (genuine falsifier) — the synergy is LARGEST at HIGH world
  disorder.** S(sigma_w = 0.40) − S(sigma_w = 0.05) >= 0.03, both S at
  gamma*, cascade ON, source sigma 0.20. Reasoning: the calibrator's L6
  and v0.1.0's C7 both taught that coupling-type levers help most where
  noise is worst; the love+gravity synergy should follow the same shape.
  This is the claim most likely to be wrong, and it is allowed to fail.

## What would falsify the idea in this toy

- G1 failing: the competing mechanism is that gravity pulls the source
  toward the world (chi = psi + 1.0), so theta moves away from psi, the
  drive sin(theta − phi) shrinks, and the world relaxes back toward chi.
  P falls while W rises, and the sum does not rise. Gravity would then
  be a compromise that trades intention for world comfort, not a
  meeting that raises joint order.
- G2 failing with S ≈ 0: love and gravity are additive, not synergistic
  — the calibrator's product-rule lesson again: two good levers need not
  be more than the sum of their parts. S < 0 would mean interference:
  gravity makes the anchor less valuable, or the anchor makes gravity
  less valuable.
- G3 failing (mean cascade size near 1): eureka events are isolated
  breakthroughs, not propagation seeds — the x1.5 boost is too small, or
  neighbours are already near the threshold and cross on their own
  schedule, so the boost adds nothing.
- G4 failing: the world drags the source off its pattern faster than the
  loop can correct it. The loop's authority (delta capped at ±0.05, gain
  4.0) has a limit, and gravity past that limit breaks stabilization.
- G5 failing: cascade size is set by background correlation (neighbours
  are coupled by kappa anyway), not by the gravity-boosted drive — so
  gravity changes the mean fidelity without changing propagation.
- G6 failing: the synergy does not follow the L6/C7 disorder shape — it
  is flat or reversed, and the disorder-gradient lesson does not
  generalize to the love+gravity interaction.

## Diagnostics (measured, not judged)

- P/W/P+W per gamma in {0, 0.005, 0.01, 0.02} (empathy+blend, cascade ON,
  main condition) and D per gamma.
- S per gamma (full curve, not just gamma*).
- Mean cascade size per gamma; distribution of cascade sizes at gamma*.
- S per sigma_w (0.05, 0.20, 0.40) at gamma*.
- Cascade factor with cascades ON but gamma 0 vs the v0.1.0 baseline
  (how much do cascades alone change P/W?).

## Regression gates (the run aborts before judging if either fails)

1. The source BOTH mean var ratio over sigma > 0 (empathy, gamma 0,
   cascade off) reproduces the frozen v0.2.0 calibrator value
   0.9158506620072608 within 1e-9 (the v0.1.0 gate, unchanged).
2. gamma = 0, cascade off reproduces the frozen v0.1.0 empathy P and W
   for seed 7 at the main condition (P = 0.7308253922269918,
   W = 0.841957478658132) within 1e-12. (Tolerance, not ==: Python 3.12's
   sum() uses compensated summation, so the last ulp differs on 3.11.)

## Limits (restated, plus gravity)

Classical toy only. D, P, W are geometric overlaps, not consciousness or
experience. "Quantum projection" is a metaphor for a classical drive from
one ring to another. "Intention", "empathy", "love" are named toy
parameters (a target pattern, a state-dependent coupling, a blending
rule), not measured human qualities. **"Gravity" is a coupling term
(gamma * sin(phi − theta)) between two rings of oscillators, not physical
gravity.** A eureka is a threshold crossing (local cos >= 0.9), not a
discovery; a cascade is neighbour threshold crossings inside 20 ticks,
not a chain of insights. "World" is a second ring of oscillators, not a
place. No claim about real minds, brains, or living organisms. A FAIL is
a result about the toy.
