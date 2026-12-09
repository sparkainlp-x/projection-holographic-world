# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Preregistration — Continuous amplitude modulation by D: projection-holographic-world, v0.7.0

**Frozen before measurement, December 8, 2026. No bar in this file was fitted
to measured data. The bars O1–O6 are the task's, unchanged. v0.1.0's,
v0.2.0's, v0.3.0's, v0.4.0's, v0.5.0's and v0.6.0's preregs and results
are untouched; this file extends them, it does not revise them.**

## The idea (Jean's directive)

"Do all logic for maximum scientific outcomes" — run the experiment the
v0.6.0 results named as the sharp next one, and do NOT build another
gate. v0.6.0 fired the prereg's decision rule: gating is dead in this
toy. Five gate designs lost to the time average — steadiness halved
(v0.4.0, −0.091), D-level halved (v0.5.0 Arm A, −0.124), D-level
budget-restored (v0.5.0 Arm B, −0.062), variance budget-restored
(v0.5.0 Arm C, −0.034), and per-seed D-level budget-restored (v0.6.0
Arm P, −0.013) — and the deficit shrank at every step (0.091 → 0.062
→ 0.034 → 0.013) as the proxy, the budget and the heterogeneity were
fixed one by one, without ever crossing zero. The mechanism, with all
confounds removed: the world integrates the drive over times longer
than a clear spell, so half the ticks at double drive cannot beat all
the ticks at single drive, even when the ON ticks are clearer (+3.3%).
v0.7.0 removes the OFF ticks entirely — the cost every gate has paid —
while keeping the clarity weighting that was the gates' only idea:
**continuous amplitude modulation by D.** The drive is scaled
continuously by the source's current clarity, so the world always
receives something and clearer moments receive more.

- **Variant M1 — drive ∝ D (linear in the source's current overlap
  D), mean-preserving:** at each projection tick t, the final per-site
  drive is multiplied by w(t) = D(t) / mean_D[seed], where mean_D[seed]
  is the seed's mean D over the calibration window (see below) and D(t)
  is the source's current overlap at that tick. The time-averaged drive
  is A × mean(D over the projection window) / mean_D[seed] = A exactly
  (the projection window IS the calibration window and the source
  trajectory is identical — gamma = 0 — so the two means are the same
  multiset summed in the same order). Known property, disclosed before
  measuring: D is concentrated near 0.94 (per-seed means 0.899–0.962,
  per-seed ranges 0.81–0.99), so the linear contrast is WEAK: D = 0.98
  vs D = 0.90 is only a 1.09x weight ratio, and the mean weight above
  the median vs below it is about 1.04x. M1 is the honest weak-contrast
  control: if even this fails, the failure is not for lack of trying
  the gentle version.
- **Variant M2 — drive ∝ RANK of D within the seed's own
  distribution:** at each projection tick t, rank(t) = (number of the
  seed's calibration D-values strictly below D(t) + 0.5) / 1500 — the
  midrank of the current D within the seed's own calibration
  distribution — and the final per-site drive is multiplied by
  w(t) = 2 × rank(t). The mean of rank over the calibration window is
  exactly 0.5 (the midranks of 1500 values average to 0.5), so the
  time-averaged drive is A exactly, by the same window identity as
  M1. Rank gives full 0–1 contrast regardless of D's concentration:
  the mean weight above the median is 1.5 and below it is 0.5, a 3.0x
  contrast, against M1's ~1.04x. M2 is the strong-contrast variant.
- **Contrast.** Ungated vs M1 vs M2, same configuration throughout:
  empathy+blend+spooky, cascades ON (recursive chains as in v0.3.0),
  gamma 0, drive budget A = 0.02 (mean), source sigma 0.20, same 10
  seeds. "Ungated" is the v0.3.0 spooky configuration re-measured in
  this run. No gate is active in any arm: there are no OFF ticks.
- **Cliff sweep.** sigma_w in {0.20, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65,
  0.70}, all three modes, 10 seeds each. The cliff for a mode is the
  sigma_w where the 10-seed mean P crosses 0.60 downward, linearly
  interpolated on the fine grid {0.40, 0.45, 0.50, 0.55, 0.60, 0.65,
  0.70} only (same grid and edge rules as v0.4.0–v0.6.0).
- **Main condition for O1–O4 and O6:** sigma_w 0.50, all arms.

## Operational definitions (toy parameters, named as Jean named them)

- **Continuous amplitude modulation (M1 and M2).** At each tick t in
  the projection window (t >= TRANSIENT = 500), the final per-site
  drive — after empathy allocation and after cascade/spooky
  multipliers — is multiplied by the weight w(t) defined above. The
  weight uses D(t), the source's current overlap computed at the start
  of tick t (the same D the gates read). Eureka detection and boost
  bookkeeping continue regardless of modulation. The modulation
  consumes no RNG. The weight is never zero: M1's weight is D/mean
  with D > 0 on every calibration tick (minimum D across all seeds is
  0.8125, see below), and M2's weight is 2 × midrank, whose minimum
  is 2 × 0.5/1500 = 0.00067. The world always receives something.
- **Calibration (frozen, source-only, no P/W consulted).** The
  calibration is the v0.6.0 method: a calibration diagnostic (not a
  judged run) computed the source D over ticks 500–1999 for the 10
  frozen seeds at source sigma 0.20 (empathy, gamma 0, cascade off —
  the source dynamics are the frozen v0.1.0 machinery, identical with
  or without projection since gamma = 0). For each seed it recorded
  the 1500 D values (sorted, for the M2 rank) and their mean (for the
  M1 divisor). Frozen per-seed values (computed December 8, 2026,
  before this prereg was written; the diagnostic is deterministic and
  the run script recomputes it and verifies it against these numbers
  before judging):

  | seed | mean D | median D | q1 | q3 | min D | max D |
  |---|---|---|---|---|---|---|
  | 7 | 0.9316769138085436 | 0.9388361517588022 | 0.9150139619110622 | 0.9491126134947492 | 0.8535820921231084 | 0.9681592214039391 |
  | 21 | 0.9549047719249402 | 0.9554743247615083 | 0.9466249976609868 | 0.9654601876890534 | 0.9083177325580526 | 0.9854651213694812 |
  | 42 | 0.8990500375556314 | 0.8984724026240740 | 0.8757048077284785 | 0.9244873754546610 | 0.8221315227012377 | 0.9558806834567707 |
  | 3 | 0.9621595222541833 | 0.9650454959883614 | 0.9543265198855601 | 0.9712089887115851 | 0.9251464647724061 | 0.9862708148252457 |
  | 11 | 0.9307713667032005 | 0.9344922296750890 | 0.9162448132242452 | 0.9480992761538085 | 0.8549226395208346 | 0.9732819143290561 |
  | 13 | 0.9136043136792679 | 0.9171418840387645 | 0.8977210749591712 | 0.9349041819027564 | 0.8125136635528841 | 0.9659149345240395 |
  | 17 | 0.9482641234382758 | 0.9545942238782812 | 0.9356028284947320 | 0.9672511359686146 | 0.8705090074795327 | 0.9839978059638573 |
  | 23 | 0.9522737529456582 | 0.9543689478384958 | 0.9397973302537038 | 0.9655206068028908 | 0.8991650252439701 | 0.9882357267170075 |
  | 29 | 0.9537951531175767 | 0.9554566440699076 | 0.9459197540403828 | 0.9638365797244171 | 0.8969105993861803 | 0.9813697087859764 |
  | 31 | 0.9477278172754876 | 0.9497977700987719 | 0.9364975800495542 | 0.9631349224191598 | 0.8812851795545172 | 0.9828492245217126 |

  Verification of the method, done before freezing: the per-seed
  medians reproduce the frozen D_GATE_PER_SEED values exactly (diff
  0.0 for all 10 seeds) and the pooled median over the same 15,000
  ticks is 0.9463587583991173 — exactly the frozen D_GATE (diff 0.0).
  The calibration used only the source D dynamics; no projection
  outcome (P/W) was consulted, so no judged claim is fitted. Known
  properties, disclosed before measuring: (a) the realized mean drive
  factor is 1.000 for both variants (the projection window is exactly
  the calibration window, and the source trajectory is identical with
  or without modulation since gamma = 0) — it is reported as a
  diagnostic, not assumed; (b) the minimum D across all seeds is
  0.8125, so M1's weight is always positive and no clamp is needed
  (no clamp is applied — if a weight ever went negative it would show
  up in the diagnostics as a negative minimum weight); (c) M2's mean
  weight above the median is 1.5 and below it is 0.5 by construction
  of the midrank, a 3.0x contrast, against M1's ~1.04x.
- **Mean drive factor.** The diagnostic mean_gate_scale is replaced
  for modulated runs by mean_weight (the mean of w(t) over the
  projection window). It must be 1.000 (within 1e-9) for both variants
  at every sigma_w; a deviation would mean the realized drive budget
  drifted, which would itself be a finding about the machinery.

## Toy (classical only; v0.1.0–v0.6.0 machinery unchanged)

- Two rings, N = 48. Source pattern psi_i = 2*pi*i/N. World native pattern
  chi_i = psi_i + 1.0 rad. Same dynamics as v0.1.0–v0.6.0 (Euler, dt = 0.1,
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

- **O1 — M1 beats ungated on P at sigma_w 0.50.** P[M1, 0.50] −
  P[ungated, 0.50] >= +0.05. Reasoning: the linear weight gives the
  clearer moments up to ~1.09x the drive of the least clear ones
  while never zeroing any tick, so the world receives the intention
  continuously with a gentle clarity tilt. The bar is +0.05, the same
  as the gate versions' decisive bars, because the expected gain is
  the same kind of effect with the OFF-tick cost removed. M1 is
  expected to be the weaker variant — its contrast is only ~1.04x
  above vs below the median — so O1 passing would be a surprise in
  the strong direction: even a whisper of weighting would beat the
  average.
- **O2 — M2 beats ungated on P at sigma_w 0.50.** P[M2, 0.50] −
  P[ungated, 0.50] >= +0.05. Reasoning: the rank weight gives the
  clearer half of ticks 3x the drive of the less clear half (1.5 vs
  0.5 mean weight) while never zeroing any tick, so the world receives
  the intention concentrated into the clear moments without the
  50%-duty silence that killed every gate. If the gates' problem was
  the OFF ticks rather than the weighting itself, M2 is where the win
  shows up. Same +0.05 bar as O1.
- **O3 — M2 beats M1 on P at sigma_w 0.50.** P[M2, 0.50] −
  P[M1, 0.50] >= +0.02. Reasoning: rank gives stronger contrast than
  linear-in-D (3.0x vs ~1.04x above vs below the median), so if
  weighting helps at all, the stronger weighting should help more.
  The bar is +0.02, lower than O1/O2's, because the two variants
  differ only in contrast strength and the linear variant is already
  expected to be near zero.
- **O4 — the better of M1/M2 beats ungated on P+W at sigma_w 0.50.**
  max(P+W[M1], P+W[M2])[0.50] − (P+W)[ungated, 0.50] >= +0.03.
  Reasoning: the win must not be bought entirely with W — the
  weighted drive carries intention while the world rests between
  clearer moments, so the joint order should rise. The bar is lower
  than O1/O2's because W can fall even as P rises (the v0.4.0–v0.6.0
  sign flip: at high heat the drive is the only ordering force, so a
  different drive shape can cost W while gaining P).
- **O5 — the cliff moves right with the better variant vs ungated.**
  cliff[better] − cliff[ungated] >= +0.05 in sigma_w units (cliffs
  interpolated as defined above; frozen ungated cliff = 0.478 from
  v0.4.0–v0.6.0). The claim is judged on the re-measured difference
  in this run; the frozen 0.478 is the reference the re-measured
  ungated cliff must match (within 0.005) or the discrepancy is
  reported as a finding. Reasoning: if weighting holds P higher into
  the heat, the 0.60 crossing must move right by at least one
  fine-grid step.
- **O6 (genuine falsifier) — the better variant's advantage is largest
  near the cliff.** (P[better] − P[ungated]) at sigma_w 0.50 minus
  that at sigma_w 0.20 >= +0.05, where "better" is the variant with
  the larger P at 0.50 (frozen by the O1/O2 outcome, not chosen after
  seeing 0.20). Reasoning: at low heat the ungated projection is
  already clear (P 0.740 spooky at 0.20), so weighting adds nothing;
  near the cliff the average is broken and the clear moments are what
  survive. This is the claim most likely to be wrong, and it is
  allowed to fail: weighting could help everywhere equally (a general
  drive-shaping effect), or nowhere (the world low-passes even a
  continuous weight), or most at low heat.

## Decision rule (frozen)

- **If NEITHER variant beats ungated on P at 0.50** (O1 and O2 both
  fail) — then even clarity-weighted continuous drive cannot beat the
  time average: the world's low-pass integration defeats weighting
  entirely, not just gating. The arc moves on to a DIFFERENT
  mechanism. The leading next candidate, named here and NOT built
  here: **drive the world with the source's PHASES, not its clarity
  — a direct phase-locked broadcast**, i.e. replace the empathy
  allocation's drive shape with the source's own instantaneous
  phases (a coherent feed-forward of theta_j into the world, rather
  than a scalar weight on the existing sin(theta_j − phi_j) drive),
  or, as a second candidate, **lengthen the world's integration by
  slowing the world** (a smaller world dt, so the world follows the
  source's clear spells instead of averaging them away). The results
  file must name the leading candidate if O1 and O2 both fail, and
  must not build it.
- **If a variant passes** — weighting without OFF ticks is the answer
  and the gates were the problem all along. The arc's next question
  is then whether the win survives a stronger contrast (e.g. drive ∝
  rank^2, or drive ∝ exp(D)) or a different budget shape, and the
  results file must say which of those is sharpest.

## What would falsify the idea in this toy

- O1 passing while O2 fails: the gentle linear weight beats the
  average but the strong rank weight does not — weighting would then
  be non-monotonic in contrast strength, which would point at the
  rank's extreme weights (near-zero drive on the least clear ticks,
  near-double on the clearest) hurting more than the weighting helps.
  The rank would be too strong, not too weak.
- O2 passing while O1 fails: the expected order — strong contrast
  wins where weak contrast does not. The idea survives in its strong
  form only.
- O3 failing while O2 passes: M2 beats ungated but not M1 — the two
  variants would be within 0.02 of each other, so contrast strength
  would not matter, only the presence of any weighting. The
  weighting, not its strength, would be the lever.
- O4 failing while O1 or O2 passes: the win is bought with W — the
  weighted drive pushes the world toward psi so hard during clear
  moments that the world loses chi faster than the less clear moments
  let it recover.
- O5 failing: the cliff does not move — the better variant lifts P at
  every sigma_w by the same amount (a vertical shift, not a rightward
  one), or lifts nothing, so the crossing stays put.
- O6 failing: the better variant's advantage is flat across heat (a
  general effect, not a cliff effect), or reversed (it helps most at
  low heat).
- Mean drive factor deviating from 1.000 by more than 1e-9 for either
  variant: the budget would have drifted, and the comparison against
  ungated would be confounded by a different mean drive. That would
  be a machinery finding, reported as one, and the claims would be
  judged on the measured numbers with the drift disclosed.

## Diagnostics (measured, not judged)

- P/W/P+W per sigma_w on the grid, ungated + M1 + M2, with D_src,
  mean weight (must be 1.000), realized contrast (mean weight above
  the median D vs below it, and their ratio), chain means and eureka
  rates (does continuous weighting change the cascades?).
- Per-seed P at 0.50 for ungated, M1, M2 (how many seeds >= 0.60;
  seed 42 in particular, against its frozen Arm P value 0.517 and
  ungated 0.516).
- Realized contrast per variant at 0.50: M1's weight above vs below
  the median (expected ~1.04x) and M2's (expected 3.0x), with the
  weight range (min/max) per variant.
- Mean D during high-weight vs low-weight ticks for M2 (does the rank
  weight track clarity? It must, by construction — the diagnostic
  confirms the construction, not a discovery).
- Cliff positions (interpolated) for ungated, M1, M2, with the
  bracketing pair shown.
- Constant-weight reproduction (regression gate 9): each variant with
  its weight frozen to a constant reproduces the frozen v0.3.0 spooky
  seed-7 P/W (see gates below).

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
8. The per-seed gate run with a POOLED threshold reproduces the
   frozen v0.5.0 Arm B values within 1e-12 — the 10-seed mean P/W at
   sigma_w 0.50 (P = 0.5220163015309199, W = 0.7174194153809561) and
   the seed-7 P/W at sigma_w 0.50 (P = 0.6054428080844207,
   W = 0.6501716049906606), from results_projection_v0.5.0_data.json,
   run as d_level with d_gate = D_GATE (the pooled median) and
   gate_scale = 2.0. (Proves the per-seed refactor changed nothing:
   the same code path with a single pooled value gives Arm B exactly.)
9. NEW: each modulation variant with its weight frozen to a constant
   reproduces the frozen v0.3.0 spooky empathy P/W for seed 7 at the
   main condition (P = 0.7538153190229306, W = 0.8205925202488346)
   within 1e-12 — M1 with the weight override 1.0 (D replaced by its
   calibration mean) and M2 with the weight override 1.0 (rank
   replaced by 0.5). (Proves the modulation code path is an exact
   no-op at constant weight: a constant weight of 1.0 is the ungated
   drive.)
   NEW (calibration verification, before judging): the recomputed
   calibration reproduces the frozen per-seed medians
   (D_GATE_PER_SEED, diff 0.0) and the frozen per-seed means
   (MOD_MEAN_PER_SEED, within 1e-12) and the pooled median
   (D_GATE, diff 0.0). (Proves the calibration the variants use is
   the frozen one.)

## Limits (restated, plus the modulation)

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
real sound. A eureka is a threshold crossing (local cos >= 0.9), not a
discovery; a chain is threshold crossings linked within 20 ticks through
ring neighbours, not a chain of insights. "World" is a second ring of
oscillators, not a place. No claim about real minds, brains, or living
organisms. A FAIL is a result about the toy.**
