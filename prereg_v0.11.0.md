# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Preregistration — A steeper disorder weight on the boosts than the linear empathy shape, at the full A = 0.02: projection-holographic-world, v0.11.0

**Frozen before measurement, December 8, 2026. No bar in this file was fitted
to measured data. The bars U1–U6 are the task's, unchanged. v0.1.0's,
v0.2.0's, v0.3.0's, v0.4.0's, v0.5.0's, v0.6.0's, v0.7.0's, v0.8.0's,
v0.9.0's and v0.10.0's preregs and results are untouched; this file extends
them, it does not revise them.**

## The idea (Jean's directive)

"Do all logic for maximum scientific outcomes" — run the experiment the
v0.10.0 results named as the leading next one, and do NOT build another
gate, weight, amplitude, or boost-count change. v0.10.0 fired the prereg's
decision rule in the third branch: the amplitude lever is dead, the P gain
needs the full A = 0.02. The shape lever is the one the v0.9.0 11:1 W-for-P
trade says has room: the hybrid H recovered 53% of F's W bill (+0.074 W for
−0.007 P vs F) by redistributing the cascade boosts with the LINEAR empathy
shape (boost weight q ∝ disorder d). A steeper shape concentrates the boost
even harder on the most disordered sites and spares ordered sites even
harder — the same total boost budget, distributed more sharply. v0.11.0
tests whether the shape curve keeps helping as it steepens, at the full
A = 0.02, where the P gain lives.

## The exact definition (read from projection.py)

The drive in every arm is betas[i] * sin(th[i] − ph[i]) after allocation
and cascade/spooky multipliers. In the ungated arm U, betas[i] =
A * s_i, where s_i = w_i / mw is the empathy shape, w_i =
(1 − cos(ph_i − chi_i)) / 2 is the world's LOCAL DISORDER at site i,
and mw is its mean over sites. In the hybrid arms, betas[i] = A = 0.02
at every site (uniform base, exactly as F). The cascade multipliers
(drive_multipliers) are: a boosted site (t < boost_until[i]) gets a
targeted multiplier 1 + 0.5 * q_i, and while the global field is active
(t < spooky_until) every site gets ×1.1 on top (targeted site while the
field is active: up to 1.65 when q_i = 1.0). A eureka at site j boosts
its neighbours j±1 and, under spooky, its antipode j+24, for 20 ticks.

Arms H2 and H3 — the steeper hybrids — are defined as follows, and
nothing else changes:

- **Base drive: uniform, exactly as F and H.** betas[i] = A = 0.02 at
  every site (condition "blind"). The P gain lives in the uniform base;
  it is not touched.
- **Targeted boosts: disorder-weighted with a steeper exponent, mean-
  preserving.** At tick t, a boosted site i gets a targeted multiplier
  1 + 0.5 * q_i(t), where q_i(t) = s_i(t)^p / mean(s^p over the sites
  boosted at tick t), s_i(t) is the site's LIVE empathy shape at that
  tick (computed from the same pre-step world state ph as the base
  allocation), and p is the frozen exponent: p = 1 for H (linear, the
  v0.9.0 shape), p = 2 for H2 (quadratic), p = 3 for H3 (cubic). The
  mean of q_i over the boosted set is exactly 1.0 at every tick for
  every p, so the mean targeted multiplier over boosted sites is
  exactly 1.5 at every tick — the same as F and H. Only the
  DISTRIBUTION across boosted sites differs, and only the exponent
  differs between H, H2 and H3. The comparison is therefore shape-
  only, not amplitude, and exponent-only between the hybrids. If the
  boosted set is a single site, q = 1.0 and the boost is exactly F's
  (there is nothing to redistribute among). If the mean of s^p over
  the boosted set is <= 1e-12 (all boosted sites perfectly ordered),
  q_i = 1.0 for all (uniform boost, i.e. F). The normalization is per
  tick, a pure function of current state — no history, no RNG, no P/W
  consulted. A site with s_i = 0 stays at q_i = 0 for every p (a
  perfectly ordered boosted site gets multiplier 1.0, i.e. no boost
  at all); a site with s_i > 1 gets relatively more as p grows, a
  site with s_i < 1 relatively less — the shape concentrates.
- **Global field: uniform, exactly as F and H.** The ×1.1 field stays
  the same at every site while active. It is a global broadcast by
  definition, not a site-specific boost, and it is not weighted.
- **Everything else: exactly as H.** Cascades ON (recursive chains),
  spooky ON, blend preserved (kp_w = KP), gamma 0, source sigma
  0.20, A = 0.02, same 10 seeds, same fine grid.
- **No new code path for the base drive.** H2 and H3 are
  run_projection(..., "blind", cascade=True, spooky=True,
  boost_mode="empathy", boost_power=2.0 / 3.0) — the blind branch is
  frozen v0.1.0 machinery. The only code added in v0.11.0 is the
  exponent itself (a frozen parameter of the pure function
  boost_weights, plus its use in drive_multipliers) and its
  diagnostics (the realized q range, already recorded).

## Contrast

- Steeper hybrids (H2, H3) vs linear hybrid (H) vs phase-locked
  broadcast (F, diagnostic) vs ungated (U), same spooky+blend
  configuration, cascades ON, gamma 0, drive budget A = 0.02 (mean),
  source sigma 0.20, same 10 seeds. H, F and U are re-measured in this
  run (frozen v0.9.0/v0.8.0/v0.4.0 values must reproduce — see gates
  6, 11 and 13).
- Cliff sweep: sigma_w in {0.20, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65,
  0.70}, all five modes, 10 seeds each. The cliff for a mode is the
  sigma_w where the 10-seed mean P crosses 0.60 downward, linearly
  interpolated on the fine grid {0.40, 0.45, 0.50, 0.55, 0.60, 0.65,
  0.70} only (same grid and edge rules as v0.4.0–v0.10.0).
- Main condition for U1–U4 and U6: sigma_w 0.50, all arms.
- **"Best steeper arm" (frozen selection rule, decided before
  measuring):** the steeper arm (H2 or H3) with the higher 10-seed
  mean P at sigma_w 0.50. U4 and U5 are judged on that arm. The rule
  is frozen here so U4/U5 cannot be chosen post hoc.

## Frozen reference values (from results_projection_v0.9.0_data.json and results_projection_v0.10.0_data.json)

- Hybrid H at 0.50 (10-seed means): P = 0.652360996812894,
  W = 0.696979426496893, eureka rate = 236.76 per 100 ticks,
  chain mean = 14.199. Seed 7 at 0.50: P = 0.688795613864028,
  W = 0.564627828943480.
- Hybrid H cliff = 0.5501634; frozen ungated cliff = 0.478
  (v0.4.0–v0.10.0); frozen F cliff = 0.5488126.
- H's realized q range at 0.50: [0.000, 11.866]; H15 [0.000, 12.315];
  H10 [0.000, 12.455] (v0.10.0 — the A change did not touch the
  shape). H2's and H3's realized q ranges are reported alongside
  H's in the results; the ranges are expected to widen with the
  exponent, and how far they widen is a measured fact, not a bar.
- Arm F at 0.50 (10-seed means): P = 0.658876044991952,
  W = 0.622898353331061. Ungated at 0.50: P = 0.5836208909470241,
  W = 0.7618079028877462.

## Claims (frozen bars)

- **U1 — steeper hybrid H2 beats ungated on P at sigma_w 0.50.**
  P[H2, 0.50] − P[ungated, 0.50] >= +0.05. Reasoning: the P gain
  lives in the uniform base, which H2 keeps untouched — so H2 should
  keep H's +0.069, or most of it. The bar is +0.05, the same decisive
  bar as Q1/S1, because the expected gain is the same effect with the
  boosts reshaped.
- **U2 — steeper hybrid H2 beats ungated on P+W at sigma_w 0.50.**
  (P+W)[H2, 0.50] − (P+W)[ungated, 0.50] >= +0.03. Reasoning: this is
  the claim the shape exists to pass — the steeper shape must buy
  enough W without spending P that the joint order rises. H failed
  it by +0.0039; H2 must recover at least +0.026 more of joint order
  against H to pass.
- **U3 — steeper hybrid H2 beats frozen H's W at sigma_w 0.50.**
  W[H2, 0.50] − 0.696979426496893 >= +0.05. Reasoning: the W cost
  shrinks further — the direct measure of whether the steeper shape
  spares ordered sites harder. The bar is +0.05 against the frozen
  H value, so H2's W must reach at least 0.746979.
- **U4 — the best steeper arm's P at sigma_w 0.50 >= 0.65.**
  max(P[H2, 0.50], P[H3, 0.50]) >= 0.65. Reasoning: hold the band
  Q3 opened (F 0.659, H 0.652) — the steeper shape must not lose the
  band while buying W.
- **U5 — the cliff moves right with the best steeper arm.**
  Cliff[best steeper] − 0.478 >= +0.05 (frozen ungated cliff).
  Reasoning: the cliff is the band's edge; H moved it +0.072, and
  the steeper shape must keep at least +0.05 of that move.
- **U6 — mechanism falsifier: the steeper shape keeps the P win.**
  |P[H2, 0.50] − 0.652360996812894| <= 0.01. Reasoning: if the
  steeper shape keeps H's P while buying W, the lever is a free
  lunch — the shape buys W at no P cost. If P falls by more than
  0.01, the shape trades P for W and the lever is a compromise dial,
  not a free lunch. The bar is symmetric (a rise above 0.662 also
  fails it) because the claim is "P unchanged", not "P not lower".

## Decision rule (frozen)

- If U2 passes, the shape lever fixes the sum — the arc moves to
  tuning the shape exponent (find the optimum: finer exponents
  between 1 and 3, or beyond 3, judged by the same bars).
- If U2 fails but U1 passes, the shape does not fix the sum either
  — the next candidate is SLOWING THE WORLD (a smaller world dt, so
  it follows clear spells instead of averaging them away), named in
  the results and NOT built here.
- If U1 fails, the linear shape was already the best and steeper
  hurts P — report that; the shape curve peaked at p = 1.

## Limits (restated for this version)

The boost-weight exponent is a drive-allocation shape — how the
cascade boost budget is distributed across boosted sites — not
attention or awareness, and not a claim that the world "listens" to
anything. The hybrid, the lock, A, eureka, chain and world keep the
meanings frozen in v0.1.0–v0.10.0. Classical toy only; no claim about
real minds, brains, or living organisms. A FAIL is a result about the
toy.
