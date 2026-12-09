# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Preregistration — Feed-forward with the empathy shape restored on the cascade boosts only: projection-holographic-world, v0.9.0

**Frozen before measurement, December 8, 2026. No bar in this file was fitted
to measured data. The bars S1–S6 are the task's, unchanged. v0.1.0's,
v0.2.0's, v0.3.0's, v0.4.0's, v0.5.0's, v0.6.0's, v0.7.0's and v0.8.0's
preregs and results are untouched; this file extends them, it does not
revise them.**

## The idea (Jean's directive)

"Do all logic for maximum scientific outcomes" — run the experiment the
v0.8.0 results named as the sharp next one, and do NOT build another
gate, weight, or pure-uniform variant. v0.8.0 fired the prereg's
decision rule in the PASS direction: the feed-forward is the answer and
the gates/weights were the problem. But the win is bought with W: F
beats ungated on P at 0.50 by +0.075 (0.659 vs 0.584) while W falls
0.762 → 0.623 (−0.139), so P+W falls by −0.064. The v0.8.0 measurement
located the W cost in the cascades: F's eureka rate is +18% and its
chains +22% vs U at 0.50 (239.26 vs 203.22 per 100 ticks; 13.367 vs
10.952), because the uniform drive pushes more sites over the 0.9
eureka threshold and every boost lands at full amplitude — a feedback
that pulls the world further off chi. v0.9.0 asks whether the P win
can be kept while paying less W, by restoring the empathy shape on the
cascade boosts ONLY: the base drive stays uniform (which is where the
P gain lives), but a eureka's boosts are weighted by the target site's
disorder, so the cascade feedback is throttled where the world is
already ordered.

## The exact definition (read from projection.py)

The drive in every arm is betas[i] * sin(th[i] − ph[i]) after allocation
and cascade/spooky multipliers. In the ungated arm U, betas[i] =
A * s_i, where s_i = w_i / mw is the empathy shape, w_i =
(1 − cos(ph_i − chi_i)) / 2 is the world's LOCAL DISORDER at site i,
and mw is its mean over sites. In arm F, betas[i] = A at every site.
The cascade multipliers (drive_multipliers) are: a boosted site
(t < boost_until[i]) gets ×1.5, and while the global field is active
(t < spooky_until) every site gets ×1.1 on top (targeted site while
the field is active: 1.65). A eureka at site j boosts its neighbours
j±1 and, under spooky, its antipode j+24, for 20 ticks.

Arm H — the hybrid — is defined as follows, and nothing else changes:

- **Base drive: uniform, exactly as F.** betas[i] = A = 0.02 at every
  site (condition "blind"). The P gain lives in the uniform base; it
  is not touched.
- **Targeted boosts: empathy-weighted, mean-preserving.** At tick t,
  a boosted site i gets a targeted multiplier 1 + 0.5 * q_i(t),
  where q_i(t) = s_i(t) / mean(s over the sites boosted at tick t),
  and s_i(t) is the site's LIVE empathy shape at that tick (computed
  from the same pre-step world state ph as the base allocation).
  The mean of q_i over the boosted set is exactly 1.0 at every tick,
  so the mean targeted multiplier over boosted sites is exactly 1.5
  at every tick — the same as F. Only the DISTRIBUTION across
  boosted sites differs: ordered sites (low s_i) get less than 1.5,
  disordered sites get more. The comparison with F is therefore
  shape-only, not amplitude. If the boosted set is a single site,
  q = 1.0 and the boost is exactly F's (there is nothing to
  redistribute among). If the mean shape over the boosted set is
  <= 1e-12 (all boosted sites perfectly ordered), q_i = 1.0 for all
  (uniform boost, i.e. F). The normalization is per tick, a pure
  function of current state — no history, no RNG, no P/W consulted.
- **Global field: uniform, exactly as F.** The ×1.1 field stays the
  same at every site while active. It is a global broadcast by
  definition, not a site-specific boost, and it is not weighted.
- **Everything else: exactly as F.** Cascades ON (recursive chains),
  spooky ON, blend preserved (kp_w = KP), gamma 0, source sigma
  0.20, A = 0.02, same 10 seeds, same fine grid.
- **No new code path for the base drive.** H is run_projection(...,
  "blind", cascade=True, spooky=True, boost_mode="empathy") — the
  blind branch is frozen v0.1.0 machinery. The only code added in
  v0.9.0 is the boost weighting itself (a pure function
  boost_weights, plus its use in drive_multipliers) and its
  diagnostics.

## Contrast

- Hybrid (H) vs phase-locked broadcast (F) vs ungated (U), same
  spooky+blend configuration, cascades ON, gamma 0, drive budget
  A = 0.02 (mean), source sigma 0.20, same 10 seeds. F and U are
  re-measured in this run (frozen v0.8.0/v0.4.0 values must
  reproduce — see gates 6 and 11).
- Cliff sweep: sigma_w in {0.20, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65,
  0.70}, all three modes, 10 seeds each. The cliff for a mode is the
  sigma_w where the 10-seed mean P crosses 0.60 downward, linearly
  interpolated on the fine grid {0.40, 0.45, 0.50, 0.55, 0.60, 0.65,
  0.70} only (same grid and edge rules as v0.4.0–v0.8.0).
- Main condition for S1–S4 and S6: sigma_w 0.50, all three arms.

## Frozen reference values (from results_projection_v0.8.0_data.json)

- Arm F at 0.50 (10-seed means): P = 0.658876044991952,
  W = 0.622898353331061, eureka rate = 239.26 per 100 ticks,
  chain mean = 13.367217890534500. Seed 7 at 0.50: P =
  0.702841992634944, W = 0.500283527249647.
- Arm F cliff = 0.5488126; frozen ungated cliff = 0.478 (v0.4.0–v0.8.0).
- S6's bar is computed against F's frozen rate: 10% below 239.26 is
  215.334 per 100 ticks.

## Claims (frozen bars)

- **S1 — hybrid beats ungated on P at sigma_w 0.50.**
  P[H, 0.50] − P[ungated, 0.50] >= +0.05. Reasoning: the P gain lives
  in the uniform base, which H keeps untouched — so H should keep
  F's +0.075, or most of it. The bar is +0.05, the same decisive bar
  as Q1, because the expected gain is the same effect with the boosts
  throttled.
- **S2 — hybrid beats ungated on P+W at sigma_w 0.50.**
  (P+W)[H, 0.50] − (P+W)[ungated, 0.50] >= +0.03. Reasoning: this is
  the claim the hybrid exists to pass — the W bill must shrink
  enough that the joint order rises. F failed it by −0.064; H must
  recover at least +0.094 of joint order against F to pass.
- **S3 — hybrid beats frozen Arm F's W at sigma_w 0.50.**
  W[H, 0.50] − 0.622898353331061 >= +0.05. Reasoning: the W cost
  shrinks — the direct measure of whether the empathy-weighted
  boosts throttle the cascade feedback that drags W down. The bar is
  +0.05 against the frozen F value, so H's W must reach at least
  0.673.
- **S4 — hybrid's P at sigma_w 0.50 stays in the band Q3 opened.**
  P[H, 0.50] >= 0.65. Reasoning: the band is the win — if throttling
  the boosts drops P back below 0.65, the hybrid has traded the win
  for the W recovery and the tuning has failed in its own terms.
- **S5 — the cliff moves right with hybrid vs ungated.**
  cliff[H] − cliff[ungated] >= +0.05 in sigma_w units (cliffs
  interpolated as defined above; frozen ungated cliff = 0.478, F's
  cliff = 0.549). The claim is judged on the re-measured difference
  in this run; the frozen 0.478 is the reference the re-measured
  ungated cliff must match (within 0.005) or the discrepancy is
  reported as a finding. Reasoning: if H holds P higher into the
  heat as F did, the 0.60 crossing must move right by at least one
  fine-grid step.
- **S6 (mechanism falsifier) — hybrid's eureka rate at sigma_w 0.50
  is below frozen F's 239.26 by >= 10%.** rate[H, 0.50] <= 215.334
  per 100 ticks. Reasoning: the empathy-weighted boosts must
  actually throttle the cascades — fewer secondary eurekas, because
  the boosts land weakly on the ordered sites where eurekas cluster.
  If the rate does not fall, the mechanism reading is wrong: the W
  cost would then live in the base drive, not in the boosts. This
  claim is allowed to fail, and its failure would be the finding.

## Decision rule (frozen)

- **If S2 passes** — the hybrid keeps the P win and pays less W: the
  site allocation is tunable, and the arc moves to tuning the empathy
  weight on the boosts (a stronger disorder weight, or the
  smaller-A variant), and the results file must say which is
  sharpest.
- **If S2 fails but S1 passes** — the W bill is structural to the
  uniform drive: throttling the boosts did not recover the joint
  order, so the W cost lives in the base drive, not in the boosts.
  The next candidate is the smaller uniform drive (A < 0.02), named
  in the results and NOT built here.
- **If S1 fails** — the uniform P gain needed the unthrottled
  cascades: the boosts were carrying part of the P gain, not only
  the W cost. Report that, and the arc moves on to a different
  mechanism.

## What would falsify the idea in this toy

- S1 passing while S2 fails: the boosts were never the W problem —
  the uniform base alone drags W off chi, and the cascade feedback
  was a symptom, not the cause.
- S1 passing while S3 fails: the boosts throttle (S6 passes) but W
  does not recover — the W cost is in the base drive, and the rate
  fall does not buy W.
- S6 passing while S2 fails: the mechanism is real (the rate falls)
  but useless for the joint order — the throttled cascades were not
  what cost W.
- S6 failing: the empathy-weighted boosts do not throttle the
  cascades at all — the boosts land on disordered sites often enough
  that the redistribution raises the rate instead of lowering it, or
  the rate is set by the uniform base pushing sites over threshold
  and the boosts are a second-order effect.
- S4 failing while S1 passes: H beats ungated by +0.05 but sits
  below 0.65 — the band Q3 opened was a property of the unthrottled
  boosts, not of the uniform base alone.

## Diagnostics (measured, not judged)

- P/W/P+W/L per sigma_w on the grid, ungated + F + H, with D_src,
  chain means and eureka rates (does the hybrid change the cascades
  the way the reading predicts?).
- Per-seed P and L at 0.50 for all three modes (how many seeds >=
  0.60; seed 31 in particular, against its frozen F value 0.476 and
  ungated 0.525).
- Lock L per sigma_w for all three arms (does the hybrid lock
  tighter than F, looser, or the same?).
- Cliff positions (interpolated) for ungated, F and H, with the
  bracketing pair shown.
- Boost diagnostics for H: the realized q range (min/max disorder
  weight over boosted sites) and the mean targeted multiplier over
  boosted sites (must be 1.5 by construction — a check that the
  normalization works, not a claim).
- The hybrid code path (regression gate 11): H with boost weights
  frozen uniform (boost_override = 1.0) reproduces the frozen v0.8.0
  Arm F values (see gates below).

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
10. The feed-forward arm F (condition "blind") with cascade OFF and
    spooky OFF reproduces the frozen v0.1.0 blind values within
    1e-12 — seed 7 at the main condition (P = 0.8274341873265109,
    W = 0.8204911144686186) and the 10-seed mean P/W at sigma_w 0.20
    (P = 0.7795579868563661, W = 0.8825873860007436), from
    results_projection_data.json. (Proves the blind code path — the
    arm F is built on — is exact.)
11. NEW: the hybrid arm H with its boost weights frozen to uniform
    (boost_mode = "empathy", boost_override = 1.0) reproduces the
    frozen v0.8.0 Arm F values within 1e-12 — the 10-seed mean P/W
    at sigma_w 0.50 (P = 0.658876044991952, W = 0.622898353331061)
    and the seed-7 P/W at sigma_w 0.50 (P = 0.702841992634944,
    W = 0.500283527249647), from
    results_projection_v0.8.0_data.json. (Proves the boost-weighting
    code path is an exact no-op at uniform weights: with every q_i =
    1.0 the targeted multiplier is 1 + 0.5 * 1.0 = 1.5, i.e. F. The
    hybrid differs from F ONLY in the distribution of q_i across
    boosted sites.)

## Limits (restated, plus the hybrid)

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
the world "listens" to anything. "The hybrid" is a drive allocation:
a uniform base drive plus cascade boosts weighted by the target
site's live disorder — a coupling rule, not attention or awareness,
and not a claim that the world "listens" to anything. A eureka is a
threshold crossing (local cos >= 0.9), not a discovery; a chain is
threshold crossings linked within 20 ticks through ring neighbours,
not a chain of insights. "World" is a second ring of oscillators, not
a place. No claim about real minds, brains, or living organisms. A
FAIL is a result about the toy.**
