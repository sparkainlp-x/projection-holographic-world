# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Preregistration — Direct phase-locked broadcast: projection-holographic-world, v0.8.0

**Frozen before measurement, December 8, 2026. No bar in this file was fitted
to measured data. The bars Q1–Q6 are the task's, unchanged. v0.1.0's,
v0.2.0's, v0.3.0's, v0.4.0's, v0.5.0's, v0.6.0's and v0.7.0's preregs and
results are untouched; this file extends them, it does not revise them.**

## The idea (Jean's directive)

"Do all logic for maximum scientific outcomes" — run the experiment the
v0.7.0 results named as the sharp next one, and do NOT build another
gate or another weight. v0.7.0 fired the prereg's decision rule:
weighting is dead in this toy. Six designs have now lost to the time
average — steadiness halved (v0.4.0, −0.091), D-level halved (v0.5.0
Arm A, −0.124), D-level budget-restored (v0.5.0 Arm B, −0.062), variance
budget-restored (v0.5.0 Arm C, −0.034), per-seed D-level
budget-restored (v0.6.0 Arm P, −0.013), rank-weighted continuous
(v0.7.0 M2, −0.013) — plus the linear weight, which is not a loss but
a null (+0.0000020). Two different mechanisms for concentrating the
drive into clear moments — a hard ON/OFF gate at double drive and a
continuous rank weight with the same mean — landed on the same P
(0.5707 vs 0.5709). The gate's OFF ticks were never the problem. The
weighting itself is. v0.8.0 stops redistributing the drive over time
entirely and changes what the drive POINTS at: **drive the world with
the source's phases, not its clarity — a direct phase-locked
broadcast.**

## The discovery the prereg must state first (read from projection.py)

The existing drive ALREADY references the source's instantaneous
phases theta_j. In projection.py, the world step is:

    drift = ... + betas[i] * math.sin(th[i] - ph[i])

The drive at site j pulls the world phase phi_j toward the source's
LIVE phase theta_j at the same site. The fixed target pattern psi_j
never was the drive reference. psi_j enters the toy only in three
other places: (a) the source's own anchor, kp * sin(psi_j − theta_j),
which holds the source near the pattern; (b) the eureka detection
threshold, cos(phi_j − psi_j) >= 0.9; (c) the P measurement,
mean cos(phi_j − psi_j). So the task's phrase "replace psi_j with
theta_j" misdescribes the code — there is no psi_j in the drive to
replace, and no arm can be built by that replacement.

What the ungated drive DOES contain, on top of the theta_j reference,
is the EMPATHY allocation: betas[i] = A * s_i, where s_i = w_i / mw,
w_i = (1 − cos(phi_i − chi_i)) / 2 is the world's LOCAL DISORDER at
site i, and mw is its mean over sites. The drive is therefore
theta_j-referenced but disorder-weighted: it spends its budget where
the world is disordered ("listen first") and almost nothing where the
world is already ordered. Arm F removes exactly that weighting.

## Arm F — phase-locked broadcast (frozen definition)

- **Arm F is the v0.1.0 "blind" condition run under the full v0.3.0+
  machinery.** betas[i] = A = 0.02 at EVERY site, uniform: the drive
  is A * sin(theta_j − phi_j), cascades ON (recursive chains,
  v0.3.0), spooky ON (antipode boost x1.5 + global field x1.1 for 20
  ticks after a eureka, v0.3.0), blend preserved (the world's anchor
  kp_w = KP = 0.03 stays on — this is NOT overwrite), gamma 0,
  source sigma 0.20, same 10 seeds.
- **The ONLY change vs the ungated arm U is the allocation shape:**
  U's shape is s_i = w_i / mw (mean 1.0, empathy-weighted by world
  disorder); F's shape is 1.0 everywhere (uniform). theta_j is the
  SOLE drive reference in both arms; no psi_j anywhere in the drive
  in either arm; no empathy weighting in F. The drive amplitude is
  the same A = 0.02 mean in both arms — the comparison is
  unconfounded by budget.
- **No new code path for the drive.** F is run_projection(...,
  "blind", cascade=True, spooky=True) — the blind branch is frozen
  v0.1.0 machinery. The only code added in v0.8.0 is the lock
  measurement L (see below), which reads state and changes nothing.
- **Why F is a genuinely new measurement, not a re-run of v0.1.0
  blind.** v0.1.0's blind was measured with cascades OFF and spooky
  OFF, and only at sigma_w in {0.05, 0.20, 0.40}. F is measured with
  the full spooky-cascade machinery and recursive chains, across the
  fine heat grid {0.20, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70}
  (same grid as v0.4.0–v0.7.0, so cliffs are comparable). The
  cascade/spooky multipliers interact with the allocation shape:
  under empathy, a eureka's neighbour boost lands on sites whose
  disorder weight may be near zero; under F, every boost lands at
  full amplitude. That interaction has never been measured.
- **Prior, disclosed before measuring.** v0.1.0 already showed blind
  beats empathy on P+W at sigma_w 0.20 (1.662 vs 1.594 — the C4 FAIL:
  empathy lost to blind by −0.068). The frozen v0.1.0 blind values
  are: seed 7 P = 0.8274341873265109, W = 0.8204911144686186;
  10-seed means P = 0.7795579868563661, W = 0.8825873860007436,
  P+W = 1.6621453728571098 (against empathy 0.7040738423570805 /
  0.8903471309840871). So Q1 has a prior in its favour AT LOW HEAT:
  the uniform drive already converts W to P nearly for free where
  the world is ordered, while empathy spends budget on far/disordered
  sites. The v0.8.0 question is whether that advantage survives
  spooky cascades, holds at sigma_w 0.50, and moves the cliff — or
  whether it was a low-heat artefact of the cascade-free toy.
  The reading of C4 in v0.1.0 ("empathy is a high-disorder tool, not
  a general maximizer") also predicts F's advantage should SHRINK
  with heat, which is exactly what Q5 tests in the opposite
  direction — Q5 is therefore the claim most likely to be wrong in
  its stated direction, and it is allowed to fail.

## The mechanism, measured directly: the source–world phase lock L

- **L = mean over the measure ticks (1500–1999) of mean_j
  cos(theta_j − phi_j)**, computed from the pre-step state at each
  tick — the same convention as P and W (state at the start of the
  tick, before stepping). L is in [−1, 1]: L = 1 means the world
  sits exactly on the source's live phases; L = 0 means no phase
  relation. L is a pure diagnostic of the dynamics — no P/W outcome
  is consulted to define it, and it is computed identically for F
  and U. Reported as the 10-seed mean per (sigma_w, mode) cell, and
  per seed at sigma_w 0.50.
- **What L can and cannot show.** Q6 is a mechanism check, not a
  performance claim: if Q6 passes but Q1 fails, the lock is real
  and useless (the world follows the source's phases and P does not
  rise — the phases it follows are not the pattern). If Q6 fails,
  the feed-forward never engaged (the uniform drive did not pull
  the world onto theta_j any more than the empathy drive did).
  Note, disclosed before measuring: the drive in BOTH arms already
  pulls phi_j toward theta_j, so L is expected to be substantial
  in both arms; the question is the DIFFERENCE, and the bar is
  +0.10, large against a bounded [−1, 1] quantity.

## Contrast

- Ungated (U) vs phase-locked broadcast (F), same spooky+blend
  configuration, cascades ON, gamma 0, drive budget A = 0.02 (mean),
  source sigma 0.20, same 10 seeds. "Ungated" is the v0.3.0 spooky
  configuration re-measured in this run (frozen v0.4.0 values must
  reproduce — see gate 6).
- Cliff sweep: sigma_w in {0.20, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65,
  0.70}, both modes, 10 seeds each. The cliff for a mode is the
  sigma_w where the 10-seed mean P crosses 0.60 downward, linearly
  interpolated on the fine grid {0.40, 0.45, 0.50, 0.55, 0.60, 0.65,
  0.70} only (same grid and edge rules as v0.4.0–v0.7.0).
- Main condition for Q1–Q3 and Q6: sigma_w 0.50, both arms.

## Claims (frozen bars)

- **Q1 — Arm F beats ungated on P at sigma_w 0.50.** P[F, 0.50] −
  P[ungated, 0.50] >= +0.05. Reasoning: the uniform drive spends
  nothing on the empathy shape's bookkeeping — every site gets the
  full A toward the source's live phase, including the ordered sites
  where cheap P sits (v0.1.0's C4 reading: uniform drive converts W
  to P nearly for free). The bar is +0.05, the same as the decisive
  bars of v0.4.0–v0.7.0, because the expected gain is the same kind
  of effect with a different cause.
- **Q2 — Arm F beats ungated on P+W at sigma_w 0.50.**
  (P+W)[F, 0.50] − (P+W)[ungated, 0.50] >= +0.03. Reasoning: the win
  must not be bought entirely with W — the uniform drive pulls the
  world toward theta_j everywhere, and theta_j is near psi_j (the
  source is stabilized, D_src = 0.9394), so the pull should raise P
  without dragging W off chi as hard as overwrite did (overwrite at
  drive 0.01: P 0.731, W 0.755 in v0.1.0). The bar is lower than Q1's
  because W can fall even as P rises.
- **Q3 — absolute band (the arc has never seen P above 0.584 at 0.50
  in the gated/weighted series).** P[F, 0.50] >= 0.65. Reasoning:
  the gated/weighted series capped at 0.584 (ungated) because every
  redistribution of the drive over time cost more than it gained.
  F redistributes nothing over time — it redistributes over SITES,
  uniformly — so if the site-allocation was the binding constraint,
  P should break out of the 0.57–0.58 band entirely. The bar is
  0.65: above the v0.1.0 blind mean P at 0.20 (0.780) is impossible
  at 0.50, but 0.65 is the level that would say the band is broken
  rather than merely shifted.
- **Q4 — the cliff moves right with Arm F vs ungated.**
  cliff[F] − cliff[ungated] >= +0.05 in sigma_w units (cliffs
  interpolated as defined above; frozen ungated cliff = 0.478 from
  v0.4.0–v0.7.0). The claim is judged on the re-measured difference
  in this run; the frozen 0.478 is the reference the re-measured
  ungated cliff must match (within 0.005) or the discrepancy is
  reported as a finding. Reasoning: if the uniform drive holds P
  higher into the heat, the 0.60 crossing must move right by at
  least one fine-grid step.
- **Q5 (genuine falsifier) — Arm F's advantage is largest near the
  cliff.** (P[F] − P[ungated]) at sigma_w 0.50 minus that at sigma_w
  0.20 >= +0.05. Reasoning: near the cliff the average is broken
  and the live phases are what survive. This is the claim most
  likely to be wrong in its stated direction, and it is allowed to
  fail: v0.1.0's C4 reading predicts the OPPOSITE — empathy is a
  high-disorder tool, so the uniform drive's advantage should be
  LARGEST at low heat (where cheap P sits on ordered sites) and
  shrink as heat rises (where empathy's disorder-spending pays).
  If Q5 fails with the advantage larger at 0.20 than at 0.50, that
  confirms the C4 reading under spooky cascades; if it passes, the
  C4 reading was a low-heat artefact.
- **Q6 (mechanism check) — the source–world phase lock L with Arm F
  exceeds the ungated lock by >= +0.10 at sigma_w 0.50.**
  L[F, 0.50] − L[ungated, 0.50] >= +0.10. Reasoning: the uniform
  drive pulls every site toward theta_j at full amplitude, while
  the empathy drive starves the ordered sites (their disorder weight
  is near zero), so the world under F should sit measurably closer
  to the source's live phases. If Q6 passes but Q1 fails, the lock
  is real and useless; if Q6 fails, the feed-forward never engaged.

## Decision rule (frozen)

- **If Arm F fails Q1** — then neither clarity-weighting nor phase
  feed-forward beats the time average in this toy. The arc moves on
  to a DIFFERENT mechanism. The leading next candidate, named here
  and NOT built here: **SLOWING THE WORLD — a smaller world dt, so
  the world follows the source's clear spells instead of averaging
  them away** (the second candidate named in the v0.7.0 prereg).
  The results file must name it if Q1 fails, and must not build it.
- **If Q1 passes** — the feed-forward is the answer and the
  gates/weights were the problem all along: the binding constraint
  was the SITE allocation (empathy spending), not the TIME allocation
  (gates/weights). The arc's next question is then whether the win
  survives a stronger feed-forward (e.g. a larger uniform drive, or
  feed-forward plus spooky with the empathy shape restored on the
  cascade boosts only), and the results file must say which of those
  is sharpest.

## What would falsify the idea in this toy

- Q1 passing while Q3 fails: F beats the average but stays inside
  the 0.57–0.58 band — the site allocation shifts P by a few
  hundredths without breaking the band. The feed-forward would be
  real but small.
- Q1 passing while Q2 fails: the win is bought with W — the uniform
  drive pushes the world toward theta_j so hard on ordered sites
  that the world loses chi faster than the disordered sites recover
  it. Same shape as the v0.1.0 overwrite cost.
- Q4 failing while Q1 passes: F lifts P at every sigma_w by the same
  amount (a vertical shift, not a rightward one), so the crossing
  stays put — the advantage is heat-independent.
- Q5 failing with the advantage LARGER at 0.20 than at 0.50: the C4
  reading is confirmed under spooky cascades — the uniform drive is
  a low-heat tool, and empathy's disorder-spending pays as heat
  rises. The feed-forward would then be a low-heat win only.
- Q6 passing while Q1 fails: the lock is real and useless — the
  world follows the source's phases and P does not rise, which would
  mean the phases it follows (theta_j, D_src = 0.9394, not 1.0) are
  themselves too noisy to carry the pattern at 0.50.
- Q6 failing: the feed-forward never engaged — the uniform drive did
  not pull the world onto theta_j any more than the empathy drive
  did, which would point at the world's own anchor (kp = 0.03
  toward chi) or its noise (sigma_w) dominating the drive at A =
  0.02, in both arms alike.

## Diagnostics (measured, not judged)

- P/W/P+W/L per sigma_w on the grid, ungated + F, with D_src, chain
  means and eureka rates (does the uniform drive change the
  cascades? Under empathy a eureka's neighbour boost can land on a
  near-zero-weight site; under F every boost lands at full
  amplitude — the chain statistics are where that shows up).
- Per-seed P and L at 0.50 for ungated and F (how many seeds >= 0.60;
  seed 42 in particular, against its frozen Arm P value 0.517 and
  ungated 0.516).
- L per sigma_w for both arms (does the lock gap widen or narrow
  with heat?).
- Cliff positions (interpolated) for ungated and F, with the
  bracketing pair shown.
- The blind code path (regression gate 10): F with cascade/spooky
  OFF reproduces the frozen v0.1.0 blind seed-7 and 10-seed-mean
  P/W (see gates below).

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
4. Gate forced ON (gated = True, gate_var = infinity), cascade ON,
   spooky ON, gate off in effect, reproduces the frozen v0.3.0 spooky
   empathy P/W for seed 7 at the main condition
   (P = 0.7538153190229306, W = 0.8205925202488346) within 1e-12.
   (Tolerance, not ==: Python 3.12's sum() uses compensated summation,
   so the last ulp differs on 3.11.)
5. EACH gated arm forced ON with scale 1.0 reproduces the frozen
   v0.3.0 spooky empathy P/W for seed 7 at the main condition within
   1e-12 — Arms A/B/C as in v0.5.0 (A/B with d_gate = −infinity, C
   with gate_var = infinity) and Arms P/Q (d_gate = −infinity).
   (Proves the new gate code paths are exact no-ops when forced ON.)
6. The ungated arm reproduces the frozen v0.4.0 ungated values:
   seed 7 at sigma_w 0.20 (P = 0.7538153190229306, W =
   0.8205925202488346) and the 10-seed mean P/W at sigma_w 0.50
   (P = 0.5836208909470241, W = 0.7618079028877462, from the v0.4.0
   data file) within 1e-12.
7. Arm V (variance gate, scale 1.0 — the v0.4.0 gate unchanged)
   reproduces the frozen v0.4.0 gated seed-7 P/W at sigma_w 0.50
   (P = 0.5634020008844468, W = 0.6145902788068484, from the v0.4.0
   data file) within 1e-12. (Proves the refactor did not change the
   v0.4.0 gated trajectory.)
8. The per-seed gate run with a POOLED threshold reproduces the
   frozen v0.5.0 Arm B values within 1e-12 — the 10-seed mean P/W at
   sigma_w 0.50 (P = 0.5220163015309199, W = 0.7174194153809561) and
   the seed-7 P/W at sigma_w 0.50 (P = 0.6054428080844207,
   W = 0.6501716049906606), from results_projection_v0.5.0_data.json,
   run as d_level with d_gate = D_GATE (the pooled median) and
   gate_scale = 2.0. (Proves the per-seed refactor changed nothing:
   the same code path with a single pooled value gives Arm B exactly.)
9. Each modulation variant with its weight frozen to a constant
   reproduces the frozen v0.3.0 spooky empathy P/W for seed 7 at the
   main condition (P = 0.7538153190229306, W = 0.8205925202488346)
   within 1e-12 — M1 with the weight override 1.0 (D replaced by its
   calibration mean) and M2 with the weight override 1.0 (rank
   replaced by 0.5). (Proves the modulation code path is an exact
   no-op at constant weight: a constant weight of 1.0 is the ungated
   drive.)
10. NEW (equivalent gate — see the note below): the feed-forward arm
    F (condition "blind") with cascade OFF and spooky OFF reproduces
    the frozen v0.1.0 blind values within 1e-12 — seed 7 at the main
    condition (P = 0.8274341873265109, W = 0.8204911144686186) and the
    10-seed mean P/W at sigma_w 0.20 (P = 0.7795579868563661,
    W = 0.8825873860007436), from results_projection_data.json.
    (Proves the blind code path — the arm F is built on — is exact.)

    NOTE on the task's literal gate 10 ("the feed-forward arm with
    theta_j replaced by psi_j reproduces the frozen ungated values
    within 1e-12"): that gate CANNOT hold for any F distinct from U,
    because the ungated drive already references theta_j — replacing
    theta_j with psi_j in F gives uniform drive toward the FIXED
    pattern psi (a third drive, never measured), not the ungated
    drive (empathy-weighted toward theta_j). The equivalent gate is
    the one above: F differs from U ONLY in the allocation shape
    (uniform 1.0 vs empathy s_i = w_i / mw), so the provable
    equivalence is that F's code path (the blind branch) reproduces
    the frozen blind values exactly, while the cascade/spooky
    multipliers are condition-independent — drive_multipliers takes
    no condition argument, and gates 3 and 4 prove those multipliers
    on the empathy branch. F is therefore the composition of two
    separately frozen-verified paths (blind branch + spooky-cascade
    multipliers), and gate 10 verifies the first half; the second
    half is verified by gates 3, 4 and 6 on the same run. The
    unit tests additionally assert that the source trajectory is
    identical across F and U for the same seed (gamma = 0, so the
    source cannot tell the arms apart) and that L is deterministic
    and in [−1, 1].

## Limits (restated, plus the feed-forward)

Classical toy only. D, P, W are geometric overlaps, not consciousness or
experience. "Quantum projection" is a metaphor for a classical drive from
one ring to another. "Intention", "empathy", "love" are named toy
parameters (a target pattern, a state-dependent coupling, a blending
rule), not measured human qualities. **"Gravity" is a coupling term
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
the world "listens" to anything. A eureka is a threshold crossing
(local cos >= 0.9), not a discovery; a chain is threshold crossings
linked within 20 ticks through ring neighbours, not a chain of
insights. "World" is a second ring of oscillators, not a place. No
claim about real minds, brains, or living organisms. A FAIL is a
result about the toy.**
