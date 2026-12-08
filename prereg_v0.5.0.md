# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Preregistration — The D-level gate and budget-preserving gating: projection-holographic-world, v0.5.0

**Frozen before measurement, December 8, 2026. No bar in this file was fitted
to measured data. The bars M1–M6 are the task's, unchanged. v0.1.0's,
v0.2.0's, v0.3.0's and v0.4.0's preregs and results are untouched; this
file extends them, it does not revise them.**

## The idea (Jean's directive)

"Do all logic for maximum scientific outcomes" — run the experiment the
v0.4.0 results named as the sharp next one, and do NOT build another
variance gate. v0.4.0's coherence gate on steadiness HURT the projection
(P fell at every sigma_w: −0.082 at 0.20, −0.091 at 0.50, −0.100 at 0.70;
the cliff moved the wrong way, 0.478 → 0.400). The measured mechanism:
the gate buys only +1.4% clearer source (mean D 0.9460 ON vs 0.9324 OFF)
at the price of −50% drive — steadiness correlates only weakly with
clarity. Two confounded explanations remain, and v0.5.0 separates them
with three arms:

- **Arm A — D-level gate:** broadcast only when D itself is high. If the
  proxy was the problem, gating on clarity itself (not steadiness)
  should select much clearer moments than the variance gate did.
- **Arm B — D-level gate, BUDGET-PRESERVING:** the same gate, but when
  it is ON the drive is scaled up by 1/duty so the time-averaged drive
  still equals A = 0.02. If concentration into clear moments works at
  all, it should work here — the drive budget is held constant.
- **Arm C — variance gate, BUDGET-PRESERVING:** the v0.4.0 gate (same
  GATE_VAR, same duty 0.500) with the drive scaled 2.0 when ON. Control
  arm: it isolates whether the halving was the problem, independent of
  the proxy. If C beats the v0.4.0 gate but A does not, the halving was
  the problem and the proxy was not. If B passes but A and C fail, the
  reading is that budget-preservation matters and the proxy does not.
  If all fail, C5 stands and gating cannot beat the time average in
  this toy at all.

## Operational definitions (toy parameters, named as Jean named them)

- **D-level gate (Arms A and B).** At each tick t in the projection
  window (t >= TRANSIENT = 500), the drive is ON only while the
  source's CURRENT D — its overlap with its target psi at that tick —
  is above D_GATE. The gate multiplies the final per-site drive (after
  empathy allocation and cascade/spooky multipliers) by 1 (Arm A) or
  by SCALE_B = 2.0 (Arm B) when ON, and by 0 when OFF. Eureka
  detection and boost bookkeeping continue regardless of gate state.
  The gate consumes no RNG: it reads D, already computed for the
  source update. With d_gate = −infinity the gate is always ON and
  the run reproduces the ungated trajectory exactly (regression-gated
  below).
- **D_GATE (calibrated, then frozen).** D_GATE = 0.9463587583991173.
  How it was set: a calibration diagnostic (not a judged run) computed
  the source D over ticks 500–1999 for the 10 frozen seeds at source
  sigma 0.20 (empathy, gamma 0, cascade off — the source dynamics are
  the frozen v0.1.0 machinery, identical with or without projection
  since gamma = 0). The pooled median over 15,000 ticks is
  0.9463587583991173 (pooled mean 0.939423; quartiles 0.925562 /
  0.946359 / 0.960379). D_GATE is that median, so the gate fires on
  about half the ticks by construction (calibration duty 0.500). The
  calibration used only the source D dynamics; no projection outcome
  (P/W) was consulted, so no judged claim is fitted. The threshold is
  one frozen number for all sigma_w: the gate is on the SOURCE (sigma
  fixed at 0.20), and world heat does not touch the source (gamma = 0).
  Known property, disclosed before measuring: per-seed duties at the
  pooled median vary widely (seed 42: 0.051, seed 13: 0.107, seed 7:
  0.309, seed 11: 0.281, seed 17: 0.617, seed 23: 0.677, seed 29:
  0.735, seed 21: 0.761, seed 31: 0.570, seed 3: 0.891), because D*
  varies across seeds (0.898–0.962). The D-level gate is therefore
  also, in effect, a per-seed gate: high-D* seeds broadcast most of
  the time, low-D* seeds mostly stay silent. That heterogeneity is
  part of the experiment, not a flaw in the calibration; per-seed
  duties are reported as a diagnostic.
- **Budget-preserving scale.** SCALE_B = 2.0 = 1/DUTY_D, where DUTY_D
  = 0.500 is the calibration duty of the D-level gate (fraction of
  pooled calibration ticks with D >= D_GATE, exactly 0.500000). SCALE_C
  = 2.0 = 1/0.500, where 0.500 is the frozen v0.4.0 variance-gate duty.
  Both scales are frozen numbers, set before measuring. What
  "budget-preserving" means, honestly: the time-averaged drive equals
  A × (realized duty / calibration duty). When the realized duty in a
  run equals the calibration duty, the mean drive is exactly A = 0.02;
  per-run realized duties differ (the variance gate's per-seed duties
  ranged 0.218–0.767 in v0.4.0), so the realized mean drive factor
  (duty × scale) is reported per arm per sigma_w as a diagnostic, not
  assumed to be 1. The scale is applied to the final per-site drive,
  after empathy allocation and cascade/spooky multipliers — the same
  place the v0.4.0 gate multiplies.
- **Variance gate (Arm C and the v0.4.0 reproduction arm V).** Identical
  to v0.4.0: drive ON only while the variance of D over the last 50
  ticks is below GATE_VAR = 4.8905517883035454e-05. Arm C scales the
  ON drive by SCALE_C = 2.0. Arm V is the v0.4.0 gate unchanged (scale
  1.0), re-measured in this run as a refactor-reproduction check; it
  is a diagnostic arm, not a judged one.
- **Contrast.** Ungated vs Arms A, B, C (and diagnostic arm V), same
  configuration throughout: empathy+blend+spooky, cascades ON
  (recursive chains as in v0.3.0), gamma 0, drive budget A = 0.02
  (mean), source sigma 0.20, same 10 seeds. "Ungated" is the v0.3.0
  spooky configuration re-measured in this run.
- **Cliff sweep.** sigma_w in {0.20, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65,
  0.70}, all five modes, 10 seeds each. The cliff for a mode is the
  sigma_w where the 10-seed mean P crosses 0.60 downward, linearly
  interpolated on the fine grid {0.40, 0.45, 0.50, 0.55, 0.60, 0.65,
  0.70} only (same grid and edge rules as v0.4.0): find the first
  adjacent pair (s_lo, s_hi) with P(s_lo) >= 0.60 > P(s_hi); cliff =
  s_lo + (P(s_lo) − 0.60) / (P(s_lo) − P(s_hi)) * (s_hi − s_lo). If
  P < 0.60 already at 0.40, cliff = 0.40 (reported as <= 0.40). If
  P >= 0.60 at 0.70, cliff = 0.70 (reported as >= 0.70).
- **Duty cycle.** Fraction of projection-window ticks (1500 ticks,
  t = 500–1999) with the drive ON, per run; reported per arm as the
  10-seed mean at each sigma_w, with the per-seed range at 0.50.
- **Main condition for M1–M4 and M6:** sigma_w 0.50, all arms.

## Toy (classical only; v0.1.0–v0.4.0 machinery unchanged)

- Two rings, N = 48. Source pattern psi_i = 2*pi*i/N. World native pattern
  chi_i = psi_i + 1.0 rad. Same dynamics as v0.1.0–v0.4.0 (Euler, dt = 0.1,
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

- **M1 — Arm B beats ungated on P at sigma_w 0.50.** P[B, 0.50] −
  P[ungated, 0.50] >= +0.05. Reasoning: concentration into clear
  moments at constant mean drive should recover the fidelity the
  halved drive lost in v0.4.0, and then some: the world receives the
  full budget, only when the source is actually clear (D above its
  own median). The bar is +0.05, half of v0.4.0's K1 bar, because the
  D-level gate selects moments that are only modestly clearer than
  average (D quartiles 0.926–0.960 around a 0.946 median) — the
  expected gain is a fraction of the v0.4.0 hope, not the whole of it.
- **M2 — Arm B beats ungated on P+W at sigma_w 0.50.** (P+W)[B, 0.50]
  − (P+W)[ungated, 0.50] >= +0.03. Reasoning: the rescue must not be
  bought entirely with W — the concentrated bursts carry intention
  while the world rests between them, so the joint order should rise.
  The bar is lower than M1's because W can fall even as P rises (the
  v0.4.0 sign flip: at high heat the drive is the only ordering force,
  so a different drive shape can cost W while gaining P).
- **M3 — Arm A beats the v0.4.0 variance gate on P at sigma_w 0.50.**
  P[A, 0.50] − 0.493 >= +0.05, where 0.493 is the frozen v0.4.0
  gated P at 0.50 (10-seed mean 0.492958 from the v0.4.0 data file).
  Reasoning: if the proxy was the problem, gating on D level — clarity
  itself — should select much clearer moments than gating on
  steadiness did (v0.4.0 bought only +1.4% clearer source), and P
  should recover toward the ungated 0.584 even at half duty. The bar
  is +0.05 against the frozen value; the re-measured arm V in this run
  is the consistency check on that frozen value (regression gate 7).
- **M4 — Arm C beats the v0.4.0 variance gate on P at sigma_w 0.50.**
  P[C, 0.50] − 0.493 >= +0.05 (same frozen 0.493). Reasoning: if the
  halving was the problem, restoring the mean drive at the same gate
  should recover most of the lost P — the variance gate's own
  v0.4.0 deficit was −0.091 against ungated, so +0.05 against the
  gated value is a partial recovery, not a full one.
- **M5 — the cliff moves right with Arm B vs ungated.** cliff[B] −
  cliff[ungated] >= +0.05 in sigma_w units (cliffs interpolated as
  defined above; frozen ungated cliff = 0.478 from v0.4.0). The claim
  is judged on the re-measured difference in this run; the frozen
  0.478 is the reference the re-measured ungated cliff must match
  (within 0.005) or the discrepancy is reported as a finding. Reasoning:
  if concentration holds P higher into the heat, the 0.60 crossing
  must move right by at least one fine-grid step.
- **M6 (genuine falsifier) — Arm B's advantage is largest near the
  cliff.** (P[B] − P[ungated]) at sigma_w 0.50 minus that at sigma_w
  0.20 >= +0.05. Reasoning: at low heat the ungated projection is
  already clear (P 0.740 spooky at 0.20), so concentration adds
  nothing; near the cliff the average is broken and the clear moments
  are what survive. This is the claim most likely to be wrong, and it
  is allowed to fail: concentration could help everywhere equally (a
  general drive-shaping effect), or nowhere (the bursts are too short
  for the world to follow), or most at low heat (where the gate fires
  in the longest spells).

## What would falsify the idea in this toy

- M1 failing while M4 passes: concentration works, but only through
  the drive budget — the D-level proxy adds nothing over the variance
  proxy once the budget is restored. The proxy was not the problem.
- M1 and M4 both failing: neither the proxy nor the halving was the
  problem — gating cannot beat the time average in this toy at all,
  and C5 stands for a second, sharper reason.
- M3 failing while M4 passes: the variance proxy is as good as the
  D-level proxy; steadiness and clarity select the same moments.
- M3 passing while M1 fails: the D-level proxy IS better than
  steadiness, but half duty still loses to the full budget — the
  proxy matters and the budget matters, and only both together win.
- M2 failing while M1 passes: the rescue is bought with W — the
  concentrated bursts push the world toward psi so hard during ON
  ticks that the world loses chi faster than the OFF ticks let it
  recover.
- M5 failing: the cliff does not move — Arm B lifts P at every sigma_w
  by the same amount (a vertical shift, not a rightward one), or lifts
  nothing, so the crossing stays put.
- M6 failing: Arm B's advantage is flat across heat (a general effect,
  not a cliff effect), or reversed (it helps most at low heat, where
  the source is clearest and the gate fires in long spells).

## Diagnostics (measured, not judged)

- P/W/P+W per sigma_w on the grid, ungated + Arms A, B, C (+ V), with
  D_src, duty, realized mean drive factor (duty × scale), chain means
  and eureka rates (does gating change the cascades?).
- Per-seed P at 0.50 for ungated, A, B, C (how many seeds >= 0.60).
- Per-seed duties at 0.50 for Arms A and B (the pooled-median
  heterogeneity), and duty at 0.20 and 0.70.
- Mean D during ON ticks vs OFF ticks for Arms A and B (does the
  D-level gate actually select clearer moments? Compare with v0.4.0's
  +0.0136 for the variance gate) and mean 50-tick variance ON vs OFF.
- Cliff positions (interpolated) for ungated, A, B, C, with the
  bracketing pair shown.
- Arm V (v0.4.0 gate re-measured) P/W at 0.50 vs the frozen v0.4.0
  values, as a refactor check.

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
5. NEW: EACH gated arm forced ON with scale 1.0 reproduces the frozen
   v0.3.0 spooky empathy P/W for seed 7 at the main condition within
   1e-12 — Arm A/B with d_gate = −infinity, Arm C with gate_var =
   infinity. (Proves the new gate code paths are exact no-ops when
   forced ON.)
6. NEW: the ungated arm reproduces the frozen v0.4.0 ungated values:
   seed 7 at sigma_w 0.20 (P = 0.7538153190229306, W =
   0.8205925202488346) and the 10-seed mean P/W at sigma_w 0.50
   (P = 0.5836208909470241, W = 0.7618079028877462, from the v0.4.0
   data file) within 1e-12.
7. NEW: arm V (variance gate, scale 1.0 — the v0.4.0 gate unchanged)
   reproduces the frozen v0.4.0 gated seed-7 P/W at sigma_w 0.50
   (P = 0.5634020008844468, W = 0.6145902788068484, from the v0.4.0
   data file) within 1e-12. (Proves the refactor did not change the
   v0.4.0 gated trajectory.)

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
the source's current overlap D — neither is attention or awareness.
"Budget-preserving" means the drive is scaled by 1/calibration duty
when the gate is ON, so the time-averaged drive equals A only when the
realized duty equals the calibration duty.** A eureka is a threshold
crossing (local cos >= 0.9), not a discovery; a chain is threshold
crossings linked within 20 ticks through ring neighbours, not a chain of
insights. "World" is a second ring of oscillators, not a place. No claim
about real minds, brains, or living organisms. A FAIL is a result about
the toy.
