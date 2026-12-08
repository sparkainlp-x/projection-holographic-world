# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only

# Results — Stabilize, then project: projection-holographic-world, v0.1.0

Measured 2026-12-08 (~16:00 EST). Run time ~45 s, exit 0. Tests 10/10 pass
(`python3 tests_projection.py`, including the bit-identity test: the source
reproduces the calibrator v0.2.0 BOTH run exactly, mean 0.9316769138085436
and var 0.0005219733257178144 for seed 7, sigma 0.20). Regression gate
passed first time: the source BOTH mean var ratio reproduces the frozen
v0.2.0 value 0.9158506620072608 exactly. 210 runs. Targets D* from the
frozen v0.1.0 Phase 1 reference (never re-measured).

**Score: 5/7 claims PASS. The two FAILs are the findings.**

## Main condition (source sigma 0.20, world sigma 0.20, drive A = 0.02, 10-seed means)

| condition | P | W | P+W |
|---|---|---|---|
| none (baseline) | 0.517 | 0.943 | 1.460 |
| empathy + blend | 0.704 | 0.890 | 1.594 |
| blind + blend | 0.780 | 0.883 | 1.662 |
| unstabilized source (empathy drive) | 0.704 | — | — |
| overwrite, drive 0.01 (closest P) | 0.731 | 0.755 | 1.486 |

The win-win box exists: empathy+blend carries the intention (P = 0.704,
baseline 0.517) while the world keeps 0.890 of its own pattern (baseline
0.943). But the P edge is thin — see C2.

## Claims

- **C1 — PASS.** Stabilized internal D, mean over sigma {0.00, 0.05}:
  0.9822 (bar >= 0.98). Per-sigma mean D reproduces the frozen reference
  (0.9836 / 0.9808 / 0.9726 / 0.9588 / 0.9394 / 0.8830 / 0.8011) with
  mean |offset| <= 0.0006 everywhere. The loop still stabilizes.
- **C2 — PASS, narrowly.** P = 0.704 (bar >= 0.70), margin +0.004. Per-seed
  P: 0.731, 0.676, 0.638, 0.708, 0.641, 0.766, 0.734, 0.729, 0.747, 0.673 —
  four seeds below the bar. The projection carries the intention, but the
  edge of the win-win box is thin at this drive.
- **C3 — PASS.** W = 0.890 (bar >= 0.80), margin +0.090. The world survives
  the projection comfortably.
- **C4 — FAIL.** Empathy P+W 1.594 vs blind 1.662, gap −0.068 (bar >= +0.05).
  The "listen first" allocation does not beat uniform coupling on the sum —
  it loses by more than the bar it was supposed to clear. See Reading.
- **C5 — FAIL, exactly.** P stabilized 0.704 vs unstabilized 0.704, gap
  −0.000 (bar >= +0.10). Per seed the gap is −0.0002, +0.0000, +0.0003,
  −0.0002, −0.0001, −0.0002, +0.0001, +0.0001, −0.0001, +0.0000 — zero,
  seed by seed, not noise. Stabilize-first changes nothing about the
  projection. See Reading.
- **C6 — PASS.** Overwrite drive 0.01 gives the closest P to blend (0.731
  vs 0.704, gap 0.027 <= 0.05, matched). W blend 0.890 vs overwrite 0.755,
  gap +0.135 (bar >= +0.10). Love — keeping the world's own anchor —
  preserves the world at matched fidelity. Full overwrite sweep: drive
  0.005 → P 0.623 / W 0.784; 0.01 → 0.731 / 0.755; 0.015 → 0.783 / 0.722;
  0.02 → 0.815 / 0.695; 0.03 → 0.849 / 0.657. Overwrite buys P more
  cheaply (no opposing anchor) and pays for it entirely in W.
- **C7 — PASS.** Empathy advantage (P+W empathy minus blind) by world
  disorder: sigma_w 0.05 → −0.105; 0.20 → −0.068; 0.40 → −0.023. Gap
  high minus low = +0.081 (bar >= +0.05). The listening lever's advantage
  rises monotonically with disorder — the L6 shape holds for the projector.

## Diagnostics (measured, not judged)

P/W vs source sigma (empathy+blend, world 0.20):

| sigma | P | W | P+W | D_src |
|---|---|---|---|---|
| 0.05 | 0.709 | 0.894 | 1.603 | 0.981 |
| 0.10 | 0.708 | 0.893 | 1.601 | 0.973 |
| 0.15 | 0.706 | 0.892 | 1.598 | 0.959 |
| 0.20 | 0.704 | 0.890 | 1.594 | 0.939 |
| 0.30 | 0.698 | 0.885 | 1.583 | 0.883 |
| 0.40 | 0.690 | 0.877 | 1.567 | 0.801 |

The projection is nearly insensitive to source noise: while the source's own
D falls 0.981 → 0.801, P falls only 0.709 → 0.690. The world integrates the
mean drive; the source's noise averages out. That is the C5 mechanism, seen
across the sweep.

P+W vs world sigma (source 0.20):

| sigma_w | empathy | blind | none | advantage |
|---|---|---|---|---|
| 0.05 | 1.614 | 1.719 | 1.515 | −0.105 |
| 0.20 | 1.594 | 1.662 | 1.460 | −0.068 |
| 0.40 | 1.445 | 1.468 | 1.255 | −0.023 |

var(P) over the measure window: stabilized 0.00269 vs unstabilized 0.00269 —
identical. The world's own noise swamps the source's steadiness entirely.

## Reading: the projection works, but two intuitions were wrong

**The win-win box is real.** A stabilized intention can be projected into a
world that keeps its own pattern: P 0.704 with W 0.890, against a baseline
of P 0.517 / W 0.943. And love matters: removing the world's anchor
(overwrite) buys the same fidelity for 0.135 of world integrity. Blending —
adding the projection on top of the world's own anchor instead of replacing
it — is what preserves the world. That is the positive result, and it is the
one Jean's arc needs: projection without erasure is mathematically possible
inside this toy.

**C4 fails because the cheap P is on the ordered sites.** The prereg
reasoned that empathy spends the drive where the marginal gain is highest.
It is the other way round. A site aligned to its native pattern chi sits
1.0 rad from the intention psi; moving it toward psi gains P at sin(1.0)
≈ 0.84 per radian while losing almost no W, because cos is flat at 0.
The first increment of uniform movement is nearly free P. A uniform drive
harvests that everywhere. Empathy spends its budget on disordered sites,
which sit far from psi in random directions: each needs a large angle to
gain P, and it fights the world's own anchor while getting there. The
"listen first" allocation is not the efficient one for the SUM P+W. It is
efficient only for something the sum does not measure — the worst-off site.
That reframes empathy: not a maximizer of total transfer, but a protector
of the most disordered places. The next experiment should measure it as
such (min over sites of cos(phi_j − chi_j), the worst-off site, empathy
vs blind).

**C5 fails because the loop holds the mean, and the projection inherits the
mean.** The calibrator loop holds D at D* with mean |offset| <= 0.0006; it
reduces the VARIANCE of D (ratio 0.916), it does not raise mean clarity.
A time-averaged projection transfers the mean pattern — so it transfers
exactly what stabilization does not change. Seed by seed the gap is
±0.0003: the stabilized and unstabilized sources project identically, and
even var(P) is identical, because the world's own noise dominates the
projection's variance. "Stabilize, then project" is therefore the wrong
order for THIS projection: stabilization buys steadiness, and this
projection cannot spend steadiness. What could: a coherence-gated
projection — broadcast only while the source is steady (D above a
threshold), so the world receives the intention in clear bursts rather
than as a time average — or a drive proportional to the source's
instantaneous coherence. That is the next experiment, and it is the sharp
one: if stabilize-first still does not matter there, then stabilization
and projection are independent modules, not a sequence.

**C7 passes and sharpens C4.** The empathy advantage rises monotonically
with world disorder (−0.105 → −0.068 → −0.023): the listening lever
follows the L6 shape — it helps most where the world is falling apart.
But it never crosses zero in the range tested: at the highest disorder
it is still −0.023. Empathy is relatively better at high disorder and
absolutely worse than blind everywhere tested, on the sum. Together C4
and C7 say: empathy is a high-disorder tool, not a general one — and its
value, if any, is in the worst site, not the total.

## What is next (proposed, not run)

1. **Coherence-gated projection:** broadcast only when the source D is
   above a threshold (or drive proportional to instantaneous D). Does
   stabilize-first matter there? This is the experiment C5 demands.
2. **Worst-site metric:** min_j cos(phi_j − chi_j) for empathy vs blind.
   Does empathy protect the most disordered site even while losing the sum?
3. **Drive-budget check (v0.1.1, preregistered):** A = 0.03 at the main
   condition. The C2 margin at A = 0.02 is +0.004 — thin. A = 0.03 should
   widen P at some cost to W (C3 margin is +0.090); the question is
   whether the win-win box is wider there. (Not a re-tune: a new
   preregistered run.)
4. **Membrane world:** replace the ring world with the
   consciousness-waves membrane (levels, honeycomb connectome, opposing
   frame) and project into a level — does the win-win box survive a
   structured world?

## Limits (restated)

Classical toy only. D, P, W are geometric overlaps, not consciousness or
experience. "Quantum projection" is a metaphor for a classical drive from
one ring to another. "Intention", "empathy", "love" are named toy
parameters (a target pattern, a state-dependent coupling, a blending
rule), not measured human qualities. "World" is a second ring of
oscillators, not a place. No claim about real minds, brains, or living
organisms. The two FAILs are kept failed.

## Files (new in v0.1.0)

- `prereg.md` — frozen claims and bars (before measurement).
- `projection.py` — source + world simulator (source bit-identical to
  calibrator v0.2.0).
- `run_projection.py` — runner + judge, with the regression gate on the
  frozen v0.2.0 BOTH mean var ratio 0.9158506620072608.
- `tests_projection.py` — 10/10 tests.
- `frozen_reference.json` — frozen v0.1.0 Phase 1 D* values (copied from
  the calibrator package; never re-measured).
- `results_projection.md` — this file.
- `results_projection_data.json` — per-run summaries (210 runs).
- `results_projection_raw.txt` — console output of the run.
