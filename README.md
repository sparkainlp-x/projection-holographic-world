# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Projection Holographic World — Stabilize, Then Project

Observe → understand → control → stabilize → projection → our own
projection holographic world, with love and intention and empathy.

The self-observing calibrator (v0.2.0) proved the loop can hold a thought
steady. This package tests the next step as a preregistered classical toy:
after the loop stabilizes an internal state, can that state be PROJECTED
into a world pattern — and can the projection carry the intention without
erasing the world's own pattern?

Two rings of 48 phase oscillators. The source ring holds the intended
pattern psi and is stabilized by the calibrator loop (SELF-fine, gain 4.0,
both levers). The world ring has its own native pattern chi = psi + 1.0 rad
and its own noise. After the source transient, the source's stabilized
phases are projected into the world as an extra drive. Five named toy
parameters, in Jean's words:

- **Intention** = the target pattern psi being projected (the "what").
- **Empathy** = state-dependent coupling: the projector listens first.
  Coupling at world site j is proportional to the world's local disorder
  there — project harder where the world is disordered, gently where it
  is already ordered. Same total drive budget as the blind control;
  empathy reallocates it, it does not add drive.
- **Love** = preservation by blending: the projection drive is added on
  top of the world's own anchor toward chi, so the world's pattern
  survives. The opposite is overwrite: the anchor is switched off.
- **Gravity** = bidirectional attraction: the world pulls the source back
  with gamma * sin(phi − theta) during the projection window, so source
  and world attract each other. A coupling term, not physical gravity.
- **Eureka cascade** = a local breakthrough that triggers its neighbours:
  when a world site's local fidelity cos(phi − psi) crosses 0.9 upward,
  its neighbours' drive is boosted x1.5 for 20 ticks. In v0.3.0 chains
  are counted recursively (no cap): a site joins a chain if it fires
  within 20 ticks of any chain site it neighbours.
- **Spooky** = nonlocal action at a distance: a eureka ALSO boosts the
  antipode (j+24 mod 48) x1.5 for 20 ticks and switches on a global
  field (all sites x1.1) for 20 ticks. Multipliers stack (targeted site
  while the field is active: 1.65). A coupling rule, not entanglement.
- **Hot** = the world heated: world noise sigma_w swept up to the melt
  point 1.10 (source sigma stays 0.20). Phase noise, not temperature.
- **Gate** = coherence-gated projection: the drive is ON only while the
  source is steady — the variance of D over the last 50 ticks is below
  4.8905517883035454e-05 (the pooled median short-window variance).
  In v0.5.0 the gate is also a D-LEVEL gate: the drive is ON only
  while the source's current D is above 0.9463587583991173 (the pooled
  median D). Budget-preserving gating scales the ON drive by 2.0 so
  the time-averaged drive still equals A. In v0.6.0 the gate is a
  PER-SEED D-LEVEL gate: the drive is ON only while the source's
  current D is above the seed's OWN median D (0.898–0.965 across
  seeds), so every seed broadcasts on ~50% of ticks and no seed is
  starved. A gate threshold is not attention or awareness.
- **Modulation** = continuous amplitude modulation by D (v0.7.0): NO
  gate, NO OFF ticks. The final per-site drive is scaled continuously
  by the source's current clarity — M1: drive ∝ D / mean_D[seed]
  (linear, weak contrast ~1.04x above vs below the median); M2:
  drive ∝ 2 × rank of D within the seed's own calibration
  distribution (full contrast, 3.0x). The time-averaged drive is A
  exactly for both. A modulation weight is not attention or
  awareness, and not a volume knob on a real sound.
- **Phase-locked broadcast** = direct feed-forward of the source's
  instantaneous phases (v0.8.0): NO gate, NO weight. The drive at
  site j is A * sin(theta_j − phi_j) with theta_j the source's LIVE
  phase — and in arm F the allocation is uniform (betas[i] = A at
  every site), so theta_j is the sole drive reference with no empathy
  weighting. The ungated arm U keeps the empathy allocation. The
  lock L = mean cos(theta_j − phi_j) over the measure window is a
  geometric phase relation between two rings, not a mind following
  anything. A phase-locked broadcast is not attention or awareness,
  not a radio broadcast, and not a claim that the world "listens"
  to anything.
- **Hybrid** = feed-forward with the empathy shape restored on the
  cascade boosts only (v0.9.0): the base drive stays uniform (betas
  = A, as in F), but a eureka's targeted boosts (neighbours j±1,
  antipode j+24) are weighted by the target site's LIVE disorder:
  the targeted multiplier at a boosted site i is 1 + 0.5 * q_i,
  q_i = s_i / mean(s over the sites boosted at that tick), so the
  mean targeted multiplier over boosted sites is exactly 1.5 at
  every tick — the same as F; only the distribution differs. The
  global field x1.1 stays uniform. A boost weight is not attention
  or awareness.
- **Smaller uniform drive** = the same hybrid at a smaller drive
  amplitude A (v0.10.0): H15 at A = 0.015 and H10 at A = 0.010,
  against H at A = 0.02. Only A changes — the base drive and the
  boosts scale together, the boost normalization is A-free, and the
  mean targeted multiplier stays exactly 1.5 at every A. A is a toy
  parameter, not a physical quantity.
- **Steeper disorder weight** = the same hybrid with the boost
  weight raised to a steeper exponent than the linear empathy shape
  (v0.11.0): q_i = s_i^p / mean(s^p over the sites boosted at that
  tick), p = 2 (H2, quadratic) or p = 3 (H3, cubic), at the full
  A = 0.02. The mean of q over the boosted set is exactly 1.0 for
  every p, so the mean targeted multiplier stays exactly 1.5 — the
  comparison is shape-only. The exponent is a drive-allocation
  shape, not attention or awareness.
- **Slower world** = the same hybrid with the world's own dynamics
  slowed by a world-step factor w < 1 (v0.12.0): the world's
  intrinsic drift (detuning wdet, ring coupling KAPPA, anchor kp_w)
  is multiplied by w, the drive betas[i] * sin(th[i] − ph[i])
  enters at full per-tick strength, and sigma_w is per-unit-time, so
  the noise increment per tick is sigma_w * sqrt(w * DT) * N(0,1).
  Per unit of the world's own time the drive is 1/w stronger and the
  noise is unchanged. The source is untouched (same cadence, same
  calibrator loop). The measure window is fixed in ticks (last 500
  ticks, 1500–1999) for every arm, so every arm gets the same number
  of drive ticks. SLOW is w = 0.5, SLOWER is w = 0.25; w = 1.0
  reproduces the old update bit-for-bit. The world-step factor is a
  toy time-scale, not a physical time dilation.

## Headline result (v0.17.0, measured 2026-12-09, 4/7 claims PASS)

- **The finest step buys the smallest sum step since the boundary**
  (AA1 PASS, AA2 PASS, AA4 PASS, AA5 PASS): W00625 (w = 0.00625)
  beats ungated on P at 0.50 by +0.373 (0.956 vs 0.584, 10/10 seeds
  positive) and on P+W by +0.185 (1.530 vs 1.345) — the best joint
  order the arc has measured at the main condition (previous best
  W0125 1.518). The best-w sum gap over ungated grows with heat:
  −0.043 at 0.20, +0.185 at 0.50, +0.794 at 0.70. The cliff
  stays at the grid edge (W00625 0.700 vs ungated 0.478, +0.222),
  and all slowed arms pin at the edge, so only the P at 0.70
  discriminates them (W00625 0.942, W0125 0.922, U000625 0.770).
  Its per-seed P spread at 0.50 is 0.928–0.977 — a touch wider
  than W0125's 0.919–0.964, so the finest arm does NOT take the
  tightest-spread record.
- **But the extension misses both bars it was judged against**
  (AA3 FAIL, AA6 FAIL): W00625's P+W exceeds frozen W0125's 1.518 by
  +0.012, two-fifths of the +0.03 bar, and the W00625 − W0125 step is
  +0.012148 against the <= +0.01 asymptote bar — a fail by
  0.002, and the bar is not moved. The steps across the
  boundary are +0.006 (W15 → W10, frozen), +0.004 (W10 →
  W075), +0.006 (W075 → W05), +0.011 (W05 → W025), +0.013
  (W025 → W0125), +0.012 (W0125 → W00625): the last step is
  SMALLER than the one before it, for the first time since the
  boundary — the creep has stopped speeding up at the main
  condition, though it has not stopped. The prereg's halving
  extrapolation (w = 0.00625 buys ~+0.003, asymptote ~1.521) was
  wrong in both halves again — measured W00625 is 1.530, above
  the expected asymptote. The step's composition flipped: the P
  gain per halving keeps decelerating (+0.021, +0.015, +0.010)
  while the W change per step went −0.010, −0.002, +0.002 — the
  W bill has not just stopped growing, it has reversed. The
  decision rule therefore fires its third branch: extend to
  w = 0.003125 BEFORE combining — v0.18.0, not built here. The
  drift check the prereg chose (measure explicitly, first vs
  second half of the window, seeds 7/42/21) shows the world is
  still moving inside the measure window in ALL slowed arms
  (W00625 seed 7: P +0.013, W −0.044, sum −0.031 across the
  window; W0125 seed 7 falls −0.040), so the window-averaged
  values are averages over a still-moving world — the step is
  stable because both arms drift the same way, but AA6's 0.002
  margin is below the drift scale while AA3's 0.018 margin is
  not in doubt the same way. At w = 0.003125 the time constant
  is ~3200 ticks against 1500 projection ticks, so the next
  prereg faces the lengthening question sharper than this one
  did.
- **The hybrid still loses the sum at matched w** (AA7 FAIL, but
  the edge improved): W00625 − U000625 on P+W at 0.50 is −0.015
  (P +0.180, W −0.195; per-seed dP +0.114 to +0.229, 10/10
  positive, and per-seed dW −0.270 to −0.142, 10/10 negative) —
  improved from −0.020 at w = 0.0125, the first improvement in
  the matched-w series, but still a loss. Slowing the ungated
  arm alone buys +0.200 of sum at 0.50 (U000625 1.545 vs U 1.345;
  P +0.193, W +0.007 — W now rises with slowing for the ungated
  arm too) and +0.803 at 0.70, and beats the best hybrid on the
  sum at every grid point. The hybrid's allocation advantage,
  which was +0.004 on the sum at w = 1.0, is now negative and
  has stopped getting worse without turning back — so the
  combination's expected sum gain over the tuned-w hybrid alone
  is ~0, and any combination must be judged on P, against the
  tuned-w hybrid at the same w. The lock still carries the gain
  (W00625 lock gap +0.388 at 0.50, the largest in the arc;
  per-seed r = 0.88–0.92 for every arm), while the cascades are
  nearly gone (W00625 chain 1.320, rate 19.42 at 0.50, against
  H's 14.199 and 236.76) — and one seed (W00625 seed 3 at 0.20)
  fired zero eurekae in the whole window, sitting above the 0.9
  threshold on every tick (P 0.985–0.993): at the finest w a
  world can be too locked to eureka at all.

## Headline result (v0.16.0, measured 2026-12-09, 4/7 claims PASS)

- **The finer step buys the largest sum step since the boundary**
  (Z1 PASS, Z2 PASS, Z4 PASS, Z5 PASS): W0125 (w = 0.0125) beats
  ungated on P at 0.50 by +0.362 (0.946 vs 0.584, 10/10 seeds
  positive, tightest per-seed spread in the arc, 0.919–0.964)
  and on P+W by +0.173 (1.518 vs 1.345) — the best joint order
  the arc has measured at the main condition (previous best W025
  1.505). The best-w sum gap over ungated grows with heat:
  −0.045 at 0.20, +0.173 at 0.50, +0.772 at 0.70. The cliff
  stays at the grid edge (W0125 0.700 vs ungated 0.478, +0.222),
  and all slowed arms pin at the edge, so only the P at 0.70
  discriminates them (W0125 0.922, W025 0.892, U00125 0.768).
- **But the extension misses both bars it was judged against**
  (Z3 FAIL, Z6 FAIL): W0125's P+W exceeds frozen W025's 1.505 by
  +0.013, less than half of the +0.03 bar, and the W0125 − W025 step is
  +0.013099 against the <= +0.01 asymptote bar — a fail by
  0.003, and the bar is not moved. The steps across the
  boundary are +0.006 (W15 → W10, frozen), +0.004 (W10 →
  W075), +0.006 (W075 → W05), +0.011 (W05 → W025), +0.013
  (W025 → W0125): the last step is the LARGEST since the boundary,
  again, so the prereg's halving extrapolation (w = 0.0125 buys
  ~+0.003, asymptote ~1.508) was wrong in both halves — measured
  W0125 is 1.518, above the expected asymptote. The sum does not turn
  by w = 0.0125, and it does not asymptote cleanly either. It creeps
  — and the creep is speeding up. The decision rule therefore
  fires its third branch: extend to w = 0.00625 BEFORE combining
  — v0.17.0, not built here. The drift check the prereg chose
  (measure explicitly, first vs second half of the window, seeds
  7/42/21) shows the world is still moving inside the measure
  window in ALL slowed arms (W0125 seed 7: P +0.018, W −0.058
  across the window; W025 and U00125 drift by as much), so the
  window-averaged values are averages over a still-moving world
  — the step is stable because both arms drift the same way, but
  Z6's 0.003 margin is below the drift scale while Z3's 0.017
  margin is not in doubt the same way. At w = 0.00625 the time
  constant is ~1600 ticks against 1500 projection ticks, so the
  next prereg should consider lengthening the run.
- **The hybrid still loses the sum at matched w** (Z7 FAIL, the
  new claim): W0125 − U00125 on P+W at 0.50 is −0.020 (P +0.154,
  W −0.174; per-seed dP +0.089 to +0.199, 10/10 positive, and
  per-seed dW −0.243 to −0.120, 10/10 negative) — the same margin
  as −0.020 at w = 0.025. Slowing the ungated arm alone buys
  +0.193 of sum at 0.50 (U00125 1.538 vs U 1.345; P +0.208,
  W −0.015) and +0.786 at 0.70, and beats the best hybrid on the
  sum at every grid point. The hybrid's allocation advantage,
  which was +0.004 on the sum at w = 1.0, is now negative and
  shows no sign of turning back as w falls — so the combination's
  expected sum gain over the tuned-w hybrid alone is ~0, and any
  combination must be judged on P, against the tuned-w hybrid at
  the same w. The lock still carries the gain (W0125 lock gap
  +0.378 at 0.50, the largest in the arc; per-seed r = 0.89–0.92
  for every arm), while the cascades are nearly gone (W0125 chain
  1.323, rate 32.20 at 0.50, against H's 14.199 and 236.76) — and
  one seed (W0125 seed 3 at 0.20) fired zero eurekae in the whole
  window, sitting above the 0.9 threshold on every tick (P
  0.983–0.992): at the finest w a world can be too locked to
  eureka at all.

## Headline result (v0.15.0, measured 2026-12-08, 4/6 claims PASS)

- **The deeper step buys the largest sum step since the boundary**
  (Y1 PASS, Y2 PASS, Y4 PASS, Y5 PASS): W025 (w = 0.025) beats
  ungated on P at 0.50 by +0.347 (0.931 vs 0.584, 10/10 seeds
  positive, tightest per-seed spread in the arc, 0.908–0.948)
  and on P+W by +0.160 (1.505 vs 1.345) — the best joint order
  the arc has measured at the main condition (previous best W05
  1.494). The best-w sum gap over ungated grows with heat:
  −0.045 at 0.20, +0.160 at 0.50, +0.746 at 0.70. The cliff
  stays at the grid edge (W025 0.700 vs ungated 0.478, +0.222),
  and all slowed arms pin at the edge, so only the P at 0.70
  discriminates them (W025 0.892, W05 0.845, U0025 0.747).
- **But the extension misses both bars it was judged against**
  (Y3 FAIL, Y6 FAIL): W025's P+W exceeds frozen W05's 1.494 by
  +0.011, a third of the +0.03 bar, and the W025 − W05 step is
  +0.011166 against the <= +0.01 asymptote bar — a fail by
  0.001, and the bar is not moved. The steps across the
  boundary are +0.006 (W15 → W10, frozen), +0.004 (W10 →
  W075), +0.006 (W075 → W05), +0.011 (W05 → W025): the last
  step is the LARGEST since the boundary, not the smallest, so
  the prereg's halving extrapolation (w = 0.025 buys ~+0.003,
  asymptote ~1.497) was wrong in both halves — measured W025 is
  1.505, above the expected asymptote. The sum does not turn by
  w = 0.025, and it does not asymptote cleanly either. It creeps
  — and the creep is speeding up. The decision rule therefore
  fires its third branch: extend to w = 0.0125 BEFORE combining
  — v0.16.0, not built here. One qualification the drift check
  adds: the world is still moving inside the measure window in
  BOTH arms (W025 seed 7: P +0.026, W −0.071 across the window;
  W05 seed 7 drifts by as much), so the window-averaged values
  are averages over a still-moving world — the step is stable
  because both arms drift the same way, but Y6's 0.001 margin
  is below the drift scale while Y3's 0.019 margin is not in
  doubt the same way.
- **Slowing is a world lever, and at w = 0.025 the ungated arm
  beats the best hybrid on the sum at every grid point** (the
  U0025 control): slowing the ungated arm alone buys +0.179 of
  sum at 0.50 (U0025 1.525 vs U 1.345; P +0.210, W −0.030) and
  +0.758 at 0.70, against the hybrid's +0.160 and +0.746 over
  the same baseline. At matched w = 0.025 the hybrid's sum edge
  over ungated is −0.020 (P +0.138, W −0.157; per-seed dP
  +0.079 to +0.191, 10/10 positive, and per-seed dW −0.210 to
  −0.115, 10/10 negative) — slightly better than −0.023 at
  w = 0.05, still worse than −0.009 at w = 0.5 and −0.006 at
  w = 0.25. The hybrid's allocation advantage, which was +0.004
  on the sum at w = 1.0, is now negative and shows no sign of
  turning back as w falls. The lock still carries the gain
  (W025 lock gap +0.362 at 0.50, the largest in the arc; per-seed
  r = 0.89–0.92 for every arm), while the cascades are nearly
  gone (W025 chain 1.344, rate 47.72 at 0.50, against H's 14.199
  and 236.76) — which is why the combination's expected sum gain
  is now small and possibly ~0: the H3 cubic shape tunes cascade
  boosts, and at w = 0.025 there is almost nothing left to tune.

## Headline result (v0.14.0, measured 2026-12-08, 4/6 claims PASS)

- **The extension buys a real but small sum step — and the step
  did not halve** (X1 PASS, X2 PASS, X4 PASS, X5 PASS): W05
  (w = 0.05) beats ungated on P at 0.50 by +0.326 (0.910 vs
  0.584, 10/10 seeds positive, tightest per-seed spread in the
  arc, 0.885–0.931) and on P+W by +0.149 (1.494 vs 1.345) — the
  best joint order the arc has measured at the main condition
  (previous best W10 1.484). The best-w sum gap over ungated
  grows with heat: −0.039 at 0.20, +0.149 at 0.50, +0.706 at
  0.70. The cliff stays at the grid edge (W05 0.700 vs ungated
  0.478, +0.222), and all four slowed arms pin at the edge, so
  only the P at 0.70 discriminates them (W05 0.845, W075 0.804,
  W10 0.779, U005 0.712).
- **But the extension misses both bars it was judged against**
  (X3 FAIL, X6 FAIL): W05's P+W exceeds frozen W10's 1.484 by
  +0.010, a third of the +0.03 bar, and the W05 − W10 step is
  +0.010384 against the <= +0.01 asymptote bar — a fail by
  0.0004, and the bar is not moved. The steps across the
  boundary are +0.006 (W15 → W10, frozen), +0.004 (W10 →
  W075), +0.006 (W075 → W05): the last step is LARGER than the
  one before it, so the prereg's halving extrapolation (w = 0.05
  buys ~+0.003, asymptote ~1.487) was wrong in both halves —
  measured W05 is 1.494, above the expected asymptote. The sum
  does not turn by w = 0.05, and it does not asymptote cleanly
  either. It creeps. The decision rule therefore fires its third
  branch: extend to w = 0.025 BEFORE combining — v0.15.0, not
  built here.
- **Slowing is a world lever, and at w = 0.05 the ungated arm
  beats the best hybrid on the sum at every grid point** (the
  U005 control): slowing the ungated arm alone buys +0.171 of
  sum at 0.50 (U005 1.517 vs U 1.345; P +0.197, W −0.025) and
  +0.716 at 0.70, against the hybrid's +0.149 and +0.706 over
  the same baseline. At matched w = 0.05 the hybrid's sum edge
  over ungated is −0.023 (P +0.129, W −0.152; per-seed dP
  +0.073 to +0.203, 10/10 positive, and per-seed dW −0.114 to
  −0.203, 10/10 negative) — worse than −0.009 at w = 0.5 and
  −0.006 at w = 0.25. The hybrid's allocation advantage, which
  was +0.004 on the sum at w = 1.0, is now negative and GROWING
  as w falls. The lock still carries the gain (W05 lock gap
  +0.339 at 0.50, the largest in the arc; per-seed r = 0.91–0.93
  for every arm), while the cascades are nearly gone (W05 chain
  1.500, rate 70.14 at 0.50, against H's 14.199 and 236.76) —
  which is why the combination's expected sum gain is now small
  and possibly ~0: the H3 cubic shape tunes cascade boosts, and
  at w = 0.05 there is almost nothing left to tune.

## Headline result (v0.13.0, measured 2026-12-08, 4/6 claims PASS)

- **The sum keeps rising as w falls — the smallest w wins
  everywhere at the main condition** (W1 PASS, W2 PASS, W4 PASS,
  W5 PASS): W10 (w = 0.10) beats ungated on P at 0.50 by +0.296
  (0.880 vs 0.584, 10/10 seeds positive, tightest per-seed spread
  in the arc, 0.847–0.906) and on P+W by +0.138 (1.484 vs 1.345)
  — the best joint order the arc has measured at the main
  condition (previous best SLOWER 1.455). The best-w sum gap over
  ungated grows with heat: −0.024 at 0.20, +0.138 at 0.50, +0.632
  at 0.70. The cliff moves to the grid edge (W10 0.700 vs ungated
  0.478, +0.222), and the cliff moves right monotonically with
  slowing for every tuned arm (H 0.550, W75 0.589, SLOW 0.641,
  W35 0.692, SLOWER/W15/W10 0.700 edge).
- **But the tuning bar misses by 0.001, and there is no interior
  optimum** (W3 FAIL, W6 FAIL): W10's P+W exceeds frozen
  SLOWER's 1.455 by +0.029, one thousandth short of the +0.03
  bar, which is not moved — and the best-w arm IS w = 0.10, so
  the first leg of W6 is +0.000. The sum curve at 0.50 across w
  is 1.349, 1.377, 1.407, 1.434, 1.455, 1.477, 1.484: the steps
  are +0.028, +0.030, +0.027, +0.020, +0.023, +0.006 — the last
  step buys only 0.006, so the curve is flattening hard as it
  approaches the boundary. The optimum is heat-dependent: W75
  wins the sum at 0.20, W35 at 0.40 (by 0.001 over SLOWER), W10
  from 0.50 up. The decision rule therefore says extend the
  sweep below 0.10 first (w = 0.05), then combine the tuned w
  with the steepest boost shape — v0.14.0, not built here.
- **Slowing is a world lever, not a hybrid lever** (the U-at-w
  controls): slowing the ungated arm alone buys +0.115 of sum at
  0.50 (U025 1.461 vs U 1.345) and +0.509 at 0.70, while at
  matched w the hybrid's sum edge over ungated is zero or
  negative (SLOW − U05 = −0.009, SLOWER − U025 = −0.006 at
  0.50). The hybrid still wins P at matched w (+0.105 for
  SLOWER − U025) but loses W by more (−0.111). The sum win of
  W10 over U (+0.138) decomposes as +0.115 from slowing the
  world alone and only +0.023 from the hybrid. The arc's biggest
  lever is a property of the world, not of the drive — any future
  lever must now be tested at matched w, not only at w = 1.0.
  The lock still carries the gain (W10 lock gap +0.306 at 0.50,
  the largest in the arc; per-seed r = 0.93–0.95 for every tuned
  arm except W75 at 0.7411), while the cascades are nearly gone
  (W10 chain 1.868, rate 97.80 at 0.50, against H's 14.199 and
  236.76).

## Headline result (v0.12.0, measured 2026-12-08, 5/6 claims PASS)

- **Slowing the world fixes the sum — the first joint-order pass
  since v0.3.0** (V1 PASS, V2 PASS, V4 PASS, V5 PASS, V6 PASS):
  SLOW (w = 0.5) beats ungated on P at 0.50 by +0.146 (0.730 vs
  0.584, 10/10 seeds positive) and on P+W by +0.062 (1.407 vs
  1.345) — the first arm to clear the +0.03 sum bar since v0.3.0.
  SLOWER (w = 0.25) does better still: P 0.809, P+W 1.455 (+0.109
  over ungated), the best joint order the arc has measured at the
  main condition (previous best H3 1.370). The best slower-world P
  holds the band with margin to spare (0.809 vs the 0.65 bar), and
  the cliff moves further than any arm before it (SLOWER 0.700,
  the grid edge, vs ungated 0.478 — +0.222; SLOW 0.641 alone
  moves it +0.163).
- **The advantage grows with heat, the opposite of every previous
  lever**: SLOW − U on P+W is +0.054 at 0.20 and +0.274 at 0.70;
  SLOWER − U on P+W is +0.017 at 0.20 and +0.465 at 0.70. The W
  loss against ungated shrinks with heat and turns into a W GAIN
  above the cliff (SLOW − U on W: −0.084 at 0.50, +0.025 at 0.60,
  +0.086 at 0.70). The shape showed the same sign at a fraction of
  the size; slowing the world shows it at +0.149 against H on W at
  0.70, with a P gain alongside it.
- **But the W saving the prereg predicted does not happen** (V3
  FAIL): SLOW's W at 0.50 is 0.677 vs frozen H's 0.697 (−0.020,
  8/10 seeds negative), SLOWER's 0.645 (−0.052). The prereg's
  steady-state analysis predicted P up and W down, and the
  spell-retention reasoning behind V3 was wrong — but V2 passes
  anyway, because the P gain (+0.146) is ~7× the W loss against H
  (−0.020): the trade is lopsided in P's favour, unlike F's
  (+0.075 P for −0.139 W). Slowing the world is not a W-saving
  lever at the main condition; it is a P lever so strong it swamps
  its own W cost.
- **The rate falls, the chains shorten, and the P gain is not a
  chain effect** (V6 PASS on the bar, mechanism sentence wrong):
  the eureka rate at 0.50 falls from H's 236.76 to SLOW's 187.22
  (−20.9%) and SLOWER's 146.34 (−38.2%), but the chain mean
  collapses from 14.199 to 5.748 and 2.941 — the prereg's "longer,
  cleaner chains" is falsified by the chain column even as the rate
  bar passes. The world sits close to psi and stays above the
  threshold instead of crossing it. The lock carries the gain: the
  lock gap at 0.50 is +0.147 (SLOW) and +0.230 (SLOWER), and the
  per-seed lock-gain / P-gain correlation is r = 0.9469 for SLOW —
  the highest in the arc. The decision rule fires the first branch:
  slowing the world fixes the sum, and the arc moves to tuning w —
  v0.13.0, not built here.

## Headline result (v0.11.0, measured 2026-12-08, 3/6 claims PASS)

- **The shape buys W at a small P cost — half the bar** (U1 PASS,
  U3 FAIL, U6 PASS): H2 beats ungated on P at 0.50 by +0.061
  (0.645 vs 0.584, 10/10 seeds positive) and buys W +0.025 against
  frozen H (0.722 vs 0.697, 10/10 seeds positive, largest on seed
  31, +0.072) for a P cost of only 0.008 against H — |H2 P − frozen
  H P| = 0.008, inside the 0.01 bar. H3 buys more W (+0.035) for
  more P (−0.014). The exchange rate falls with the exponent: 3.3 W
  per P for the first step, 1.5 for the second.
- **The sum rises but not enough, and the band misses by 0.005**
  (U2 FAIL, U4 FAIL): H2's P+W at 0.50 is 1.367 vs 1.345 (+0.022,
  bar +0.03) and the best steeper P is 0.645 (bar 0.65). H3's sum
  (1.370) is the best joint order the arc has measured at the main
  condition — ahead of H (1.349) and ungated (1.345) — and still
  fails the frozen bar. The cliff still moves right (U5 PASS, H2
  0.535 vs ungated 0.478, +0.057), but H2's cliff sits left of H's
  (0.550): the shape gives back 0.015 of H's cliff move.
- **The shape helps most where the world is hottest**: at 0.65 and
  0.70 the steeper arms beat H on BOTH P and W (at 0.70, H2 − H is
  +0.023 on P and +0.054 on W), the opposite pattern to the gates.
  The decision rule fires the second branch: the shape does not fix
  the sum either, and the next candidate is slowing the world
  (a smaller world dt) — v0.12.0, not built here.

## Headline result (v0.10.0, measured 2026-12-08, 0/6 claims PASS)

- **The amplitude lever is dead** (T1 FAIL, T2 FAIL, T4 FAIL): H15
  keeps only +0.026 of the P gain at 0.50 (0.610 vs 0.584) and H10
  loses to ungated on P at every sigma_w (0.520 vs 0.584 at 0.50).
  The P loss accelerates: the first 0.005 of A costs −0.042 P, the
  second −0.090. The joint order never improves — H15 never beats H
  on P+W at any grid point, and H10's P+W at 0.50 is 1.171 vs 1.345.
- **W does not yield to amplitude at the cliff — it falls the wrong
  way** (T3 FAIL by 0.000, T6 FAIL inverted): H15's W at 0.50 is
  0.697 vs frozen H's 0.697 (gap −0.000), and H10's is 0.651. The
  W-vs-A slope flips with heat: smaller A costs less W at low heat
  (+0.033 at 0.20) and more W at and above the cliff (−0.035 at
  0.55) — the same sign flip the gates showed in v0.4.0/v0.5.0, now
  for amplitude. The main condition sits exactly on the flip.
- **The weak seeds collapse when A falls**: H10's P loss is
  concentrated on seeds 42 (−0.222) and 31 (−0.212), and its W loss
  on seed 42 (−0.281 vs H15). H10's cliff moves the wrong way
  (0.430 vs ungated 0.478). The lock follows P down (H10's lock gap
  −0.066 at 0.50, the first arm to lock worse than ungated), and the
  per-seed ΔL–ΔP correlation survives the sign flip (r = 0.97).
  The decision rule fires the third branch: the P gain needs the
  full A = 0.02, and the next candidate is a steeper disorder weight
  on the boosts at full A — v0.11.0, not built here.

## Headline result (v0.9.0, measured 2026-12-08, 4/6 claims PASS)

- **The hybrid keeps the P win and recovers half the W bill** (S1
  PASS, S3 PASS, S4 PASS, S5 PASS): H beats ungated on P at 0.50
  by +0.069 (0.652 vs 0.584), holds the 0.65 band (0.652, margin
  +0.002) and the cliff (+0.072, 0.550 vs 0.478), and recovers W by
  +0.074 against F (0.697 vs 0.623) — 53% of F's −0.139 W bill —
  for a P cost of only 0.007 against F. All 10 seeds gain P over
  ungated (the first arm with no losing seed), and seed 31 — the
  only seed F lost — gains +0.046. The per-seed lock gap and
  per-seed P gain correlate at r = 0.92, the highest in the arc.
- **The joint order ties ungated** (S2 FAIL): H's P+W at 0.50 is
  1.349 vs 1.345 (+0.004) — the P gain (+0.069) is almost exactly
  cancelled by the remaining W loss (−0.065). H beats F on the sum
  by +0.068 and at 6/8 grid points, but the sum against ungated
  does not rise. The decision rule fires the middle branch: the
  remaining W bill is structural to the uniform drive, and the next
  candidate is the smaller uniform drive (A < 0.02) — v0.10.0, not
  built here.
- **The mechanism it was built on does not fire** (S6 FAIL): the
  eureka rate falls by only 1.0% at 0.50 (236.76 vs 239.26) and
  rises at high heat. The W recovery comes from redistribution,
  not throttling: the boosts still fire just as often, but ordered
  sites are spared (q ≈ 0) while disordered sites absorb up to ~7x
  amplitude (q up to 11.9). The rate is set by the uniform base,
  not by the boosts — and any future tuning of the boost shape
  must be judged on W, not on the rate.

## Headline result (v0.8.0, measured 2026-12-08, 3/6 claims PASS)

- **The feed-forward beats the time average** (Q1 PASS, Q3 PASS,
  Q4 PASS): F beats ungated on P at 0.50 by +0.075 (0.659 vs 0.584),
  breaks the 0.65 band (first P above 0.584 at 0.50 in the
  gated/weighted series), and moves the cliff right by +0.071
  (0.549 vs 0.478) — the first rightward cliff move in the arc.
  8/10 seeds clear 0.60 (ungated 5/10). The site allocation was the
  binding constraint, not the time allocation: seven designs
  redistributed the drive over time and all lost; F redistributes
  nothing over time, only over sites, uniformly.
- **The win is bought with W** (Q2 FAIL): F's P+W at 0.50 is 1.282
  vs 1.345 (−0.064) — W falls 0.762 → 0.623, more than the P gain.
  The W gap is negative at every sigma_w, deepest at 0.55 (−0.150).
  F's eureka rate is far higher (239.26 vs 203.22 at 0.50) and its
  chains longer (13.367 vs 10.952): the uniform drive pushes more
  sites over the eureka threshold, so more cascade boosts fire at
  full amplitude — a feedback that pulls the world off chi.
- **The lock is the mechanism, per seed** (Q6 FAIL by 0.023, bar NOT
  moved): the mean lock gap at 0.50 is +0.077 (bar +0.10), but the
  per-seed lock gap and per-seed P gain correlate at r = 0.89, and
  seed 31 — the only seed where F locks worse (−0.048) — is the
  only seed where F's P is worse (−0.049). Q5 FAILS in the direction
  the prereg predicted as most likely: the advantage is larger at
  low heat (+0.095 at 0.20) than at the cliff (+0.075 at 0.50),
  confirming the v0.1.0 C4 reading under spooky cascades — the
  uniform drive is a low-heat tool. The decision rule fires in the
  PASS direction: the feed-forward is the answer and the gates /
  weights were the problem. The next question is whether the P win
  can be kept while paying less W — feed-forward with the empathy
  shape restored on the cascade boosts only — and it is v0.9.0,
  measured in the section above.

## Headline result (v0.7.0, measured 2026-12-08, 0/6 claims PASS)

- **The linear weight is a perfect null** (O1 FAIL, exactly zero):
  M1 changes P by +0.000 at 0.50 (0.584 vs 0.584) and by at most
  0.001 on every seed — a ±6% wobble around 1.0 that the world does
  not notice. The cliff is identical to the third decimal (0.478).
  A 1.036x contrast buys 0.000.
- **The rank weight costs exactly what the best gate cost** (O2 FAIL,
  O3 FAIL): M2 loses to ungated by 0.013 at 0.50 (0.571 vs 0.584),
  with mean P 0.5707 against the per-seed gate Arm P's frozen 0.5709
  — a difference of 0.00014. Two different mechanisms for
  concentrating the drive into clear moments land on the same P. The
  world does not distinguish them: any distribution that puts more
  drive on clear moments and less on unclear ones costs ~0.013,
  whether the less-clear moments get zero or half.
- **Weighting is dead in this toy** (decision rule fires): six designs
  have now lost to the time average — five gates and the rank weight
  — plus the linear weight, which is a null, not a loss. The next
  mechanism is a different one — driving the world with the source's
  PHASES, not its clarity (a direct phase-locked broadcast), or
  slowing the world so it follows the clear spells instead of
  averaging them away — and it is v0.8.0, not built here.

## Headline result (v0.6.0, measured 2026-12-08, 1/6 claims PASS)

- **The starvation was real and it was fixed — and it was not enough**
  (N1 FAIL, N2 FAIL by 0.001): seed 42's P at 0.50 goes from 0.021
  (Arm B, pooled) to 0.517 (Arm P, per-seed), against 0.516 ungated
  — fully recovered. Seed 11 goes from 0.311 to 0.513, against 0.501
  ungated. Together the two starved seeds contribute +0.070 to the
  mean against Arm B. But the previously healthy seeds pay for it:
  seed 3 falls 0.627 → 0.507, seed 31 0.484 → 0.432, seed 29 0.661 →
  0.624. Arm P beats Arm B by +0.049 — one thousandth short of the
  +0.05 bar, which is NOT moved — and still loses to ungated by
  0.013 (0.571 vs 0.584). The proxy ranking at budget-preserving
  scale is now complete: per-seed D 0.571 > variance 0.549 > pooled
  D 0.522 — and the best proxy still loses to the time average.
- **Gating is dead in this toy** (decision rule fires): five gate
  designs have now lost to the time average — steadiness halved
  (−0.091), D-level halved (−0.124), D-level budget-restored
  (−0.062), variance budget-restored (−0.034), per-seed D-level
  budget-restored (−0.013). The deficit shrank at every step as the
  proxy, the budget and the heterogeneity were fixed one by one, and
  the last step still did not cross zero. The cliff moves the wrong
  way for the fifth gated arm in a row (P 0.462 vs ungated 0.478).
  The one PASS (N4) is a design check: every seed's duty is exactly
  0.500. The next mechanism is a different one — continuous
  amplitude modulation by D, with no OFF ticks at all — and it is
  v0.7.0, not built here.

## Headline result (v0.5.0, measured 2026-12-08, 1/6 claims PASS)

- **Budget restoration is worth +0.06 — and it is not enough**
  (M4 PASS, M1 FAIL): restoring the mean drive lifts P by +0.062 for
  the D-level gate (B − A at 0.50: 0.522 − 0.460) and by +0.057 for
  the variance gate (C − V at 0.50: 0.549 − 0.493). The halving WAS
  part of the problem. But the budget-restored arms still lose to
  ungated at 0.50 (C −0.034, B −0.062), and on P+W everywhere except
  one cell. No tested gate — steadiness or D level, halved or
  budget-preserved — beats broadcasting the time average.
- **The D-level proxy selects genuinely clearer moments — and still
  loses to steadiness** (M3 FAIL): mean D during ON ticks vs OFF
  ticks at 0.50 is +0.0346 for Arms A/B (0.9588 vs 0.9242), 2.5x the
  variance gate's +0.0136 — yet Arm A (0.460) loses to the variance
  gate (0.493) at the same duty. The pooled-median threshold starves
  low-D* seeds: seed 42 (D* 0.898) has duty 0.051 and its P at 0.50
  collapses to 0.004 in Arm A, 0.021 in Arm B, against 0.516
  ungated. The proxy was not the problem; the pooled threshold's
  heterogeneity was.
- **The cliff moves the wrong way for every gated arm** (M5 FAIL):
  ungated 0.478, Arm C 0.446, Arm B 0.427, Arm A 0.400 (edge).
  Gating shrinks the usable band in all its forms.

## Headline result (v0.4.0, measured 2026-12-08, 2/6 claims PASS)

- **The gate fails — it halves the drive for a +1.4% clearer source**
  (K1 FAIL): at sigma_w 0.50, gated P 0.493 vs ungated 0.584 (−0.091),
  and P falls at every sigma_w (−0.082 at 0.20, −0.100 at 0.70). A
  diagnostic on the returned D series shows why: mean D during ON
  ticks is 0.9460 vs 0.9324 during OFF ticks (+0.0136). Steadiness (low
  variance) correlates only weakly with clarity (high D) — the gate
  buys a barely clearer source at the price of half the drive.
- **The cliff moves the wrong way** (K3 FAIL): ungated, P crosses 0.60
  at sigma_w 0.478 (bracket 0.45–0.50) — the fine grid pins the v0.3.0
  cliff. Gated, P is already 0.570 at 0.40, so the crossing sits at or
  below the grid edge. Gating shrinks the usable band by at least one
  grid step instead of extending it.
- **The gate is real, and the world is preserved** (K4, K5 PASS): mean
  duty 0.500 (per-seed 0.218–0.767), and W gated 0.732 at 0.50 (8/10
  seeds >= 0.70). But W is lower than ungated (0.762): the gate costs W
  too at 0.50, just less than it costs P. The gate's disadvantage is
  flat across heat (K6 FAIL, −0.009) — no cliff shape at all.
- **No active disordering**: gated W stays above the no-drive baseline
  at 0.50 (0.732 vs 0.586) and 0.70 (0.268 vs 0.203). The gate weakens
  the projection; it does not disorder the world beyond removing drive.

## Headline result (v0.3.0, measured 2026-12-08, 5/6 claims PASS)

- **Spooky helps where the world is hot** (H1 PASS): at sigma_w 0.70,
  spooky beats local on P+W by +0.062 (0.717 vs 0.654) — and adds
  nothing at sigma_w 0.05 (+0.002, H5 PASS), so the null holds: spooky
  is a high-disorder tool, not a general drive increase. But it lifts a
  broken box; at 1.10 spooky is slightly worse than local (0.115 vs
  0.128), because past the melt the global field feeds noise.
- **Cascades are much higher when hot** (H2 PASS): mean chain size more
  than doubles, 4.466 → 9.237 (+4.771), and eurekas come 2.4x more
  often (H4 PASS, rate 98 → 235 per 100 ticks).
- **Chains peak at intermediate heat** (H6 PASS): 4.466 → 7.344 →
  12.302 → 9.237 across sigma_w 0.20 → 0.40 → 0.70 → 1.10. At the
  hottest there are more eurekas but they chain shorter — noise
  crossings do not cohere. The one-step cascade mean shows the same peak
  (2.05 → 2.23 → 2.44 → 2.32).
- **The projection melts before the membrane does** (H3 FAIL): P =
  0.327 at sigma_w 0.70 (0/10 seeds reach 0.60), while the membrane's
  fidelity melt sits at 1.10. W collapses first (0.812 → 0.390), so the
  projection has nothing to hold onto. The cliff sits between 0.40 and
  0.70 — a finer sweep, and the coherence-gated projection (v0.4.0),
  are the next questions.

## Headline result (v0.2.0, measured 2026-12-08, 2/6 claims PASS)

- **Gravity does not add joint order** (G1 FAIL): P+W is flat across the
  gamma grid (1.597 → 1.589) while P falls (0.725 → 0.675) and W rises
  (0.872 → 0.914). Gravity is a compromise dial — it trades intention
  for world comfort almost 1:1. The best nonzero gravity (gamma* = 0.005)
  is still 0.001 below no-gravity.
- **Love and gravity interfere** (G2 FAIL): synergy S = −0.015 at gamma*,
  more negative with gamma (0.000 → −0.043). Gravity helps the anchorless
  world (+0.035) and barely moves the blend (−0.008), so it substitutes
  for the anchor instead of adding to it. S is flat across disorder, so
  G6 fails exactly (−0.000).
- **Cascades propagate, one step** (G3 PASS): mean cascade size 2.056
  (78% of eurekas pull at least one neighbour), but flat in gamma, so G5
  fails (+0.008). The factor caps at 3 by construction — only immediate
  neighbours are counted.
- **The guardrail holds, narrowly** (G4 PASS): stabilized D 0.9809 at
  gamma*, margin +0.0009, with 4/10 seeds individually below the bar.
  Gravity drags D even with no noise.

## Headline result (v0.1.0, measured 2026-12-08, 5/7 claims PASS)

- The win-win box is **real**: empathy+blend carries the intention
  (P = 0.704, baseline 0.517) while the world keeps 0.890 of its own
  pattern (baseline 0.943). Projection without erasure is mathematically
  possible inside this toy.
- **Love matters** (C6 PASS): at matched fidelity, blending beats
  overwriting on world integrity by 0.135 (W 0.890 vs 0.755).
- **Empathy helps most where the world is most disordered** (C7 PASS):
  its advantage over blind rises monotonically with disorder
  (−0.105 → −0.068 → −0.023). The L6 shape holds for the projector.
- **But empathy loses the sum** (C4 FAIL): blind beats empathy on P+W by
  0.068 at the main condition. The cheap P is on the ordered sites — a
  uniform drive converts W to P nearly for free there — while empathy
  spends its budget on sites far from psi in random directions.
- **And stabilize-first changes nothing** (C5 FAIL, exactly): stabilized
  vs unstabilized source project identically, P 0.704 vs 0.704, gap
  −0.000, seed by seed. The loop holds mean D at D*; it reduces variance,
  it does not raise mean clarity — and a time-averaged projection inherits
  the mean. Even var(P) is identical (0.00269 vs 0.00269).

Reading: projection works, love works, and the listening lever follows the
disorder gradient — but two intuitions were wrong. Empathy is a
high-disorder tool, not a general maximizer; and "stabilize, then project"
is the wrong order for a projection that transfers the mean. Gravity did
not rescue either: it trades P for W and substitutes for the anchor.
Spooky extends the usable band into the heat without moving the cliff:
the projection melts near sigma_w 0.5, well below the membrane's 1.10.
The coherence gate (v0.4.0) did not rescue it either: gating on
steadiness halves the drive for a +1.4% clearer source, and P falls
everywhere. The D-level gate and budget-preserving gating (v0.5.0)
did not rescue it either: restoring the mean drive recovers +0.06,
the D-level proxy selects clearer moments (+3.5% D) and still loses
to steadiness at the same duty, because the pooled threshold starves
low-D* seeds. The per-seed D-level gate (v0.6.0) did not rescue it
either: it fixed the starvation (seed 42: 0.021 → 0.517) and still
lost to ungated by 0.013, missing its own comparison bar by 0.001 —
so the decision rule fires and gating is dead in this toy. The
continuous amplitude modulation (v0.7.0) did not rescue it either:
the linear weight is a perfect null (+0.000 at 0.50, cliff identical
to the third decimal) and the rank weight costs exactly what the best
gate cost (−0.013, mean P 0.5707 vs Arm P's frozen 0.5709) — so the
decision rule fires again and weighting is dead in this toy. The
direct phase-locked broadcast (v0.8.0) DID rescue P, and broke the
band: the uniform drive toward the source's live phases beats ungated
on P at 0.50 by +0.075 (0.659 vs 0.584), moves the cliff right by
+0.071 (0.549 vs 0.478), and the per-seed lock gap tracks the
per-seed P gain (r = 0.89) — but the win is bought with W (−0.139 at
0.50), so the joint order falls. The sharp next experiment is
feed-forward with the empathy shape restored on the cascade boosts
only, to keep the P win while paying less W. That is v0.9.0,
measured in the section above: it keeps the P win (+0.069), holds
the band and the cliff, recovers 53% of the W bill (+0.074), and
ties ungated on the joint order (+0.004) — while the rate mechanism
it was built on does not fire.

## How to run

```sh
python3 tests_projection.py   # 84/84 tests (stdlib only)
python3 run_projection.py     # v0.1.0: 210 runs, ~45 s; judges C1-C7
python3 run_projection_v0.2.0.py  # v0.2.0: 250 runs, ~77 s; judges G1-G6
python3 run_projection_v0.3.0.py  # v0.3.0: 170 runs, ~45 s; judges H1-H6
python3 run_projection_v0.4.0.py  # v0.4.0: 231 runs, ~88 s; judges K1-K6
python3 run_projection_v0.5.0.py  # v0.5.0: 471 runs, ~3m10 s; judges M1-M6
python3 run_projection_v0.6.0.py  # v0.6.0: 322 runs, ~2m07 s; judges N1-N6
python3 run_projection_v0.7.0.py  # v0.7.0: 322 runs, ~2m20 s; judges O1-O6
python3 run_projection_v0.8.0.py  # v0.8.0: 252 runs, ~1m41 s; judges Q1-Q6
python3 run_projection_v0.9.0.py  # v0.9.0: 342 runs, ~2m17 s; judges S1-S6
python3 run_projection_v0.10.0.py  # v0.10.0: 522 runs, ~3m36 s; judges T1-T6
python3 run_projection_v0.11.0.py  # v0.11.0: 522 runs, ~3m44 s; judges U1-U6
python3 run_projection_v0.12.0.py  # v0.12.0: 542 runs, ~2m50 s; judges V1-V6
python3 run_projection_v0.13.0.py  # v0.13.0: 1062 runs, ~5m28 s; judges W1-W6
python3 run_projection_v0.14.0.py  # v0.14.0: 762 runs, ~3m52 s; judges X1-X6
python3 run_projection_v0.15.0.py  # v0.15.0: 692 runs, ~3m31 s; judges Y1-Y6
python3 run_projection_v0.16.0.py  # v0.16.0: 712 runs, ~4m52 s; judges Z1-Z7
python3 run_projection_v0.17.0.py  # v0.17.0: 732 runs, ~4m39 s; judges AA1-AA7
```

`run_projection.py` aborts before judging if the regression gate fails:
the source BOTH mean var ratio must reproduce the frozen v0.2.0 value
0.9158506620072608. `run_projection_v0.2.0.py` adds a second gate: gamma 0
with cascades off must reproduce the frozen v0.1.0 empathy P/W for seed 7.
`run_projection_v0.3.0.py` adds a third gate: gamma 0, cascade ON, spooky
OFF must reproduce the frozen v0.2.0 empathy P/W for seed 7.
`run_projection_v0.4.0.py` adds a fourth gate: the gate forced ON
(gate_var = infinity) must reproduce the frozen v0.3.0 spooky empathy P/W
for seed 7. `run_projection_v0.5.0.py` adds three more: each gated arm
forced ON with scale 1.0 reproduces the frozen v0.3.0 spooky P/W for
seed 7; the ungated arm reproduces the frozen v0.4.0 ungated values;
and arm V (the v0.4.0 gate unchanged) reproduces the frozen v0.4.0
gated seed-7 P/W at sigma_w 0.50. `run_projection_v0.6.0.py` adds an
eighth gate: the per-seed gate run with a POOLED threshold (d_gate =
D_GATE, scale 2.0) reproduces the frozen v0.5.0 Arm B values
(10-seed mean and seed-7 P/W at sigma_w 0.50).
`run_projection_v0.7.0.py` adds a ninth gate: each modulation variant
with its weight frozen to a constant 1.0 (linear: D replaced by its
calibration mean; rank: rank replaced by 0.5) reproduces the frozen
v0.3.0 spooky P/W for seed 7. `run_projection_v0.8.0.py` adds a tenth
gate: the feed-forward arm F (condition "blind") with cascade/spooky
OFF reproduces the frozen v0.1.0 blind values — seed 7 and the
10-seed mean P/W at sigma_w 0.20. The task's literal tenth gate ("F
with theta_j replaced by psi_j reproduces ungated") cannot hold for
any F distinct from U, because the ungated drive already references
theta_j; the prereg defines the equivalent gate and why it is
equivalent (F differs from U only in the allocation shape, and the
cascade/spooky multipliers are condition-independent).
`run_projection_v0.9.0.py` adds an eleventh gate: the hybrid arm H
with its boost weights frozen uniform (boost_override = 1.0)
reproduces the frozen v0.8.0 Arm F values — the 10-seed mean and
seed-7 P/W at sigma_w 0.50. It also checks the re-measured F arm
against the same frozen values (gate 6c).
`run_projection_v0.10.0.py` adds a twelfth gate: each smaller-A arm
with A restored to 0.02 reproduces the frozen v0.9.0 hybrid values —
the 10-seed mean and seed-7 P/W at sigma_w 0.50 — proving the H15/H10
code path is H with only the amplitude changed.
`run_projection_v0.11.0.py` adds a thirteenth gate: each steeper arm
with its exponent set to 1.0 (linear) reproduces the frozen v0.9.0
hybrid values — the 10-seed mean and seed-7 P/W at sigma_w 0.50 —
proving the H2/H3 code path is H with only the exponent changed.
Gate 12 in v0.11.0 checks the re-measured H arm against the same
frozen values (v0.11.0 has no smaller-A arms, so the A-restoration
form is retired with them).
`run_projection_v0.12.0.py` adds a fourteenth gate: each slower-world
arm with its world step restored to 1.0 reproduces the frozen v0.9.0
hybrid values — the 10-seed mean and seed-7 P/W at sigma_w 0.50 —
proving the SLOW/SLOWER code path is H with only the world step
changed. Gate 12 in v0.12.0 checks the re-measured H arm against
the same frozen values; gate 13 keeps the steeper-arm form from
v0.11.0.
`run_projection_v0.13.0.py` adds a fifteenth gate: each tuned-w arm
(W75, W35, W15, W10) with its world step restored to 1.0 reproduces
the frozen v0.9.0 hybrid values — the 10-seed mean and seed-7 P/W at
sigma_w 0.50 — proving the tuned-w code path is H with only the
world step changed. Gate 14 in v0.13.0 keeps the slower-world form
from v0.12.0; gate 12 checks the re-measured H arm.
`run_projection_v0.14.0.py` adds a sixteenth gate: each extension arm
(W075, W05) with its world step restored to 1.0 reproduces the frozen
v0.9.0 hybrid values — the 10-seed mean and seed-7 P/W at sigma_w
0.50 — proving the extension code path is H with only the world step
changed. It also checks the re-measured W10 arm against the frozen
v0.13.0 W10 values (not a numbered gate). Gate 15 in v0.14.0 keeps
the tuned-w form from v0.13.0; gate 12 checks the re-measured H arm.
`run_projection_v0.15.0.py` adds a seventeenth gate: the deeper arm
(W025) with its world step restored to 1.0 reproduces the frozen v0.9.0
hybrid values — the 10-seed mean and seed-7 P/W at sigma_w 0.50 —
proving the deeper code path is H with only the world step changed. It
also checks the re-measured W05 arm against the frozen v0.14.0 W05
values (not a numbered gate). Gate 16 in v0.15.0 keeps the extension
form from v0.14.0; gate 12 checks the re-measured H arm.
`run_projection_v0.16.0.py` adds an eighteenth gate: the finer arm
(W0125) with its world step restored to 1.0 reproduces the frozen v0.9.0
hybrid values — the 10-seed mean and seed-7 P/W at sigma_w 0.50 —
proving the finer code path is H with only the world step changed;
the ungated-at-w control (U00125) with its world step restored to 1.0
reproduces the frozen v0.4.0 ungated values — the 10-seed mean P/W at
sigma_w 0.50 and the seed-7 P/W at sigma_w 0.20 — proving the finer
ungated code path is U with only the world step changed. It also
checks the re-measured W025 arm against the frozen v0.15.0 W025
values (not a numbered gate). Gate 17 in v0.16.0 keeps the deeper-arm
form from v0.15.0; gate 12 checks the re-measured H arm.
`run_projection_v0.17.0.py` adds a nineteenth gate: the finest arm
(W00625) with its world step restored to 1.0 reproduces the frozen v0.9.0
hybrid values — the 10-seed mean and seed-7 P/W at sigma_w 0.50 —
proving the finest code path is H with only the world step changed;
the ungated-at-w control (U000625) with its world step restored to 1.0
reproduces the frozen v0.4.0 ungated values — the 10-seed mean P/W at
sigma_w 0.50 and the seed-7 P/W at sigma_w 0.20 — proving the finest
ungated code path is U with only the world step changed. It also
checks the re-measured W0125 arm against the frozen v0.16.0 W0125
values (not a numbered gate). Gate 18 in v0.17.0 keeps the finer-arm
form from v0.16.0; gate 12 checks the re-measured H arm.
Targets D* come from `frozen_reference.json`, the frozen v0.1.0 Phase 1
reference, never re-measured.

## Limits

Classical toy only. D, P, W are geometric overlaps, not consciousness or
experience. "Quantum projection" is a metaphor for a classical drive from
one ring to another. "Intention", "empathy", "love" are named toy
parameters (a target pattern, a state-dependent coupling, a blending
rule), not measured human qualities. "Gravity" is a coupling term
(gamma * sin(phi − theta)) between two rings of oscillators, not physical
gravity. A eureka is a threshold crossing (local cos >= 0.9), not a
discovery; a cascade is neighbour threshold crossings inside 20 ticks,
not a chain of insights; a chain is threshold crossings linked through
ring neighbours within 20 ticks, not a chain of insights. "Spooky" is
nonlocal coupling in the toy (an antipode boost plus a global field),
not quantum entanglement. "Hot" is phase noise sigma_w, not physical
temperature. "The variance gate" is a threshold on the source's 50-tick
rolling variance of D, "the D-level gate" is a threshold on the source's
current overlap D, "the per-seed D-level gate" is a threshold on each
seed's own median overlap D — none is attention or awareness.
"Budget-preserving" means the drive is scaled by 1/calibration duty
when the gate is ON, so the time-averaged drive equals A only when the
realized duty equals the calibration duty. "Amplitude modulation" is a
continuous drive weight from the source's current overlap D (linear in
D, or the rank of D within the seed's own distribution) — not attention
or awareness, and not a volume knob on a real sound. "Phase-locked
broadcast" is a drive reference to the source's instantaneous phases:
a uniform drive A * sin(theta_j − phi_j) at every site, with theta_j
the source's live phase — not attention or awareness, not a radio
broadcast, and not a claim that the world "listens" to anything. The
lock L is mean cos(theta_j − phi_j) over the measure window — a
geometric phase relation between two rings, not a mind following
anything. "The hybrid" is a drive allocation: a uniform base drive
plus cascade boosts weighted by the target site's live disorder —
a coupling rule, not attention or awareness. "A" is the drive
amplitude, a toy parameter — the strength of the projection drive in
the simulation — not a physical quantity, not a voltage, not a sound
level. "World" is a second ring of
oscillators, not a place. "The boost-weight exponent" is a
drive-allocation shape — how the cascade boost budget is distributed
across boosted sites — not attention or awareness. "The world-step
factor" is a toy time-scale — how fast the world's own dynamics run
relative to the drive and to the source — not a physical time
dilation, not a claim about real time, and not a claim that any real
world can be slowed. No claim about
real minds, brains, or living organisms.

## Files

- `prereg.md` — frozen v0.1.0 claims and bars (before measurement).
- `prereg_v0.2.0.md` — frozen v0.2.0 claims and bars (before measurement).
- `prereg_v0.3.0.md` — frozen v0.3.0 claims and bars (before measurement).
- `prereg_v0.4.0.md` — frozen v0.4.0 claims and bars (before measurement).
- `prereg_v0.5.0.md` — frozen v0.5.0 claims and bars (before measurement).
- `prereg_v0.6.0.md` — frozen v0.6.0 claims and bars (before measurement).
- `prereg_v0.7.0.md` — frozen v0.7.0 claims and bars (before measurement).
- `prereg_v0.8.0.md` — frozen v0.8.0 claims and bars (before measurement).
  States the discovery that the drive already references theta_j, defines
  arm F as the uniform (blind) allocation under spooky cascades, and
  defines the equivalent tenth regression gate.
- `prereg_v0.9.0.md` — frozen v0.9.0 claims and bars (before measurement).
  Defines the hybrid arm H (uniform base, empathy-weighted cascade
  boosts, mean targeted multiplier 1.5 by construction) and the
  eleventh regression gate.
- `prereg_v0.10.0.md` — frozen v0.10.0 claims and bars (before measurement).
  Defines the smaller-A arms H15 (A = 0.015) and H10 (A = 0.010) and
  the twelfth regression gate; states the A-confound check (the boost
  normalization is A-free, so scaling A scales base and boosts
  together with no confound).
- `prereg_v0.11.0.md` — frozen v0.11.0 claims and bars (before measurement).
  Defines the steeper hybrids H2 (quadratic, q ∝ d²) and H3 (cubic,
  q ∝ d³) at the full A = 0.02 and the thirteenth regression gate;
  states the frozen "best steeper arm" selection rule and the
  decision rule (shape fixes the sum → tune the exponent; otherwise
  → slow the world).
- `prereg_v0.12.0.md` — frozen v0.12.0 claims and bars (before measurement).
  Defines the slower-world arms SLOW (w = 0.5) and SLOWER (w = 0.25) and
  the fourteenth regression gate; states the exact world-step definition
  (intrinsic drift ×w, drive at full per-tick strength, noise
  sigma_w * sqrt(w * DT)), the tick-fixed measure window, the
  steady-state equivalence analysis and its tension with V3, and the
  decision rule (sum fix → tune w; otherwise → a different world).
- `prereg_v0.13.0.md` — frozen v0.13.0 claims and bars (before measurement).
  Defines the tuned-w sweep (W75 w = 0.75, SLOW w = 0.5, W35 w = 0.35,
  SLOWER w = 0.25, W15 w = 0.15, W10 w = 0.10) and the U-at-w controls
  (U05, U025) and the fifteenth regression gate; states the frozen
  "best-w hybrid" selection rule (highest P+W at 0.50) and the decision
  rule (tuning beats the coarse pick → combine with the steepest boost
  shape; smallest w wins everywhere → extend below 0.10 first).
- `prereg_v0.14.0.md` — frozen v0.14.0 claims and bars (before measurement).
  Defines the extension below 0.10 (W075 w = 0.075, W05 w = 0.05) and
  the U-at-w = 0.05 control (U005) and the sixteenth regression gate;
  states the frozen "best-w hybrid" selection rule (the extension arm
  with the higher P+W at 0.50), the X6 asymptote falsifier (W05 − W10
  on P+W <= +0.01) and the decision rule (X3 passes → combine with
  the steepest boost shape at the tuned w; X3 fails but X6 passes →
  combine at w = 0.10; X6 fails → w = 0.025 before combining).
- `prereg_v0.15.0.md` — frozen v0.15.0 claims and bars (before measurement).
  Defines the deeper extension (W025 w = 0.025) and the U-at-w = 0.025
  control (U0025) and the seventeenth regression gate; states the
  frozen "best-w hybrid" selection rule (the deeper arm with the
  higher P+W at 0.50), the Y6 asymptote falsifier (W025 − W05
  on P+W <= +0.01), the drift check the prereg promises for the
  3.75-time-constant window, and the decision rule (Y3 passes →
  combine with the steepest boost shape at the tuned w; Y3 fails
  but Y6 passes → combine at w = 0.05; Y6 fails → w = 0.0125
  before combining).
- `prereg_v0.17.0.md` — frozen v0.17.0 claims and bars (before measurement).
  Defines the finest extension (W00625 w = 0.00625) and the U-at-w = 0.00625
  control (U000625) and the nineteenth regression gate; states the
  frozen "best-w hybrid" selection rule (the finest arm with the
  higher P+W at 0.50), the AA6 asymptote falsifier (W00625 − W0125
  on P+W <= +0.01), the AA7 matched-w claim (W00625 − U000625 on
  P+W >= 0), the drift decision the prereg freezes (measure the
  drift explicitly, first vs second half of the window, rather
  than lengthening the run — with the v0.16.0 evidence that the
  drift is not a settling transient, so lengthening would not buy
  a settled state), and the decision rule (AA3 passes → combine
  with the steepest boost shape at the tuned w; AA3 fails but AA6
  passes → combine at w = 0.0125; AA6 fails → w = 0.003125
  before combining).
- `prereg_v0.16.0.md` — frozen v0.16.0 claims and bars (before measurement).
  Defines the finer extension (W0125 w = 0.0125) and the U-at-w = 0.0125
  control (U00125) and the eighteenth regression gate; states the
  frozen "best-w hybrid" selection rule (the finer arm with the
  higher P+W at 0.50), the Z6 asymptote falsifier (W0125 − W025
  on P+W <= +0.01), the Z7 matched-w claim (W0125 − U00125 on
  P+W >= 0), the drift decision the prereg freezes (measure the
  drift explicitly, first vs second half of the window, rather
  than lengthening the run), and the decision rule (Z3 passes →
  combine with the steepest boost shape at the tuned w; Z3 fails
  but Z6 passes → combine at w = 0.025; Z6 fails → w = 0.00625
  before combining).
- `projection.py` — source + world simulator (source bit-identical to
  calibrator v0.2.0 at gamma 0, cascades off).
- `run_projection.py` — v0.1.0 runner + judge, with the regression gate.
- `run_projection_v0.2.0.py` — v0.2.0 runner + judge, with both gates.
- `run_projection_v0.3.0.py` — v0.3.0 runner + judge, with all three gates.
- `run_projection_v0.4.0.py` — v0.4.0 runner + judge, with all four gates.
- `run_projection_v0.5.0.py` — v0.5.0 runner + judge, with all seven gates.
- `run_projection_v0.6.0.py` — v0.6.0 runner + judge, with all eight gates.
- `run_projection_v0.7.0.py` — v0.7.0 runner + judge, with all nine gates.
- `run_projection_v0.8.0.py` — v0.8.0 runner + judge, with all ten gates.
- `run_projection_v0.9.0.py` — v0.9.0 runner + judge, with all eleven gates.
- `run_projection_v0.10.0.py` — v0.10.0 runner + judge, with all twelve gates.
- `run_projection_v0.11.0.py` — v0.11.0 runner + judge, with all thirteen gates.
- `run_projection_v0.12.0.py` — v0.12.0 runner + judge, with all fourteen gates.
- `run_projection_v0.13.0.py` — v0.13.0 runner + judge, with all fifteen gates.
- `run_projection_v0.14.0.py` — v0.14.0 runner + judge, with all sixteen gates.
- `run_projection_v0.15.0.py` — v0.15.0 runner + judge, with all seventeen gates.
- `run_projection_v0.16.0.py` — v0.16.0 runner + judge, with all eighteen gates.
- `run_projection_v0.17.0.py` — v0.17.0 runner + judge, with all nineteen gates.
- `tests_projection.py` — 112/112 tests.
- `frozen_reference.json` — frozen v0.1.0 Phase 1 D* values.
- `results_projection.md` — v0.1.0 measured results and reading (5/7).
- `results_projection_data.json` — v0.1.0 per-run summaries (210 runs).
- `results_projection_raw.txt` — console output of the v0.1.0 run.
- `results_projection_v0.2.0.md` — v0.2.0 measured results and reading
  (2/6).
- `results_projection_v0.2.0_data.json` — v0.2.0 per-run summaries
  (250 runs).
- `results_projection_v0.2.0_raw.txt` — console output of the v0.2.0 run.
- `results_projection_v0.3.0.md` — v0.3.0 measured results and reading
  (5/6).
- `results_projection_v0.3.0_data.json` — v0.3.0 per-run summaries
  (170 runs).
- `results_projection_v0.3.0_raw.txt` — console output of the v0.3.0 run.
- `results_projection_v0.4.0.md` — v0.4.0 measured results and reading
  (2/6).
- `results_projection_v0.4.0_data.json` — v0.4.0 per-run summaries
  (231 runs).
- `results_projection_v0.4.0_raw.txt` — console output of the v0.4.0 run.
- `results_projection_v0.5.0.md` — v0.5.0 measured results and reading
  (1/6).
- `results_projection_v0.5.0_data.json` — v0.5.0 per-run summaries
  (471 runs).
- `results_projection_v0.5.0_raw.txt` — console output of the v0.5.0 run.
- `results_projection_v0.6.0.md` — v0.6.0 measured results and reading
  (1/6).
- `results_projection_v0.6.0_data.json` — v0.6.0 per-run summaries
  (322 runs).
- `results_projection_v0.6.0_raw.txt` — console output of the v0.6.0 run.
- `results_projection_v0.7.0.md` — v0.7.0 measured results and reading
  (0/6).
- `results_projection_v0.7.0_data.json` — v0.7.0 per-run summaries
  (322 runs).
- `results_projection_v0.7.0_raw.txt` — console output of the v0.7.0 run.
- `results_projection_v0.8.0.md` — v0.8.0 measured results and reading
  (3/6).
- `results_projection_v0.8.0_data.json` — v0.8.0 per-run summaries
  (252 runs).
- `results_projection_v0.8.0_raw.txt` — console output of the v0.8.0 run.
- `results_projection_v0.9.0.md` — v0.9.0 measured results and reading
  (4/6).
- `results_projection_v0.9.0_data.json` — v0.9.0 per-run summaries
  (342 runs).
- `results_projection_v0.9.0_raw.txt` — console output of the v0.9.0 run.
- `results_projection_v0.10.0.md` — v0.10.0 measured results and reading
  (0/6).
- `results_projection_v0.10.0_data.json` — v0.10.0 per-run summaries
  (522 runs).
- `results_projection_v0.10.0_raw.txt` — console output of the v0.10.0 run.
- `results_projection_v0.11.0.md` — v0.11.0 measured results and reading
  (3/6).
- `results_projection_v0.11.0_data.json` — v0.11.0 per-run summaries
  (522 runs).
- `results_projection_v0.11.0_raw.txt` — console output of the v0.11.0 run.
- `results_projection_v0.12.0.md` — v0.12.0 measured results and reading
  (5/6).
- `results_projection_v0.12.0_data.json` — v0.12.0 per-run summaries
  (542 runs).
- `results_projection_v0.12.0_raw.txt` — console output of the v0.12.0 run.
- `results_projection_v0.13.0.md` — v0.13.0 measured results and reading
  (4/6).
- `results_projection_v0.13.0_data.json` — v0.13.0 per-run summaries
  (1062 runs).
- `results_projection_v0.13.0_raw.txt` — console output of the v0.13.0 run.
- `results_projection_v0.14.0.md` — v0.14.0 measured results and reading
  (4/6).
- `results_projection_v0.14.0_data.json` — v0.14.0 per-run summaries
  (762 runs).
- `results_projection_v0.14.0_raw.txt` — console output of the v0.14.0 run.
- `results_projection_v0.15.0.md` — v0.15.0 measured results and reading
  (4/6).
- `results_projection_v0.15.0_data.json` — v0.15.0 per-run summaries
  (692 runs).
- `results_projection_v0.15.0_raw.txt` — console output of the v0.15.0 run.
- `results_projection_v0.16.0.md` — v0.16.0 measured results and reading
  (4/7).
- `results_projection_v0.16.0_data.json` — v0.16.0 per-run summaries
  (712 runs).
- `results_projection_v0.16.0_raw.txt` — console output of the v0.16.0 run.
- `results_projection_v0.17.0.md` — v0.17.0 measured results and reading
  (4/7).
- `results_projection_v0.17.0_data.json` — v0.17.0 per-run summaries
  (732 runs).
- `results_projection_v0.17.0_raw.txt` — console output of the v0.17.0 run.

Built on: [self-observing-calibrator](https://github.com/sparkainlp-x/self-observing-calibrator)
(v0.2.0) and [consciousness-waves-membrane](https://github.com/sparkainlp-x/consciousness-waves-membrane)
(v0.4.0) — the membrane is the "world" side; this package projects into a
ring world first, before the structured membrane world.
