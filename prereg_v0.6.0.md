# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Preregistration — The per-seed D-level gate: projection-holographic-world, v0.6.0

**Frozen before measurement, December 8, 2026. No bar in this file was fitted
to measured data. The bars N1–N6 are the task's, unchanged. v0.1.0's,
v0.2.0's, v0.3.0's, v0.4.0's and v0.5.0's preregs and results are untouched;
this file extends them, it does not revise them.**

## The idea (Jean's directive)

"Do all logic for maximum scientific outcomes" — run the experiment the
v0.5.0 results named as the sharp next one, and do NOT build another
pooled gate. v0.5.0's D-level gate selected genuinely clearer moments
(mean D ON vs OFF +0.0346, 2.5x the variance gate's +0.0136) yet lost to
the variance gate at the same duty (Arm A 0.460 vs V 0.493 at 0.50) and
to ungated even budget-restored (Arm B 0.522 vs 0.584, M1 FAIL). The
measured reason: the pooled-median threshold starves low-D* seeds.
Seed 42 (D* 0.898) has duty 0.051 — it broadcasts on 5% of ticks — and
its P at 0.50 collapses to 0.004 in Arm A and 0.021 in Arm B, against
0.516 ungated and 0.428 in Arm C. Seed 11 (duty 0.281) falls to 0.158 /
0.311 against 0.501 ungated. The D-level gate at a pooled threshold is
not just a clarity filter; it is a per-seed gate that silences the seeds
whose D* sits below the median, and the silenced seeds drag the 10-seed
mean down further than the clearer moments lift it. v0.6.0 separates the
proxy from the heterogeneity with one change: each seed's OWN median D
as its threshold, so every seed broadcasts on ~50% of ticks and no seed
is starved.

- **Arm P — per-seed D-level gate, BUDGET-PRESERVING:** drive ON only
  while the source's current D is above the seed's own median D, and
  when ON the drive is scaled by 1/0.500 = 2.0, so the time-averaged
  drive equals A = 0.02. Directly comparable to Arm B (pooled,
  budget-preserving; frozen P 0.5220163015309199 at 0.50).
- **Arm Q — per-seed D-level gate, HALVED:** the same gate, scale 1.0.
  Directly comparable to Arm A (pooled, halved; frozen P
  0.459640825006667 at 0.50). It isolates the budget: if Q beats A,
  the per-seed threshold alone (at the same halved budget) recovers P.
- **Contrast.** Ungated vs Arms P and Q, same configuration throughout:
  empathy+blend+spooky, cascades ON (recursive chains as in v0.3.0),
  gamma 0, drive budget A = 0.02 (mean), source sigma 0.20, same 10
  seeds. "Ungated" is the v0.3.0 spooky configuration re-measured in
  this run.
- **Cliff sweep.** sigma_w in {0.20, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65,
  0.70}, all three modes, 10 seeds each. The cliff for a mode is the
  sigma_w where the 10-seed mean P crosses 0.60 downward, linearly
  interpolated on the fine grid {0.40, 0.45, 0.50, 0.55, 0.60, 0.65,
  0.70} only (same grid and edge rules as v0.4.0/v0.5.0).
- **Main condition for N1–N4 and N6:** sigma_w 0.50, all arms.

## Operational definitions (toy parameters, named as Jean named them)

- **Per-seed D-level gate (Arms P and Q).** At each tick t in the
  projection window (t >= TRANSIENT = 500), the drive is ON only while
  the source's CURRENT D — its overlap with its target psi at that tick
  — is above D_GATE_PER_SEED[seed], the seed's own median D (see
  calibration below). The gate multiplies the final per-site drive
  (after empathy allocation and cascade/spooky multipliers) by 2.0
  (Arm P) or 1.0 (Arm Q) when ON, and by 0 when OFF. Eureka detection
  and boost bookkeeping continue regardless of gate state. The gate
  consumes no RNG: it reads D, already computed for the source update.
  With d_gate = −infinity the gate is always ON and the run reproduces
  the ungated trajectory exactly (regression-gated below). No change
  to the gate code was needed: run_projection already takes d_gate as
  a per-run parameter; v0.6.0 passes a different frozen value per seed.
- **Per-seed thresholds (calibrated, then frozen).** The calibration is
  the v0.5.0 method applied per seed: a calibration diagnostic (not a
  judged run) computed the source D over ticks 500–1999 for the 10
  frozen seeds at source sigma 0.20 (empathy, gamma 0, cascade off —
  the source dynamics are the frozen v0.1.0 machinery, identical with
  or without projection since gamma = 0) and took each seed's MEDIAN
  over its 1500 ticks. Frozen values:
  seed 7: 0.9388361517588022; seed 21: 0.9554743247615083;
  seed 42: 0.898472402624074; seed 3: 0.9650454959883614;
  seed 11: 0.934492229675089; seed 13: 0.9171418840387645;
  seed 17: 0.9545942238782812; seed 23: 0.9543689478384958;
  seed 29: 0.9554566440699076; seed 31: 0.9497977700987719.
  Verification of the method, done before freezing: the POOLED median
  over the same 15,000 ticks is 0.9463587583991173 — exactly the frozen
  D_GATE (diff 0.0) — and the per-seed duties at the pooled threshold
  reproduce the v0.5.0 prereg's disclosed values exactly (seed 42:
  0.051, seed 13: 0.107, seed 7: 0.309, seed 11: 0.281, seed 17: 0.617,
  seed 23: 0.677, seed 29: 0.735, seed 21: 0.761, seed 31: 0.570, seed
  3: 0.891; all diffs 0.000). The calibration used only the source D
  dynamics; no projection outcome (P/W) was consulted, so no judged
  claim is fitted. Known property, disclosed before measuring: each
  seed's threshold is its own median over exactly the gate window
  (ticks 500–1999, 1500 ticks, odd count), and the source trajectory is
  identical with or without the gate (gamma = 0), so each seed's
  realized duty in the judged runs is 750/1500 = 0.500 exactly — the
  N4 check holds by construction, and it is a design check, not a
  discovery. The per-seed medians span 0.898–0.965, the same spread as
  D* (0.898–0.962): the pooled threshold's heterogeneity is exactly
  the D* spread, and the per-seed threshold removes it.
- **Budget-preserving scale.** SCALE_P = 2.0 = 1/0.500, where 0.500 is
  the per-seed calibration duty (each seed's median, by construction).
  What "budget-preserving" means, honestly: the time-averaged drive
  equals A × (realized duty / calibration duty). The realized duty is
  0.500 exactly for every seed (see above), so the realized mean drive
  factor (duty × scale) is 1.000 exactly for Arm P and 0.500 exactly
  for Arm Q; both are reported as diagnostics, not assumed.
- **Duty cycle.** Fraction of projection-window ticks (1500 ticks,
  t = 500–1999) with the drive ON, per run; reported per arm as the
  10-seed mean at each sigma_w, with the per-seed values at 0.50.

## Toy (classical only; v0.1.0–v0.5.0 machinery unchanged)

- Two rings, N = 48. Source pattern psi_i = 2*pi*i/N. World native pattern
  chi_i = psi_i + 1.0 rad. Same dynamics as v0.1.0–v0.5.0 (Euler, dt = 0.1,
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

- **N1 — Arm P beats ungated on P at sigma_w 0.50.** P[P, 0.50] −
  P[ungated, 0.50] >= +0.05. Reasoning: if the pooled threshold was
  the flaw, removing it while keeping the D-level proxy and the full
  drive budget should let the clearer moments lift P above the time
  average — the silenced seeds (42, 13, 11) broadcast again, and the
  ON moments are still the clearer ones (the D-level clarity gap,
  +0.0346 in v0.5.0, is a per-seed property that survives the
  threshold change). The bar is +0.05, the same as v0.5.0's M1,
  because the expected gain is the same kind of effect with the
  starvation removed. This is the decisive test (see the decision
  rule below).
- **N2 — Arm P beats Arm B (pooled, budget-preserving) on P at
  sigma_w 0.50.** P[P, 0.50] − 0.5220163015309199 >= +0.05, where
  0.5220163015309199 is the frozen v0.5.0 Arm B 10-seed mean P at 0.50
  (exact value from results_projection_v0.5.0_data.json; the task
  freezes it as 0.522). Reasoning: P and B differ ONLY in the
  threshold (per-seed vs pooled) — same proxy, same scale, same
  configuration — so this difference isolates the threshold. The bar
  is +0.05: the pooled arm's deficit against ungated was −0.062, and
  the starved seeds alone account for most of it (seed 42 alone
  contributes (0.021 − 0.516)/10 = −0.0495 to the Arm B mean).
- **N3 — Arm P beats ungated on P+W at sigma_w 0.50.** (P+W)[P, 0.50]
  − (P+W)[ungated, 0.50] >= +0.03. Reasoning: the rescue must not be
  bought entirely with W — the concentrated bursts carry intention
  while the world rests between them, so the joint order should rise.
  The bar is lower than N1's because W can fall even as P rises (the
  v0.4.0/v0.5.0 sign flip: at high heat the drive is the only ordering
  force, so a different drive shape can cost W while gaining P).
- **N4 — per-seed duties for Arm P at sigma_w 0.50 ALL lie in
  [0.40, 0.60].** Reasoning: the design check — no seed starved
  (seed 42's pooled duty was 0.051; it must be ~0.5 here) and no seed
  always-on. As disclosed above this holds by construction (each
  seed's threshold is its own median over exactly the gate window),
  and the run reports the realized per-seed duties to confirm the
  construction, not to discover them.
- **N5 — the cliff moves right with Arm P vs ungated.** cliff[P] −
  cliff[ungated] >= +0.05 in sigma_w units (cliffs interpolated as
  defined above; frozen ungated cliff = 0.478 from v0.4.0/v0.5.0).
  The claim is judged on the re-measured difference in this run; the
  frozen 0.478 is the reference the re-measured ungated cliff must
  match (within 0.005) or the discrepancy is reported as a finding.
  Reasoning: if concentration holds P higher into the heat, the 0.60
  crossing must move right by at least one fine-grid step.
- **N6 (genuine falsifier) — Arm P's advantage is largest near the
  cliff.** (P[P] − P[ungated]) at sigma_w 0.50 minus that at sigma_w
  0.20 >= +0.05. Reasoning: at low heat the ungated projection is
  already clear (P 0.740 spooky at 0.20), so concentration adds
  nothing; near the cliff the average is broken and the clear moments
  are what survive. This is the claim most likely to be wrong, and it
  is allowed to fail: concentration could help everywhere equally (a
  general drive-shaping effect), or nowhere (the bursts are too short
  for the world to follow), or most at low heat (where the gate fires
  in the longest spells).

## Decision rule (frozen)

- **If N1 fails** — if per-seed D-gating still loses to ungated —
  then gating itself is dead in this toy: five gate designs
  (steadiness halved, D-level halved, D-level budget-restored,
  variance budget-restored, per-seed D-level budget-restored) will
  all have lost to the time average, and the arc moves on to a
  DIFFERENT mechanism. The leading next candidate, named here and NOT
  built here: **continuous amplitude modulation by D** — no ON/OFF
  gate at all; the drive is scaled continuously by the source's
  current clarity (e.g. drive ∝ D itself, or ∝ the rank of D within
  the seed's own distribution), so the world always receives
  something and clearer moments receive more. It removes the OFF
  ticks entirely — the cost every gate has paid — while keeping the
  clarity weighting that was the gates' only idea. The results file
  must name this candidate if N1 fails, and must not build it.
- **If N1 passes** — the proxy was right and the pooled threshold was
  the flaw. The arc's next question is then whether the win survives
  a finer threshold (e.g. per-seed 75th percentile, duty 0.25 with
  scale 4.0) or a different budget shape, and the results file must
  say which of those is sharpest.

## What would falsify the idea in this toy

- N2 failing while N1 passes: Arm P beats ungated but not Arm B —
  impossible if the threshold is the only difference and B is the
  pooled version, unless the per-seed threshold changes which moments
  are selected in a way that hurts (e.g. seed 3, whose median is
  0.965, now broadcasts only on its clearest half, and its clearest
  half is worse for the world than its average half). The threshold
  would then be load-bearing in the wrong direction.
- N2 passing while N1 fails: the per-seed threshold beats the pooled
  one but still loses to the time average — the heterogeneity was real
  but gating itself is dead (the decision rule's first branch).
- N3 failing while N1 passes: the rescue is bought with W — the
  concentrated bursts push the world toward psi so hard during ON
  ticks that the world loses chi faster than the OFF ticks let it
  recover.
- N4 failing: the construction is broken (a seed's realized duty
  outside [0.40, 0.60]) — that would mean the source trajectory in
  the judged runs differs from the calibration trajectory, which
  would itself be a finding about the machinery (gamma = 0 should
  make them identical).
- N5 failing: the cliff does not move — Arm P lifts P at every sigma_w
  by the same amount (a vertical shift, not a rightward one), or lifts
  nothing, so the crossing stays put.
- N6 failing: Arm P's advantage is flat across heat (a general effect,
  not a cliff effect), or reversed (it helps most at low heat).

## Diagnostics (measured, not judged)

- P/W/P+W per sigma_w on the grid, ungated + Arms P and Q, with
  D_src, duty, realized mean drive factor (duty × scale), chain means
  and eureka rates (does per-seed gating change the cascades?).
- Per-seed P at 0.50 for ungated, P, Q (how many seeds >= 0.60; seed
  42 in particular, against its frozen Arm B value 0.021 and ungated
  0.516).
- Per-seed duties at 0.50 for Arms P and Q (all ~0.500 by
  construction), and duty at 0.20 and 0.70.
- Mean D during ON ticks vs OFF ticks for Arms P and Q (does the
  per-seed gate still select clearer moments? Compare with v0.5.0's
  +0.0346 for the pooled D-level gate) and mean 50-tick variance ON
  vs OFF.
- Cliff positions (interpolated) for ungated, P, Q, with the
  bracketing pair shown.
- Pooled-threshold reproduction (regression gate 8): Arm B values
  re-measured with d_gate = D_GATE vs the frozen v0.5.0 values.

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
   with gate_var = infinity) and the new Arms P/Q (d_gate = −infinity).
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
8. NEW: the per-seed gate run with a POOLED threshold reproduces the
   frozen v0.5.0 Arm B values within 1e-12 — the 10-seed mean P/W at
   sigma_w 0.50 (P = 0.5220163015309199, W = 0.7174194153809561) and
   the seed-7 P/W at sigma_w 0.50 (P = 0.6054428080844207,
   W = 0.6501716049906606), from results_projection_v0.5.0_data.json,
   run as d_level with d_gate = D_GATE (the pooled median) and
   gate_scale = 2.0. (Proves the per-seed refactor changed nothing:
   the same code path with a single pooled value gives Arm B exactly.)

## Limits (restated, plus the gates)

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
equals A only when the realized duty equals the calibration duty.**
A eureka is a threshold crossing (local cos >= 0.9), not a discovery; a
chain is threshold crossings linked within 20 ticks through ring
neighbours, not a chain of insights. "World" is a second ring of
oscillators, not a place. No claim about real minds, brains, or living
organisms. A FAIL is a result about the toy.
