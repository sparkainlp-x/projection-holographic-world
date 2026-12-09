# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Preregistration — Slowing the world: projection-holographic-world, v0.12.0

**Frozen before measurement, December 8, 2026. No bar in this file was fitted
to measured data. The bars V1–V6 are the task's, unchanged. v0.1.0's,
v0.2.0's, v0.3.0's, v0.4.0's, v0.5.0's, v0.6.0's, v0.7.0's, v0.8.0's,
v0.9.0's, v0.10.0's and v0.11.0's preregs and results are untouched; this
file extends them, it does not revise them.**

## The idea (Jean's directive)

"Do all logic for maximum scientific outcomes" — run the experiment the
v0.11.0 results named as the leading next one, and do NOT build another
gate, weight, amplitude, or boost-shape change. v0.11.0 fired the prereg's
decision rule in the second branch: the shape does not fix the sum either
(U2 +0.022 < +0.03 while U1 passed at +0.061). v0.12.0 tests the v0.7.0
second candidate, still unbuilt: SLOWING THE WORLD.

The reading that motivates it is from v0.6.0 and v0.7.0. v0.6.0: the
world integrates drive over times longer than a clear spell, so half
the ticks at double drive cannot beat all ticks at single drive. v0.7.0:
any concentration costs about 0.013 whether less-clear moments get zero
or half — the world does not distinguish a hard gate from a continuous
rank weight with the same mean; what matters is the time-distribution
of drive. Both readings say the same thing: the world's own dynamics
wash out the drive's time-structure. If the world's own dynamics are
slowed while the drive keeps its per-tick strength, the drive becomes
the dominant term in the world's update — the world is more compliant
to the drive, moves toward the intention faster during a clear spell,
and drifts back toward its native pattern more slowly after the spell
ends. It should follow clear spells instead of averaging them away,
and a time-concentrated drive should finally pay — not because the
world as a whole gets slower, but because its SELF-dynamics get slower
RELATIVE TO the drive.

## The exact definition (read from projection.py)

The world update in run_projection is, per tick and per site i:

    intrinsic_i = wdet[i]
                  + KAPPA * (sin(ph[i-1] - ph[i]) + sin(ph[i+1] - ph[i]))
                  + kp_w * sin(chi[i] - ph[i])
    drift_i = intrinsic_i + betas[i] * sin(th[i] - ph[i])
    ph[i] += DT * drift_i + sigma_w * sqrt(DT) * N(0,1)

where DT = 0.1, KAPPA = 0.5, kp_w = KP = 0.03 (0.0 for overwrite),
betas[i] is the allocated drive after cascade/spooky multipliers, th
is the source's live phase, and N(0,1) is the world's own RNG stream
(seed*1000+777), one draw per site per tick.

v0.12.0 adds ONE frozen parameter, the world-step factor w
(`world_step` in run_projection, default 1.0). The update becomes:

    drift_i = w * intrinsic_i + betas[i] * sin(th[i] - ph[i])
    ph[i] += DT * drift_i + sigma_w * sqrt(w * DT) * N(0,1)

That is the whole change, stated exactly:

- **The world's intrinsic drift scales with w.** Its detuning wdet,
  its ring coupling KAPPA and its anchor kp_w are all multiplied by
  w. At w = 0.5 the world's self-restoring dynamics run at half
  speed; at w = 0.25 at quarter speed.
- **The drive enters at the same per-tick strength.** betas[i] *
  sin(th[i] − ph[i]) is NOT multiplied by w. Per tick, the drive
  moves the world by the same amount as at w = 1.0, while the
  world's own motion is w times smaller — so per unit of the
  world's own motion, the world integrates 1/w times more drive.
- **The noise: sigma_w is per-unit-time (a diffusion coefficient).**
  The noise increment per tick is sigma_w * sqrt(w * DT) * N(0,1),
  NOT w * sigma_w * sqrt(DT) * N(0,1). The choice matters and is
  frozen here: under the per-unit-time reading, the world's
  intrinsic stochasticity per unit of its OWN time is unchanged by
  w, so any change in P/W comes from the drive's increased relative
  authority and from the source reference varying faster relative
  to the world's motion — exactly the mechanism under test. The
  alternative reading (sigma_w per-tick, noise increment × w)
  would ALSO make the slow world quieter per unit of its own time
  (diffusion sigma_w * sqrt(w)) on top of making it more
  drive-dominated — a compound change whose two effects could not
  be separated. That variant is named here and NOT run; if V2
  passes under the per-unit-time reading, the per-tick variant
  would be expected to do at least as well, and it can be tested
  then.
- **The source is untouched.** The source keeps its own cadence
  (its step, its noise, its calibrator loop are exactly as in
  v0.1.0–v0.11.0). gamma = 0, so the source trajectory is identical
  in every arm for the same seed, as before.
- **The RNG streams are untouched.** wrng draws once per site per
  tick regardless of w, so the noise VALUES are the same gaussians,
  only scaled by sqrt(w). The experiment is deterministic per seed,
  as before.
- **w = 1.0 reproduces the old code bit-for-bit.** drift = 1.0 *
  intrinsic + drive is the same sum in the same order as before,
  and sqrt(1.0 * DT) == sqrt(DT) exactly. Gate 14 proves it (see
  below).

### What w is, in world-time

Rescale time to the world's own time, tau = w * t. Per unit of tau,
the slow world is (to first order) the original world with its drive
amplified by 1/w, its noise unchanged, and its intrinsic dynamics
unchanged — EXCEPT that the source reference th(t) is a wall-clock
process, so in tau-time it varies 1/w times faster. The world
therefore averages over 1/w times more source fluctuations per unit
of its own response time, while being pulled 1/w harder toward the
source's instantaneous phase. The two effects pull in opposite
directions on the spell-following story: the stronger relative pull
lets a clear spell imprint, the faster relative variation of th
attenuates the effective drive by the source's mean clarity
(<cos(th − psi)> ≈ D ≈ 0.94, a ~6% attenuation, since the source is
stabilized). The steady-state analysis says the mean displacement
of the world from chi toward psi scales as 1/w (drive vs
self-restoring balance), while the world's phase variance around
that mean is unchanged to first order (relaxation rate ∝ w, noise
variance per tick ∝ w, so variance ∝ w/w = constant). That analysis
PREDICTS P up and W down — the same trade as the uniform drive,
only stronger. The measurement decides whether the spell-retention
mechanism adds anything beyond that trade. If SLOW behaves exactly
like a drive increase, the numbers will say so (P up, W down, sum
down — extrapolating v0.8.0's trade, where the uniform drive bought
+0.075 P for −0.139 W), and it will be reported as such.

### Is this a relabelling of a swept parameter? (decided before measuring)

No — and the reason is frozen here so the result cannot be re-read
afterwards. The A-sweep (v0.10.0) changed the drive with the noise
fixed AND kept the source's variation rate fixed relative to the
world's response; the sigma_w sweep (v0.3.0 grid) changed the noise
with the drive fixed. v0.12.0 changes the drive's relative authority
(×1/w in world-time) AND the source's relative variation rate
(×1/w in world-time) AND measures in wall-clock ticks — a linked
combination that was never swept. A pure A-increase at w = 1.0
would keep the world's response time in ticks fixed and the
source-rate fixed; w < 1 stretches the world's response time in
ticks by 1/w while the source keeps its wall-clock cadence. The
experiment is therefore a new combination, not a rescaling of A or
sigma_w. If the measured outcome coincides with an A-increase
anyway, that is a finding about the toy (the relative-rate effect
is negligible at these w), not a design error — and it will be
stated.

### The measure window (frozen)

Fixed in TICKS: the last 500 ticks (ticks 1500–1999), the same
window as P/W in every version. Every arm gets the same number of
drive ticks; the comparison is at fixed wall-clock. The slow world
has undergone less intrinsic relaxation by the measure window, but
its relaxation time is still far shorter than the 1500-tick
projection window: the phase relaxation rate is ≈ w * DT *
(2*KAPPA + KP) = w * 0.103 per tick, so the time constant is ≈ 10/w
ticks — 20 ticks at w = 0.5, 40 ticks at w = 0.25, against 1500
projection ticks. The slow world is in quasi-steady state by the
measure window; the window does not catch it mid-transient. (If
the measured P/W series show a drift across the window, that will
be reported — the series are stored.)

### Arms

- **SLOW** — hybrid H (uniform base A = 0.02, linear empathy-weighted
  cascade boosts, mean targeted multiplier 1.5) with world step
  w = 0.5. run_projection(..., "blind", cascade=True, spooky=True,
  boost_mode="empathy", world_step=0.5).
- **SLOWER** — exactly SLOW with w = 0.25.
- **H** — frozen hybrid at w = 1.0, re-measured in the same run.
- **U** — ungated (empathy allocation) at w = 1.0, re-measured.
- **F** — phase-locked broadcast (blind, uniform boosts) at w = 1.0,
  re-measured as a diagnostic (keeps gate 6c alive; gives the
  F-vs-SLOW comparison for the table).

No U-at-w<1 control is run. The decision rule needs only SLOW-vs-U
(the headline) and SLOW-vs-H (w's effect on the hybrid, isolated).
Whether w alone — without the hybrid drive — helps is a real
question, and it is named here as a possible follow-up, not built:
if SLOW passes V2, the w-tuning that follows should include it.

## Contrast

- Slower-world hybrids (SLOW, SLOWER) vs hybrid (H) vs
  phase-locked broadcast (F, diagnostic) vs ungated (U), same
  spooky+blend configuration, cascades ON, gamma 0, drive budget
  A = 0.02 (mean), source sigma 0.20, same 10 seeds. H, F and U are
  re-measured in this run (frozen v0.9.0/v0.8.0/v0.4.0 values must
  reproduce — see gates 6, 12 and 14).
- Cliff sweep: sigma_w in {0.20, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65,
  0.70}, all five modes, 10 seeds each. The cliff for a mode is the
  sigma_w where the 10-seed mean P crosses 0.60 downward, linearly
  interpolated on the fine grid {0.40, 0.45, 0.50, 0.55, 0.60, 0.65,
  0.70} only (same grid and edge rules as v0.4.0–v0.11.0).
- Main condition for V1–V4 and V6: sigma_w 0.50, all arms.
- **"Best slower-world arm" (frozen selection rule, decided before
  measuring):** the slower-world arm (SLOW or SLOWER) with the
  higher 10-seed mean P at sigma_w 0.50. V4 and V5 are judged on
  that arm. The rule is frozen here so V4/V5 cannot be chosen post
  hoc.

## Frozen reference values (from results_projection_v0.9.0_data.json, results_projection_v0.10.0_data.json and results_projection_v0.11.0_data.json)

- Hybrid H at 0.50 (10-seed means): P = 0.652360996812894,
  W = 0.696979426496893, eureka rate = 236.76 per 100 ticks,
  chain mean = 14.199. Seed 7 at 0.50: P = 0.688795613864028,
  W = 0.564627828943480.
- Hybrid H cliff = 0.5501634; frozen ungated cliff = 0.478
  (v0.4.0–v0.11.0); frozen F cliff = 0.5488126.
- Arm F at 0.50 (10-seed means): P = 0.658876044991952,
  W = 0.622898353331061, eureka rate = 239.26 per 100 ticks.
  Ungated at 0.50: P = 0.5836208909470241, W = 0.7618079028877462,
  eureka rate = 203.22 per 100 ticks.
- H's realized q range at 0.50: [0.000, 11.866]; mean targeted
  multiplier exactly 1.500000. SLOW's and SLOWER's realized q ranges
  are reported alongside H's in the results; the boost weights are
  linear in both, so the ranges are expected to be close to H's,
  and how far they move is a measured fact, not a bar.

## Claims (frozen bars)

- **V1 — slower-world hybrid SLOW beats ungated on P at sigma_w 0.50.**
  P[SLOW, 0.50] − P[ungated, 0.50] >= +0.05. Reasoning: the P gain
  lives in the uniform base, which SLOW keeps untouched, and the
  slower world is more compliant to the drive — so SLOW should keep
  H's +0.069, or most of it. The bar is +0.05, the same decisive
  bar as Q1/S1/U1, because the expected gain is the same effect
  with the world's self-dynamics weakened.
- **V2 — slower-world hybrid SLOW beats ungated on P+W at sigma_w 0.50.**
  (P+W)[SLOW, 0.50] − (P+W)[ungated, 0.50] >= +0.03. Reasoning: this
  is the claim slowing the world exists to pass — the slower world
  must let the drive pay, buying W (or keeping P while the world
  sits closer to the intention) so the joint order rises. H failed
  it by +0.0039 and H2 by +0.022; SLOW must recover at least +0.026
  of joint order against H to pass.
- **V3 — slower-world hybrid SLOW beats frozen H's W at sigma_w 0.50.**
  W[SLOW, 0.50] − 0.696979426496893 >= +0.05. Reasoning: a slower
  world costs less W — it is pulled less far off its native pattern
  per unit of its own motion, because its own motion is slower
  while the drive's per-tick strength is unchanged. The bar is +0.05
  against the frozen H value, so SLOW's W must reach at least
  0.746979. (Note the tension with the steady-state analysis above,
  which predicts W DOWN: V3 is the claim that the spell-retention
  mechanism beats the steady-state trade. If the steady-state trade
  is what the toy does, V3 fails and the failure is informative.)
- **V4 — the best slower-world arm's P at sigma_w 0.50 >= 0.65.**
  max(P[SLOW, 0.50], P[SLOWER, 0.50]) >= 0.65. Reasoning: hold the
  band Q3 opened (F 0.659, H 0.652) — the slower world must not lose
  the band while changing W.
- **V5 — the cliff moves right with the best slower-world arm.**
  Cliff[best slower-world] − 0.478 >= +0.05 (frozen ungated cliff).
  Reasoning: the cliff is the band's edge; H moved it +0.072, H2
  +0.057, and the slower world must keep at least +0.05 of that
  move.
- **V6 — mechanism falsifier: the slower world's eureka rate falls.**
  Rate[SLOW, 0.50] <= 0.9 × 236.76 = 213.084 per 100 ticks.
  Reasoning: if the world moves slower, eurekae should fire less
  often per tick — its phase velocity per tick is lower — and the P
  gain should come from longer, cleaner chains rather than more
  events. If the rate does not fall by at least 10%, the mechanism
  reading is wrong: the P gain is not coming from a slower world
  firing fewer, cleaner eurekae. The rate is measured per 100
  TICKS in the measure window (the window is fixed in ticks, so no
  restatement is needed).

## Decision rule (frozen)

- If V2 passes, slowing the world fixes the sum — the arc moves to
  tuning w (find the optimum: finer w between 0.25 and 1.0, or
  below 0.25, judged by the same bars; the U-at-w<1 control named
  above belongs in that tuning).
- If V2 fails but V1 passes, the sum does not yield to world speed
  either — the arc has then exhausted time allocation (gates,
  weights), site allocation (uniform, hybrid, shape) and amplitude,
  and the next candidate is a DIFFERENT WORLD — a world whose native
  pattern chi is itself structured (e.g. two native patterns, a
  prey/predator-style second ring, or a world with its own internal
  calibrator), named in the results and NOT built here.
- If V1 fails, a slower world does not keep the P gain — report
  that; the drive-dominance reading is wrong in the direction that
  matters.

## Limits (restated for this version)

The world-step factor is a toy time-scale — how fast the world's own
dynamics run relative to the drive and to the source — not a physical
time dilation, not a claim about real time, and not a claim that any
real world can be slowed. The hybrid, the lock, A, eureka, chain and
world keep the meanings frozen in v0.1.0–v0.11.0. Classical toy only;
no claim about real minds, brains, or living organisms. A FAIL is a
result about the toy.
