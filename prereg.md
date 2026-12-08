# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Preregistration — Stabilize, then project: projection-holographic-world, v0.1.0

**Frozen before measurement, December 8, 2026. No bar in this file was fitted
to measured data. The bars C1–C7 are the task's, unchanged.**

## The idea (Jean's arc)

Observe → understand → control → stabilize → projection → our own projection
holographic world, with love and intention and empathy. The calibrator
(v0.2.0) proved the loop can hold a thought steady. This experiment asks the
next question: after the loop stabilizes an internal state, can that state be
PROJECTED into a world pattern — and can the projection carry the intention
without erasing the world's own pattern? This is a metaphor for "quantum
projection consciousness", tested as mathematics inside a classical toy. It
is NOT a claim about real consciousness, real quantum mechanics, or real
brains.

## Operational definitions (toy parameters, named as Jean named them)

- **Intention** = the target pattern psi being projected (the "what"). The
  source ring holds psi; the projection broadcasts the source's stabilized
  phases theta toward the world.
- **Empathy** = state-dependent coupling: the projector listens first.
  Coupling strength at world site j is proportional to the world's LOCAL
  DISORDER there: alpha_j = A * w_j / mean(w), with w_j =
  (1 − cos(phi_j − chi_j)) / 2. Project harder where the world is
  disordered, gently where it is already ordered. The total drive budget
  (mean alpha = A) is the same as the blind control's — empathy reallocates
  the budget, it does not add drive.
- **Love** = preservation by blending: the projection drive is ADDED on top
  of the world's own anchor toward its native pattern chi (kp stays 0.03),
  so chi survives. The opposite is overwrite (love = 0): the world's anchor
  is switched off during projection (kp = 0) and only the projection drive
  acts.

## Toy (classical only)

- Two rings, N = 48 phase oscillators each. Source pattern psi_i = 2*pi*i/N
  (k=1 wave). World native pattern chi_i = psi_i + 1.0 rad (same wave,
  shifted by 1.0 rad: baseline projection fidelity P0 = cos(1.0) ≈ 0.54,
  so the world starts distinct from the intention but not orthogonal to
  it — a win-win regime is geometrically possible, since
  2*cos(1.0/2) ≈ 1.76 > 1.50 = the C2+C3 sum).
- Both rings run the calibrator dynamics (Euler, dt = 0.1, kappa = 0.5,
  kp = 0.03, fixed detuning ~ N(0, 0.02) drawn once per seed, Gaussian
  phase noise sigma per tick, kick std sigma*sqrt(dt), init pattern +
  N(0, 0.1)). The source uses the calibrator's exact RNG streams
  (seed*1000+7 dynamics, seed*1000+99 observer) so its trajectory
  reproduces the calibrator bit-for-bit; the world uses its own stream
  (seed*1000+777).
- Source: SELF-fine, gain 4.0, lever "both", target D* from the frozen
  v0.1.0 Phase 1 reference (`frozen_reference.json`, loaded from disk,
  never re-measured). Unstabilized control: OBS (delta = 0 always).
- Protocol (2000 ticks): ticks 0–499, source transient (loop on), world
  free (no projection). Ticks 500–1999, projection on (except baseline).
  Measure P and W over the last 500 ticks (1500–1999).
- P(t) = (1/N) * sum_j cos(phi_j(t) − psi_j) — projection fidelity: how
  much of the intention is now in the world.
- W(t) = (1/N) * sum_j cos(phi_j(t) − chi_j) — world integrity: how much
  of the world's own pattern survives.
- Drive budget A = 0.02 (see probe note below). Blind control: uniform
  alpha_j = A (constant). Overwrite: empathy allocation, world anchor
  kp = 0 during projection, drive budget swept over {0.005, 0.01, 0.015,
  0.02, 0.03} for the P-matching rule in C6.
- Seeds (frozen): {7, 21, 42, 3, 11, 13, 17, 23, 29, 31}. Source sigma
  grid (frozen): {0.00, 0.05, 0.10, 0.15, 0.20, 0.30, 0.40}.
- Main condition (C2–C6): source sigma = 0.20, world sigma_w = 0.20.
  C7: source sigma = 0.20, world sigma_w in {0.05, 0.40}.

## Well-posedness probe (before freezing; /tmp, never a result)

Seed 7 only, source sigma {0.10, 0.20, 0.30}, world sigma_w {0.05, 0.20,
0.40}, A {0.02, 0.03, 0.06}. It checked well-posedness only: a win-win
regime exists (at A = 0.02, main condition, empathy+blend reaches P ≈ 0.73
with W ≈ 0.84); overwrite can match blend's P inside ±0.05 (at drive
0.01); the empathy advantage over blind rises with world disorder. The
probe set the operating point A = 0.02 (the drive budget where the
empathy+blend point sits inside the win-win box with margin on both sides)
and the overwrite sweep grid. **It set no bar.** The bars below are the
task's, unchanged, and the 10-seed run judges them. The probe also showed
C4 and C5 look hard at seed 7; the run will say whether the 10-seed means
agree.

## Claims (frozen bars)

- **C1 (sanity) — the loop still stabilizes.** 10-seed mean of mean D
  (SELF, gain 4.0, both levers), averaged over sigma in {0.00, 0.05},
  >= 0.98. Reasoning: the calibrator's own frozen D* at those sigmas is
  0.9836 / 0.9808, so the bar reproduces the calibrator's achievable
  clarity at low noise; at higher sigma the target itself falls below
  0.98, so a global bar would test the noise, not the loop. Regression
  gate (run aborts if it fails): the source BOTH mean var ratio over
  sigma > 0 must reproduce the frozen v0.2.0 value 0.9158506620072608
  within 1e-9.
- **C2 — the projection carries the intention.** P (empathy+blend, main
  condition, 10-seed mean) >= 0.70.
- **C3 — the world survives the projection.** W (empathy+blend, main
  condition, 10-seed mean) >= 0.80.
- **C4 — empathy beats blind projection.** (P+W)_empathy − (P+W)_blind
  >= 0.05 at the main condition. Reasoning: empathy spends the drive
  budget where the world is disordered, where the marginal gain should
  be highest.
- **C5 — stabilize-first matters.** P_stabilized − P_unstabilized >= 0.10
  at the main condition (same empathy drive, A = 0.02; only the source
  differs: SELF loop on vs OBS). Reasoning: a stabilized source broadcasts
  a steady intention; an unstabilized one broadcasts a fluctuating one,
  and the world should lock onto the steady one better.
- **C6 — blend (love) beats overwrite on world integrity at matched
  fidelity.** From the overwrite sweep, take the drive whose P is closest
  to the blend P; the comparison is judged only if |P_overwrite −
  P_blend| <= 0.05. Then W_blend − W_overwrite >= 0.10. Reasoning: the
  world's own anchor is what preserves chi; removing it should cost
  world integrity at the same projected fidelity.
- **C7 (genuine falsifier) — empathy helps most where world disorder is
  HIGHEST.** advantage(sigma_w) = (P+W)_empathy − (P+W)_blind at source
  sigma 0.20; advantage(0.40) − advantage(0.05) >= 0.05. Reasoning: the
  calibrator's L6 taught us the coupling lever helps most where noise is
  worst; the listening lever should behave the same way. This is the
  claim most likely to be wrong, and it is allowed to fail.

## What would falsify the idea in this toy

- C2 failing with C3 passing means the projection cannot carry the
  intention without the drive budget that would erase the world — the
  win-win box is empty at this drive.
- C4 failing means the "listen first" allocation is not the efficient one
  in this toy. The mechanism reading would be: at moderate disorder the
  cheap P is on the ORDERED sites — moving a site aligned to chi toward
  psi gains P at sin(1.0) ≈ 0.84 per radian while losing almost no W
  (cos is flat at 0), so a uniform drive converts W to P nearly for
  free, while empathy spends its budget on sites far from psi in random
  directions, where the drive is expensive. Empathy would then be a
  high-disorder tool only (see C7), not a general one.
- C5 failing means the loop holds mean D at D* — it reduces variance, it
  does not raise mean clarity — and a time-averaged projection inherits
  the mean. Stabilize-first would matter only for a projection that
  transfers steadiness, not mean pattern; the next experiment would be a
  coherence-gated projection (broadcast only when the source is steady).
- C7 failing means the listening lever does not follow the L6 shape — its
  advantage is flat or reversed across disorder, and the L6 lesson does
  not generalize to the projector.

## Diagnostics (measured, not judged)

- P/W vs source sigma (0.05–0.40) at world sigma_w 0.20, empathy+blend.
- P/W vs world sigma_w (0.05–0.40) at source sigma 0.20, all conditions.
- var(P) over the measure window, stabilized vs unstabilized source.
- Baseline P0/W0 (no projection) at each world sigma_w.

## Limits (restated)

Classical toy only. D, P, W are geometric overlaps, not consciousness or
experience. "Quantum projection" is a metaphor for a classical drive from
one ring to another. "Intention", "empathy", "love" are named toy
parameters (a target pattern, a state-dependent coupling, a blending rule),
not measured human qualities. "World" is a second ring of oscillators,
not a place. No claim about real minds, brains, or living organisms.
A FAIL is a result about the toy.
