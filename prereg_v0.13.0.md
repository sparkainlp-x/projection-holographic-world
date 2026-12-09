# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Preregistration — Tune w, find the optimum: projection-holographic-world, v0.13.0

**Frozen before measurement, December 8, 2026. No bar in this file was fitted
to measured data. The bars W1–W6 are the task's, unchanged. v0.1.0's,
v0.2.0's, v0.3.0's, v0.4.0's, v0.5.0's, v0.6.0's, v0.7.0's, v0.8.0's,
v0.9.0's, v0.10.0's, v0.11.0's and v0.12.0's preregs and results are
untouched; this file extends them, it does not revise them.**

## The idea (Jean's directive)

"Do all logic for maximum scientific outcomes" — run the experiment the
v0.12.0 results named as the leading next one, and do NOT build another
gate, weight, amplitude, or boost-shape change. v0.12.0 fired the prereg's
decision rule in the first branch: slowing the world fixes the sum
(V2 +0.062 >= +0.03), so the arc moves to TUNING w.

v0.12.0 measured the w curve at only two points (0.5, 0.25) and the
curve was still rising at w = 0.25 on P and the sum — but not
everywhere: at 0.20 SLOW's sum (1.655) beats SLOWER's (1.618), so the
optimum w is heat-dependent (w = 0.5 at low heat, w <= 0.25 at the
main condition and above). v0.13.0 sweeps w finely — 0.75, 0.5, 0.35,
0.25, 0.15, 0.10 — against the whole sigma_w grid, and includes the
U-at-w<1 controls the v0.12.0 prereg named, so the tuning separates
"slowing helps the hybrid" from "slowing helps everything".

## The exact definition (read from projection.py, unchanged since v0.12.0)

The world update in run_projection is, per tick and per site i:

    intrinsic_i = wdet[i]
                  + KAPPA * (sin(ph[i-1] - ph[i]) + sin(ph[i+1] - ph[i]))
                  + kp_w * sin(chi[i] - ph[i])
    drift_i = w * intrinsic_i + betas[i] * sin(th[i] - ph[i])
    ph[i] += DT * drift_i + sigma_w * sqrt(w * DT) * N(0,1)

where DT = 0.1, KAPPA = 0.5, kp_w = KP = 0.03, betas[i] is the allocated
drive after cascade/spooky multipliers, th is the source's live phase,
and N(0,1) is the world's own RNG stream (seed*1000+777), one draw per
site per tick. w is the frozen world-step factor per arm (`world_step`
in run_projection, default 1.0). The world's intrinsic drift scales
with w; the drive enters at full per-tick strength; sigma_w is
per-unit-time, so the noise increment per tick is sigma_w * sqrt(w *
DT). The source is untouched (same cadence, same calibrator loop,
gamma = 0, so the source trajectory is identical in every arm for the
same seed). The RNG streams are untouched (one draw per site per tick
regardless of w). w = 1.0 reproduces the old code bit-for-bit (gate
14 proved it for SLOW/SLOWER; gate 15 proves it for the four new
tuned-w arms).

### The measure window (frozen, same as v0.12.0)

Fixed in TICKS: the last 500 ticks (ticks 1500–1999), the same window
as P/W in every version. Every arm gets the same number of drive
ticks; the comparison is at fixed wall-clock. The slow world is in
quasi-steady state by the measure window: the phase relaxation rate
is ≈ w * DT * (2*KAPPA + KP) = w * 0.103 per tick, so the time
constant is ≈ 10/w ticks — 13 ticks at w = 0.75, 20 at w = 0.5, 29
at w = 0.35, 40 at w = 0.25, 67 at w = 0.15, 100 at w = 0.10 —
against 1500 projection ticks. Even the slowest arm (w = 0.10) has
relaxed for 15 time constants before the window opens. (If the
measured P/W series show a drift across the window, that will be
reported — the series are stored.)

### Is this a relabelling of a swept parameter? (decided before measuring)

No — the v0.12.0 prereg settled this and it stands: the A-sweep
(v0.10.0) changed the drive with the noise fixed AND kept the
source's variation rate fixed relative to the world's response; the
sigma_w sweep (v0.3.0 grid) changed the noise with the drive fixed.
w changes the drive's relative authority (×1/w in world-time) AND
the source's relative variation rate (×1/w in world-time) AND
measures in wall-clock ticks — a linked combination that was never
swept. v0.13.0 sweeps that combination finely. If the measured
outcome coincides with an A-increase anyway, that is a finding
about the toy, not a design error — and it will be stated. One
new check the tuning makes possible: if w is only a relabelling
of A, the w curve at fixed A should retrace the A curve of
v0.10.0 in reverse (smaller w ~ larger A). v0.10.0's A curve at
0.50 was P 0.652 (A = 0.02), 0.610 (A = 0.015), 0.520 (A = 0.010)
— P FALLS as A falls. If w were a relabelling, P would fall as w
rises toward 1.0 from below in the same way; the v0.12.0 points
already contradict the relabelling in the direction that matters
(P RISES as w falls: 0.652 at w = 1.0, 0.730 at 0.5, 0.809 at
0.25). The tuning tests whether that rise continues, flattens,
or turns.

## Arms

All arms: same spooky+blend configuration, cascades ON, gamma 0,
source sigma 0.20, drive A = 0.02 (mean), same 10 seeds. NO gate,
NO weight in any arm. The hybrid H is the linear-boost hybrid
(uniform base, empathy-weighted cascade boosts, mean targeted
multiplier exactly 1.5).

- **W75** — hybrid H with world step w = 0.75.
- **SLOW** — hybrid H with w = 0.5 (v0.12.0 arm, re-measured).
- **W35** — hybrid H with w = 0.35.
- **SLOWER** — hybrid H with w = 0.25 (v0.12.0 arm, re-measured).
- **W15** — hybrid H with w = 0.15.
- **W10** — hybrid H with w = 0.10.
- **H** — frozen hybrid at w = 1.0, re-measured in the same run.
- **U** — ungated (empathy allocation) at w = 1.0, re-measured.
- **U05** — ungated at w = 0.5 (control: does slowing help the
  ungated arm too, or only the hybrid?).
- **U025** — ungated at w = 0.25 (same control, deeper).
- **F** — phase-locked broadcast (blind, uniform boosts) at w = 1.0,
  re-measured as a diagnostic (keeps gate 6c alive).

The ONLY difference between the six tuned-w arms (W75, SLOW, W35,
SLOWER, W15, W10) is the world-step factor; the drive, the boosts,
the source and the noise definition are identical in all of them.

## Contrast

- Tuned-w hybrids vs hybrid (H) vs phase-locked broadcast (F,
  diagnostic) vs ungated (U) vs ungated-at-w controls (U05, U025),
  same spooky+blend configuration, cascades ON, gamma 0, drive
  budget A = 0.02 (mean), source sigma 0.20, same 10 seeds. H, F
  and U are re-measured in this run (frozen v0.9.0/v0.8.0/v0.4.0
  values must reproduce — see gates 6, 12 and 14/15).
- Cliff sweep: sigma_w in {0.20, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65,
  0.70}, all eleven modes, 10 seeds each. The cliff for a mode is
  the sigma_w where the 10-seed mean P crosses 0.60 downward,
  linearly interpolated on the fine grid {0.40, 0.45, 0.50, 0.55,
  0.60, 0.65, 0.70} only (same grid and edge rules as v0.4.0–
  v0.12.0).
- Main condition for W1–W4 and W6: sigma_w 0.50, all arms.
- **"Best-w hybrid" (frozen selection rule, decided before
  measuring):** the tuned-w arm (W75, SLOW, W35, SLOWER, W15, W10)
  with the higher 10-seed mean P+W at sigma_w 0.50. The tuning
  optimizes the sum, so the sum selects the winner. W1, W2, W4 and
  W5 are judged on that arm. The rule is frozen here so the winner
  cannot be chosen post hoc. (If two arms tie on P+W to within
  1e-12, the one with the higher P at 0.50 wins; no tie is expected.)

## Frozen reference values (from results_projection_v0.12.0_data.json, results_projection_v0.9.0_data.json, results_projection_v0.8.0_data.json and results_projection_v0.4.0_data.json)

- Hybrid H at 0.50 (10-seed means): P = 0.652360996812894,
  W = 0.696979426496893, P+W = 1.349340423309787, eureka rate =
  236.76 per 100 ticks, chain mean = 14.199. Seed 7 at 0.50:
  P = 0.688795613864028, W = 0.564627828943480.
- Hybrid H cliff = 0.5501634; frozen ungated cliff = 0.478
  (v0.4.0–v0.12.0); frozen F cliff = 0.5488126.
- SLOW (w = 0.5) at 0.50: P = 0.729800056819049,
  W = 0.677380910728745, P+W = 1.407180967547794.
- SLOWER (w = 0.25) at 0.50: P = 0.809169278863171,
  W = 0.645454281312173, P+W = 1.454623560175344 — the best joint
  order the arc has measured at the main condition. SLOWER cliff
  = 0.700 (grid edge: P never crosses 0.60 within the grid).
- Arm F at 0.50 (10-seed means): P = 0.658876044991952,
  W = 0.622898353331061, eureka rate = 239.26 per 100 ticks.
  Ungated at 0.50: P = 0.583620890947024, W = 0.761807902887746,
  P+W = 1.345428793834770, eureka rate = 203.22 per 100 ticks.
- The w curve is still rising at w = 0.25 on P and the sum at
  0.50 (H 1.349, SLOW 1.407, SLOWER 1.455), but NOT everywhere:
  at 0.20 SLOW's sum (1.655) beats SLOWER's (1.618). The optimum
  w is heat-dependent; the tuning is judged against sigma_w, not
  at the main condition alone.

## Claims (frozen bars)

- **W1 — the best-w hybrid beats ungated on P at sigma_w 0.50.**
  P[best-w, 0.50] − P[ungated, 0.50] >= +0.05. Reasoning: the P
  gain lives in the uniform base plus the lock, both of which
  slowing strengthens monotonically as w falls (lock gap at 0.50:
  H +0.066, SLOW +0.147, SLOWER +0.230) — so the best-w arm
  should keep SLOW's +0.146 or most of it. The bar is +0.05, the
  same decisive bar as Q1/S1/U1/V1, because the expected gain is
  the same effect, tuned.
- **W2 — the best-w hybrid beats ungated on P+W at sigma_w 0.50.**
  (P+W)[best-w, 0.50] − (P+W)[ungated, 0.50] >= +0.03. Reasoning:
  this is the sum fix V2 passed — the tuning must hold it. SLOW
  passed it by +0.062 and SLOWER by +0.109; the best-w arm must
  keep at least +0.03 of joint order over ungated.
- **W3 — the best-w hybrid's P+W at sigma_w 0.50 exceeds frozen
  SLOWER's 1.454623560175344 by >= +0.03.** Reasoning: tuning
  must beat the coarse pick — the finer sweep exists to find a
  better w than 0.25, and the bar asks it to be better by at
  least the frozen sum bar (+0.03). If the best w is 0.25 itself,
  W3 fails by construction (gap 0.000) and the coarse pick stands.
- **W4 — the best-w hybrid's P at sigma_w 0.50 >= 0.65.**
  P[best-w, 0.50] >= 0.65. Reasoning: hold the band Q3 opened (F
  0.659, H 0.652, SLOW 0.730, SLOWER 0.809) — the tuned w must not
  lose the band while chasing the sum.
- **W5 — the cliff moves right with the best-w hybrid.**
  Cliff[best-w] − 0.478 >= +0.05 (frozen ungated cliff).
  Reasoning: the cliff is the band's edge; SLOW moved it +0.163
  and SLOWER +0.222 (edge), and the tuned w must keep at least
  +0.05 of that move. If the best-w arm's P never crosses 0.60
  within the grid, the edge rule returns 0.70 — conservative, as
  in v0.12.0.
- **W6 — mechanism falsifier: the optimum w at 0.50 is INTERIOR.**
  (P+W)[best-w, 0.50] − (P+W)[w = 0.10, 0.50] >= +0.02 AND
  (P+W)[best-w, 0.50] − (P+W)[w = 0.75, 0.50] >= +0.02.
  Reasoning: if the sum keeps rising as w falls, the smallest w
  wins everywhere and there is no interior optimum — the tuning
  must go slower still, and the "optimum" is a boundary artifact.
  An interior optimum means the sum turns: too slow costs more W
  than it buys P (the W loss against ungated at low heat grows
  with slowing: SLOWER −0.177 at 0.20 vs SLOW −0.103), and too
  fast leaves the lock gain on the table. If the best-w arm IS
  w = 0.10, the first inequality is 0.000 and W6 fails; if it is
  w = 0.75, the second is 0.000 and W6 fails. Either failure is
  informative: it says which side the curve is still rising on.

## Decision rule (frozen)

- If W3 passes, the tuned w is the new best — the arc moves to
  COMBINING the tuned w with the steepest boost shape (H3 cubic
  boosts at the tuned w), named in the results and NOT built here.
- If W3 fails but W2 passes, w = 0.25 was already near-optimal
  and the arc moves to the combination anyway — the combination is
  the next candidate either way. What would change that: if W6
  fails with the smallest w winning everywhere (the sum still
  rising at w = 0.10), the arc must first extend the sweep below
  0.10 before combining, because the tuned w is not yet found;
  if W6 fails with w = 0.75 winning, the tuning says slower is
  worse at the main condition and the combination should use the
  coarsest w that still holds the sum.
- If W2 fails, the sum fix does not survive tuning — report that;
  the drive-dominance reading is wrong in the direction that
  matters, and the next candidate is a DIFFERENT WORLD (a world
  whose native pattern chi is itself structured), named in the
  results and NOT built here.

## Limits (restated for this version)

The world-step factor is a toy time-scale — how fast the world's own
dynamics run relative to the drive and to the source — not a physical
time dilation, not a claim about real time, and not a claim that any
real world can be slowed. The hybrid, the lock, A, eureka, chain and
world keep the meanings frozen in v0.1.0–v0.12.0. Classical toy only;
no claim about real minds, brains, or living organisms. A FAIL is a
result about the toy.
