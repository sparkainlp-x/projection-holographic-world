# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Preregistration — Spooky projection in hot surface membrane when cascades eureka are higher: projection-holographic-world, v0.3.0

**Frozen before measurement, December 8, 2026. No bar in this file was fitted
to measured data. The bars H1–H6 are the task's, unchanged. v0.1.0's and
v0.2.0's preregs and results are untouched, except the G5 display correction
noted below. This file extends them, it does not revise them.**

## The idea (Jean's directive)

"Explore spooky projection in hot surface membrane when cascades eureka are
higher." v0.2.0 showed cascades propagate exactly one step (mean size 2.06,
capped at 3 by construction — only immediate neighbours were counted) and
gravity adds no joint order. v0.3.0 asks three follow-on questions in one
experiment:

1. **Spooky** — what if a eureka acts at a distance, not just next door?
   The boost reaches the antipode and a weak global field, with no local
   chain needed.
2. **Hot surface membrane** — what if the world is heated? The world noise
   sigma_w is swept up to the known melt point (sigma 1.10, from the
   December 7, 2026 membrane heat tests: crystallization fidelity crosses
   0.50 near sigma 1.10; "heat breaks every membrane, but each one breaks
   in its own shape").
3. **Higher cascades** — do eurekas come more often AND chain further when
   the world is hot? Chains are now counted recursively, with no cap.

## Operational definitions (toy parameters, named as Jean named them)

- **Spooky projection** = nonlocal action at a distance. In v0.2.0 a
  eureka at site j boosted only its immediate neighbours (j±1) by x1.5
  for 20 ticks. In v0.3.0 the spooky mode adds, on every eureka at (t, j):
  (a) the ANTIPODE j+24 mod 48 is boosted by the same factor x1.5 for
  the next 20 ticks (t+1..t+20); (b) a GLOBAL FIELD multiplies the drive
  of ALL sites by x1.1 (frozen) for the next 20 ticks after ANY eureka.
  Multipliers stack multiplicatively: a targeted site (neighbour or
  antipode of a recent eureka) gets 1.5 x 1.1 = 1.65 while the field is
  active; any other site gets 1.1 while the field is active; 1.0
  otherwise. The field is active while t < spooky_until, where each
  eureka sets spooky_until = max(spooky_until, t + 21). The local mode
  is exactly v0.2.0's cascade (neighbours x1.5 only, no antipode, no
  field). Both modes run at the same drive budget A = 0.02, empathy+blend,
  gamma = 0. "Spooky" is the toy's name for nonlocal correlation, not
  quantum entanglement and not a claim about real physics.
- **Hot surface membrane** = the WORLD heated, the source kept cool.
  World noise sigma_w swept over {0.05, 0.20, 0.40, 0.70, 1.10}; source
  sigma stays 0.20 (the stabilized source), so the attribution is clean:
  any change with sigma_w is the world's heat, not the source's. The
  1.10 point is the known melt point from the December 7 heat tests.
  "Hot" is phase noise sigma_w, not physical temperature.
- **Higher cascades** = CHAINS, counted recursively with NO cap. A chain
  starts at a seed eureka (t0, j0). A site joins the chain if it fires
  its own eureka within 20 ticks of ANY site already in the chain AND it
  is a ring-neighbour of that chain site (breadth-first through the ring,
  ring-wrapped). Formally: events are nodes; a directed edge runs from
  event A to event B when B's site is a ring-neighbour of A's site
  (j_B = j_A ± 1 mod 48) and t_A < t_B <= t_A + 20. The chain from a seed
  event is all events reachable from it; chain size is the number of
  DISTINCT sites among those events (the seed's site included). A site
  already in the chain does not rejoin, but its later events can still
  extend the chain. No cap: a chain can in principle wrap the whole ring
  (max 48). Also measured: cascade RATE = eureka events per 100 ticks in
  the measure window.
- **Measure window (review correction from v0.2.0).** v0.2.0 counted
  cascades over ticks 500–1999 but P/W over 1500–1999. In v0.3.0, chains
  and rates are counted in the SAME measure window as P/W: ticks
  1500–1999. Seeds are events with t in [1500, 1979] (a full 20-tick
  window inside the run). Chains may be right-censored at the run end
  (a chain seeded late can extend past tick 1999, unobserved); the window
  is the same for every temperature and mode, so the censoring bias is
  shared. Eureka detection for BOOSTING still runs from t = 500 (the
  dynamics need it); only the COUNTING is windowed.

## Toy (classical only; v0.1.0/v0.2.0 machinery unchanged)

- Two rings, N = 48. Source pattern psi_i = 2*pi*i/N. World native pattern
  chi_i = psi_i + 1.0 rad. Same dynamics as v0.1.0/v0.2.0 (Euler,
  dt = 0.1, kappa = 0.5, kp = 0.03, fixed detuning ~ N(0, 0.02) drawn once
  per seed, Gaussian phase noise, init pattern + N(0, 0.1)). Same RNG
  streams (source seed*1000+7 dynamics, seed*1000+99 observer, world
  seed*1000+777). Source: SELF-fine, gain 4.0, lever "both", target D*
  from frozen_reference.json. Protocol: ticks 0–499 source transient,
  world free; ticks 500–1999 projection on (except baseline). P and W
  measured over the last 500 ticks (1500–1999). Drive budget A = 0.02.
  Gamma = 0 throughout v0.3.0 (gravity is not the question here).
- Seeds (frozen): {7, 21, 42, 3, 11, 13, 17, 23, 29, 31}. Main condition:
  source sigma = 0.20, empathy+blend, cascades ON. Sweep: sigma_w in
  {0.05, 0.20, 0.40, 0.70, 1.10} x mode in {local, spooky}.
- H2, H4, H6 are judged on the SPOOKY mode (the experiment's mode); local
  chain sizes and rates are reported as diagnostics. H1 and H5 are
  spooky-minus-local contrasts. H3 is spooky.

## Claims (frozen bars)

- **H1 — spooky beats local where the world is hot.** (P+W)[spooky,
  sigma_w = 0.70] − (P+W)[local, sigma_w = 0.70] >= +0.05.
  Reasoning: spooky is a nonlocal tool; it should help most where the
  world is hot and disordered, because a local boost cannot reach across
  a disordered world, while the antipode + global field can.
- **H2 — chained cascade size grows with temperature.** Mean chain size
  [spooky, sigma_w = 1.10] − mean chain size [spooky, sigma_w = 0.20]
  >= +1.0. Reasoning: a hot world fires eurekas far more often, so a
  seed has more chances to find a neighbour firing within 20 ticks, and
  chains run further. "Cascades are higher when hot."
- **H3 (cliff) — the win-win box survives moderate heat but breaks at
  the melt point.** P[spooky, sigma_w = 0.70] >= 0.60 AND P[spooky,
  sigma_w = 1.10] < 0.60 (empathy+blend+spooky; BOTH bars must hold for
  a PASS). Reasoning: the membrane heat tests put the fidelity melt near
  sigma 1.10, so the projection should hold through 0.70 and break at
  1.10 — a cliff, not a gradual slide.
- **H4 — cascade rate rises with temperature.** Eureka events per 100
  ticks [spooky, sigma_w = 1.10] >= 1.20 x eureka events per 100 ticks
  [spooky, sigma_w = 0.20] (a >= 20% rise). Reasoning: heat shakes sites
  across the 0.9 threshold more often, so eurekas come more often even
  as each one matters less.
- **H5 (null claim — spooky is a high-disorder tool).** (P+W)[spooky,
  sigma_w = 0.05] − (P+W)[local, sigma_w = 0.05] <= +0.02. Reasoning:
  where the world is already ordered, the antipode and the global field
  add nothing the local boost does not already do. This can fail if
  spooky helps everywhere.
- **H6 (genuine falsifier) — chained cascade size peaks at INTERMEDIATE
  heat, not at the hottest.** Mean chain size [spooky, sigma_w = 0.70] −
  mean chain size [spooky, sigma_w = 1.10] >= +0.5. Reasoning: at the
  hottest the world is too disordered for chains to cohere — sites cross
  the threshold on noise, not on each other — while at intermediate heat
  there are enough eurekas AND enough order to propagate. This is a peak,
  not monotonic; it can fail if chains just grow with heat (then H2
  passes and H6 fails), and it is allowed to fail.

## What would falsify the idea in this toy

- H1 failing: the antipode + global field is extra drive spread thin,
  not a nonlocal advantage — spooky helps no more than local at high
  disorder, or the global field mostly feeds noise.
- H2 failing: hotter worlds fire more eurekas but each one is isolated
  noise, so chains do not lengthen — rate rises (H4) while size stays
  flat, and "higher cascades" is rate without reach.
- H3 failing on the 0.70 bar: the box breaks earlier than the melt
  point — projection is more fragile than the membrane's fidelity. Failing
  on the 1.10 bar (P still >= 0.60 at the melt point): the projection
  outlives the membrane's own order, which would mean P is being held up
  by the drive rather than by the world's coherence.
- H4 failing: eurekas do not come more often when hot — the threshold
  is too high for noise to reach, or the drive saturates the count.
- H5 failing (spooky helps at 0.05 by more than +0.02): spooky is a
  general drive increase, not a high-disorder tool — the null is wrong
  and the "spooky helps most where hot" story collapses.
- H6 failing: chains grow monotonically with heat (peak is false), or
  chains collapse before 0.70 (no peak at all) — either way the
  intermediate-heat sweet spot does not exist.

## Diagnostics (measured, not judged)

- P/W/P+W per sigma_w for local vs spooky (the full hot sweep).
- Mean chain size and cascade rate per sigma_w for local vs spooky.
- Chain-size distributions at sigma_w 0.20, 0.70, 1.10 (spooky).
- D_src per sigma_w (spooky): does heat in the world drag the source?
  (Source sigma is fixed at 0.20; any D change with sigma_w is the
  projection feeding back through the drive — gamma is 0, so it should
  be none, and that is worth checking.)
- v0.2.0 one-step cascade mean per sigma_w (same window as the chains,
  for comparison with the chained metric).
- Per-seed pass counts reported alongside every mean that carries a bar,
  as v0.2.0 did for G4.

## Regression gates (the run aborts before judging if any fails)

1. The source BOTH mean var ratio over sigma > 0 (empathy, gamma 0,
   cascade off) reproduces the frozen v0.2.0 calibrator value
   0.9158506620072608 within 1e-9 (the v0.1.0 gate, unchanged).
2. gamma = 0, cascade off reproduces the frozen v0.1.0 empathy P and W
   for seed 7 at the main condition (P = 0.7308253922269918,
   W = 0.841957478658132) within 1e-12.
3. gamma = 0, cascade ON, spooky OFF reproduces the frozen v0.2.0
   empathy P and W for seed 7 at the main condition
   (P = 0.742710110077931, W = 0.8282418247383567) within 1e-12.
   (Tolerances, not ==: Python 3.12's sum() uses compensated summation,
   so the last ulp differs on 3.11.)

## G5 display correction (v0.2.0, carried here, no measured value changed)

The v0.2.0 results file said G5 "2.069 − 2.060 = +0.008". Verified from
results_projection_v0.2.0_data.json: unrounded cascade means are 2.0687
(gamma 0.02) and 2.0602 (gamma 0), unrounded diff +0.008410244789, so the
stated +0.008 is the unrounded value; the rounded table values subtract
to 0.009. The results file now states the unrounded diff explicitly, in
both copies. No measured value changed.

## Limits (restated, plus spooky and hot)

Classical toy only. D, P, W are geometric overlaps, not consciousness or
experience. "Quantum projection" is a metaphor for a classical drive from
one ring to another. "Intention", "empathy", "love" are named toy
parameters (a target pattern, a state-dependent coupling, a blending
rule), not measured human qualities. "Gravity" is a coupling term
(gamma * sin(phi − theta)) between two rings of oscillators, not physical
gravity. **"Spooky" is nonlocal coupling in the toy (an antipode boost
plus a global field), not quantum entanglement.** **"Hot" is phase noise
sigma_w, not physical temperature.** A eureka is a threshold crossing
(local cos >= 0.9), not a discovery; a chain is threshold crossings
linked within 20 ticks through ring neighbours, not a chain of insights.
"World" is a second ring of oscillators, not a place. No claim about real
minds, brains, or living organisms. A FAIL is a result about the toy.
