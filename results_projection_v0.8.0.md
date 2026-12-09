# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Results — Direct phase-locked broadcast: projection-holographic-world, v0.8.0

Measured 2026-12-08 (~19:40 EST). Run time ~1m41 s, exit 0. Tests 63/63
pass on Python 3.12 and 3.11. All ten regression gates passed first
time: the source BOTH mean var ratio reproduces the frozen v0.2.0 value
0.9158506620072608, gamma 0 cascade off reproduces the frozen v0.1.0
empathy P/W for seed 7 (P = 0.730825, W = 0.841957), gamma 0 cascade ON
spooky OFF reproduces the frozen v0.2.0 empathy P/W for seed 7
(P = 0.742710, W = 0.828242), gate forced ON reproduces the frozen
v0.3.0 spooky empathy P/W for seed 7 (P = 0.753815, W = 0.820593),
each gated arm forced ON with scale 1.0 (A, B, C, P, Q) reproduces the
same frozen v0.3.0 values, each modulation variant with its weight
frozen to a constant 1.0 reproduces the same frozen v0.3.0 values
(gate 9), the feed-forward arm F (blind) with cascade/spooky OFF
reproduces the frozen v0.1.0 blind values (gate 10, NEW: seed 7
P = 0.827434 / W = 0.820491 and the 10-seed mean P = 0.779558 /
W = 0.882587), arm V reproduces the frozen v0.4.0 gated seed-7 P/W at
0.50 (P = 0.563402, W = 0.614590), the pooled-threshold run reproduces
the frozen v0.5.0 Arm B values (10-seed mean P = 0.522016 /
W = 0.717419 and seed-7 P = 0.605443 / W = 0.650172 at 0.50), and the
ungated arm reproduces the frozen v0.4.0 ungated values (seed 7 at
0.20; 10-seed mean P 0.583621 / W 0.761808 at 0.50). 252 runs. Targets
D* from the frozen v0.1.0 Phase 1 reference (never re-measured).

**Score: 3/6 claims PASS. The first decisive win since v0.3.0 — and
the win is bought with W. The decision rule fires in the PASS
direction: the feed-forward is the answer, and the gates/weights were
the problem all along.**

## Main condition (source sigma 0.20, spooky+blend, cascades ON, drive A = 0.02, gamma 0, 10-seed means)

| sigma_w | mode | P | W | P+W | L | D_src | chain mean | rate/100t |
|---|---|---|---|---|---|---|---|---|
| 0.20 | U | 0.740 | 0.862 | 1.601 | 0.722 | 0.9394 | 4.466 | 98.12 |
| 0.20 | F | 0.835 | 0.839 | 1.674 | 0.803 | 0.9394 | 6.304 | 158.66 |
| 0.40 | U | 0.652 | 0.812 | 1.464 | 0.628 | 0.9394 | 7.344 | 175.96 |
| 0.40 | F | 0.756 | 0.742 | 1.498 | 0.725 | 0.9394 | 9.577 | 224.32 |
| 0.45 | U | 0.621 | 0.791 | 1.412 | 0.596 | 0.9394 | 9.943 | 191.44 |
| 0.45 | F | 0.705 | 0.683 | 1.388 | 0.671 | 0.9394 | 11.713 | 230.34 |
| 0.50 | U | 0.584 | 0.762 | 1.345 | 0.559 | 0.9394 | 10.952 | 203.22 |
| 0.50 | F | 0.659 | 0.623 | 1.282 | 0.636 | 0.9394 | 13.367 | 239.26 |
| 0.55 | U | 0.530 | 0.721 | 1.251 | 0.506 | 0.9394 | 12.033 | 208.74 |
| 0.55 | F | 0.599 | 0.571 | 1.169 | 0.578 | 0.9394 | 15.310 | 245.74 |
| 0.60 | U | 0.403 | 0.593 | 0.995 | 0.381 | 0.9394 | 11.682 | 197.82 |
| 0.60 | F | 0.508 | 0.512 | 1.020 | 0.481 | 0.9394 | 15.708 | 240.86 |
| 0.65 | U | 0.355 | 0.463 | 0.818 | 0.334 | 0.9394 | 12.807 | 209.06 |
| 0.65 | F | 0.410 | 0.413 | 0.823 | 0.389 | 0.9394 | 14.868 | 229.70 |
| 0.70 | U | 0.327 | 0.390 | 0.717 | 0.310 | 0.9394 | 12.302 | 220.18 |
| 0.70 | F | 0.326 | 0.320 | 0.645 | 0.313 | 0.9394 | 13.678 | 224.86 |

Modes: U ungated (empathy allocation, drive weighted by the world's
local disorder); F phase-locked broadcast (blind allocation, uniform
drive A toward the source's live phase theta_j at every site). L =
source–world phase lock, mean cos(theta_j − phi_j) over the measure
window. D_src is 0.9394 in every cell: no arm touches the source.

## Claims

- **Q1 — PASS.** Arm F minus ungated on P at sigma_w 0.50: 0.659 −
  0.584 = +0.075 unrounded (+0.0752552, bar >= +0.05). The
  feed-forward beats the time average by half again the bar. Per-seed
  P at 0.50: F 0.703, 0.623, 0.654, 0.671, 0.580, 0.758, 0.698, 0.702,
  0.723, 0.476 (8/10 >= 0.60, against ungated 5/10: 0.635, 0.495,
  0.516, 0.551, 0.501, 0.725, 0.617, 0.608, 0.664, 0.525). Per-seed
  F − U on P at 0.50: +0.068, +0.128, +0.138, +0.120, +0.079, +0.034,
  +0.081, +0.094, +0.059, −0.049 — 9/10 seeds positive; only seed 31
  loses. See Reading: seed 31 is also the only seed whose lock
  worsens.
- **Q2 — FAIL.** Arm F minus ungated on P+W at sigma_w 0.50: 1.282 −
  1.345 = −0.064 unrounded (−0.0636544, bar >= +0.03). The win IS
  bought with W: W falls 0.762 → 0.623 (−0.139) at 0.50, more than
  the P gain (+0.075). The W gap is negative at every sigma_w
  (−0.023 at 0.20, −0.070 at 0.40, −0.108 at 0.45, −0.139 at 0.50,
  −0.150 at 0.55, −0.081 at 0.60, −0.050 at 0.65, −0.070 at 0.70),
  deepest at 0.55. The P+W gap is positive only at low heat (+0.072
  at 0.20, +0.033 at 0.40) and at 0.60 (+0.025) and 0.65 (+0.005),
  negative everywhere else (−0.024 at 0.45, −0.064 at 0.50, −0.082
  at 0.55, −0.071 at 0.70). The uniform drive drags the world off
  chi harder than the empathy drive does, at every heat.
- **Q3 — PASS.** Arm F's P at sigma_w 0.50 = 0.659 unrounded
  (0.6588760, bar >= 0.65). The band is broken: no arm in the
  gated/weighted series ever saw P above 0.584 at 0.50, and F sits
  0.075 above that ceiling. The margin over the bar is +0.009 —
  narrow, but the bar was an absolute band, not a comparison, and
  8/10 seeds clear 0.60.
- **Q4 — PASS.** Cliff (P crosses 0.60 downward, interpolated):
  ungated 0.4781197 (bracket 0.45–0.50), Arm F 0.5488126 (bracket
  0.50–0.55). Difference F − U = +0.071 unrounded (+0.0706929, bar
  >= +0.05). The re-measured ungated cliff (0.478) matches the
  frozen v0.4.0–v0.7.0 value exactly. The cliff moves right by more
  than one fine-grid step — the first rightward cliff move in the
  arc (v0.4.0 −0.078, v0.5.0 −0.051, v0.6.0 −0.016, v0.7.0 −0.000).
- **Q5 — FAIL, in the direction the prereg predicted as most likely.**
  Arm F's gain over ungated on P at 0.50 minus that at 0.20: +0.075
  − (+0.095) = −0.020 unrounded (−0.0200970, bar >= +0.05). The
  advantage is LARGER at low heat (+0.095 at 0.20) than at the cliff
  (+0.075 at 0.50). The P gap per sigma_w: +0.095, +0.104, +0.084,
  +0.075, +0.069, +0.106, +0.056, −0.001 (0.20 → 0.70) — roughly
  flat at +0.07–0.10 until 0.65, then it vanishes at 0.70 (0.326 vs
  0.327). This CONFIRMS the v0.1.0 C4 reading under spooky cascades:
  the uniform drive is a low-heat tool — cheap P sits on ordered
  sites, and empathy's disorder-spending pays as heat rises. The
  feed-forward's advantage is heat-independent until the melt, not
  a cliff effect.
- **Q6 — FAIL, by 0.023.** The lock L with Arm F minus ungated at
  sigma_w 0.50: 0.636 − 0.559 = +0.077 unrounded (+0.0774446, bar
  >= +0.10). The lock is real — F locks tighter at every sigma_w
  (gap +0.081 at 0.20, +0.096 at 0.40, +0.075 at 0.45, +0.077 at
  0.50, +0.072 at 0.55, +0.100 at 0.60, +0.055 at 0.65, +0.003 at
  0.70) — but the bar is not met at 0.50. The bar is NOT moved: a
  fail by 0.023 is a fail. Note the gap touches +0.100 at 0.60
  (unrounded +0.0999779 — still below 0.10 to the fourth decimal)
  and collapses to +0.003 at 0.70, where the world is too noisy to
  lock onto anything. Per-seed L at 0.50: F 0.660, 0.578, 0.620,
  0.620, 0.639, 0.797, 0.731, 0.672, 0.687, 0.360 (ungated 0.590,
  0.467, 0.449, 0.494, 0.569, 0.704, 0.683, 0.588, 0.637, 0.408).

## Reading: why the feed-forward wins on P and loses on P+W, measured

**The site allocation was the binding constraint, not the time
allocation (Q1, Q3, Q4).** Seven designs redistributed the drive over
time — five gates and two continuous weights — and all lost to the
time average, the best of them by −0.013. F redistributes nothing
over time: it redistributes over SITES, uniformly, and P jumps
+0.075 at 0.50, breaks the 0.65 band, and moves the cliff right by
+0.071. The empathy shape was the cost all along: it starves the
ordered sites, where cheap P sits, to spend budget on far/disordered
sites. Under spooky cascades the cost is larger than v0.1.0's
cascade-free C4 suggested — at 0.20 the F advantage is +0.095 on P,
against the v0.1.0 blind-vs-empathy P gap of +0.076 (0.780 vs 0.704
means) — because a eureka's neighbour boost under empathy can land
on a near-zero-weight site, while under F every boost lands at full
amplitude.

**The lock IS the mechanism, per seed (Q6, Q1).** The mean lock gap
(+0.077) missed its +0.10 bar, but the per-seed lock gap and the
per-seed P gain move together: Pearson r = 0.8910 between ΔL and ΔP
across the 10 seeds at 0.50. Per-seed ΔL: +0.070, +0.111, +0.171,
+0.126, +0.071, +0.093, +0.048, +0.083, +0.050, −0.048; per-seed ΔP:
+0.068, +0.128, +0.138, +0.120, +0.079, +0.034, +0.081, +0.094,
+0.059, −0.049. Seed 31 is the only seed where F locks WORSE (−0.048)
and the only seed where F's P is worse (−0.049). The prereg's
reading of Q6 ("if Q6 passes but Q1 fails, the lock is real and
useless") is inverted here: Q6 fails its bar but Q1 passes, and the
per-seed correlation says the lock is real AND useful — the bar was
simply set 0.023 too high for the mean gap. The bar stays failed;
the mechanism reading is that the lock carries the P gain, seed by
seed.

**The win is bought with W, and the cascades are where the price is
paid (Q2).** F's eureka rate is far higher than U's at every sigma_w
(158.66 vs 98.12 at 0.20, +62%; 239.26 vs 203.22 at 0.50, +18%;
240.86 vs 197.82 at 0.60), and its chains run longer (6.304 vs 4.466
at 0.20; 13.367 vs 10.952 at 0.50; 15.708 vs 11.682 at 0.60). The
uniform drive pushes more sites over the 0.9 eureka threshold, so
more cascade boosts fire, each landing at full amplitude — a
feedback that pulls the world further off chi. The W gap is deepest
exactly where the chain gap is widest in relative terms (0.55:
chains 15.310 vs 12.033, W −0.150). The empathy shape was not only
starving cheap P — it was also throttling the cascade feedback. F
removes the throttle on both. D_src is 0.9394 in every cell, F and U
alike: no arm touches the source, exactly as designed.

**The advantage dies at the melt (Q5).** At 0.70 the P gap is −0.001
(0.326 vs 0.327) and the lock gap +0.003 — the world is too noisy
to lock onto the source's phases at all, in either arm. The
feed-forward extends the band (cliff 0.478 → 0.549) but does not
move the melt: past the cliff the world still collapses, and F's
extra drive only costs W (−0.070 at 0.70). The win-win box that
v0.3.0's H3 showed breaking between 0.40 and 0.70 now breaks
between 0.55 (F P 0.599, W 0.571) and 0.60 (F P 0.508, W 0.512) —
narrower, and on the W side first, as before.

## Decision rule: the feed-forward is the answer — with a W bill to pay

Q1 passed, so the prereg's decision rule fires in the PASS direction:
**the feed-forward is the answer and the gates/weights were the
problem all along.** The binding constraint was the SITE allocation
(empathy spending), not the TIME allocation (gates/weights). The
scoreboard across versions is now v0.1.0 5/7, v0.2.0 2/6, v0.3.0
5/6, v0.4.0 2/6, v0.5.0 1/6, v0.6.0 1/6, v0.7.0 0/6, v0.8.0 3/6 —
the first score above 1/6 since v0.3.0, and the first time any arm
has beaten ungated on the decisive P claim since v0.3.0's spooky
win (which was a relative win against local, not against ungated).

But Q2 failed, so the win is not clean: F buys +0.075 P with −0.139
W at 0.50. The arc's next question is therefore not a stronger
feed-forward (a larger uniform drive would cost MORE W — the
prereg's first option is now disfavoured by the measurement) but
whether the P win can be kept while paying less W. The leading next
candidate, named here and NOT built here: **feed-forward with the
empathy shape restored on the cascade boosts only** — the base drive
stays uniform (which is where the P gain lives), but a eureka's
neighbour/antipode boost is weighted by the target site's disorder,
so the cascade feedback that drags W down is throttled where the
world is already ordered (the prereg's second option, now the
sharpest because the measurement located the W cost in the
cascades). The second candidate: **a smaller uniform drive** (A
below 0.02) — the W cost scales with drive, and the P gain has
+0.025 of margin above the +0.05 bar, so a reduced A might keep Q1
while fixing Q2. Whether the W cost lives in the boosts or in the
base drive is the v0.9.0 question; it is not built here.

## What it means for the arc

- Projection works (v0.1.0), love works (C6), spooky extends the band
  relatively (H1), chains peak at intermediate heat (H6) — and now
  the feed-forward works on P (Q1), breaks the band (Q3) and moves
  the cliff right (Q4). C5 stands, for a fifth and different reason:
  in this toy, no redistribution of the drive over time beats
  broadcasting the average — but redistributing it over SITES, from
  disorder-weighted to uniform, does. The world integrates the drive
  over times longer than a clear spell, and a +3.3% clearer source
  cannot pay for any concentration of the drive — but it does not
  need to: the source's live phases, broadcast uniformly, carry the
  pattern better than the empathy-weighted average does.
- The lock L is a real mechanism, not a label: per-seed ΔL and ΔP
  correlate at r = 0.89, and the only seed where the lock worsens is
  the only seed where P worsens. The mean lock gap missed its bar
  (+0.077 vs +0.10) — the bar stays failed — but the per-seed
  evidence says the lock carries the gain.
- The open bill is W: the uniform drive costs the world −0.139 at
  0.50 and the joint order falls. Until the W cost is separated
  from the P gain, the feed-forward is a P win, not a P+W win.

## Limits (restated)

Classical toy only. D, P, W are geometric overlaps, not consciousness or
experience. "Quantum projection" is a metaphor for a classical drive from
one ring to another. "Intention", "empathy", "love" are named toy
parameters (a target pattern, a state-dependent coupling, a blending
rule), not measured human qualities. "Gravity" is a coupling term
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
the world "listens" to anything. The lock L is mean cos(theta_j −
phi_j) over the measure window — a geometric phase relation between
two rings, not a measurement of any mind following anything. A eureka
is a threshold crossing (local cos >= 0.9), not a discovery; a chain
is threshold crossings linked within 20 ticks through ring neighbours,
not a chain of insights. "World" is a second ring of oscillators, not
a place. No claim about real minds, brains, or living organisms. A
FAIL is a result about the toy.
