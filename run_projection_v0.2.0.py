# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Run the gravity / love synergy / eureka cascade experiment, v0.2.0
(see prereg_v0.2.0.md). Extends v0.1.0; v0.1.0's prereg, results and
run script are untouched.

Gravity: world->source pull gamma * sin(phi - theta) during the
projection window. Cascade: eureka events (local cos >= 0.9, upward
crossing) boost neighbours' drive x1.5 for 20 ticks. Synergy S is the
2x2 interaction of gravity x love on P+W.

Main condition: source sigma 0.20, world sigma_w 0.20, drive A = 0.02.
Regression gates (run aborts before judging if either fails):
  1. source BOTH mean var ratio == frozen v0.2.0 calibrator value
     0.9158506620072608 within 1e-9 (gamma 0, cascade off).
  2. gamma 0, cascade off reproduces frozen v0.1.0 empathy P/W for
     seed 7 at the main condition within 1e-12.
Judges G1-G6. Stdlib only.

Usage: python3 run_projection_v0.2.0.py (writes
results_projection_v0.2.0_data.json; redirect stdout to
results_projection_v0.2.0_raw.txt)
"""
import json
import sys

from projection import (DRIVE_A, GAMMA_GRID, load_reference,
                        run_projection, synergy)

SEEDS = (7, 21, 42, 3, 11, 13, 17, 23, 29, 31)
SIGMAS = (0.00, 0.05, 0.10, 0.15, 0.20, 0.30, 0.40)
SIGMAS_POS = tuple(s for s in SIGMAS if s > 0.0)
MAIN_SRC = 0.20
MAIN_WORLD = 0.20
FROZEN_RATIO_BOTH = 0.9158506620072608
FROZEN_P7 = 0.7308253922269918  # v0.1.0 empathy, seed 7, main condition
FROZEN_W7 = 0.841957478658132


def mean(xs):
    return sum(xs) / len(xs)


def main():
    ref = load_reference()
    print(f"Reference loaded: {len(ref)} frozen D* values (v0.1.0 Phase 1).")
    data = {}

    def store(cond, seed, s_src, s_w, r, gamma=0.0, cascade=False,
              drive=None):
        key = f"{cond}|{seed}|{s_src}|{s_w}|g{gamma}|c{int(cascade)}"
        if drive is not None:
            key += f"|{drive}"
        data[key] = {"P": r["P"], "W": r["W"], "P+W": r["P+W"],
                     "varP": r["varP"], "varW": r["varW"],
                     "d_src_mean": r["d_src_mean"],
                     "d_src_var": r["d_src_var"],
                     "offset": r["offset"],
                     "cascade_mean": r["cascade_mean"],
                     "cascade_n": r["cascade_n"]}

    def get(cond, s_src, s_w, field, gamma=0.0, cascade=False, drive=None):
        vals = []
        for seed in SEEDS:
            key = f"{cond}|{seed}|{s_src}|{s_w}|g{gamma}|c{int(cascade)}"
            if drive is not None:
                key += f"|{drive}"
            vals.append(data[key][field])
        return mean(vals)

    # --- Phase 0: regression gates (gamma 0, cascade off = v0.1.0). ---
    for seed in SEEDS:
        for s_src in SIGMAS:
            r = run_projection(seed, s_src, MAIN_WORLD, "empathy")
            store("empathy", seed, s_src, MAIN_WORLD, r)
    ratios = []
    for s in SIGMAS_POS:
        vb = mean([data[f"empathy|{seed}|{s}|{MAIN_WORLD}|g0.0|c0"]
                   ["d_src_var"] for seed in SEEDS])
        vo = mean([ref[f"{seed}|{s}"]["var"] for seed in SEEDS])
        ratios.append(vb / vo)
    mean_ratio = mean(ratios)
    if abs(mean_ratio - FROZEN_RATIO_BOTH) > 1e-9:
        print(f"REGRESSION GATE 1 FAILED: source BOTH ratio {mean_ratio:.6f}"
              f" != frozen v0.2.0 {FROZEN_RATIO_BOTH}. Aborting before"
              " judging.", file=sys.stderr)
        sys.exit(1)
    print(f"Regression gate 1 OK: source BOTH ratio {mean_ratio:.4f} =="
          f" frozen v0.2.0 {FROZEN_RATIO_BOTH}.")
    p7 = data[f"empathy|7|{MAIN_SRC}|{MAIN_WORLD}|g0.0|c0"]["P"]
    w7 = data[f"empathy|7|{MAIN_SRC}|{MAIN_WORLD}|g0.0|c0"]["W"]
    if abs(p7 - FROZEN_P7) > 1e-12 or abs(w7 - FROZEN_W7) > 1e-12:
        print(f"REGRESSION GATE 2 FAILED: gamma 0, cascade off gives"
              f" P={p7:.15f} W={w7:.15f}, frozen v0.1.0 P={FROZEN_P7:.15f}"
              f" W={FROZEN_W7:.15f}. Aborting before judging.",
              file=sys.stderr)
        sys.exit(1)
    print(f"Regression gate 2 OK: gamma 0, cascade off reproduces frozen"
          f" v0.1.0 (seed 7 P={p7:.6f} W={w7:.6f}).")

    # --- Phase 1: gravity grid, love=1 (empathy+blend), cascade ON. ---
    for gamma in GAMMA_GRID:
        for seed in SEEDS:
            r = run_projection(seed, MAIN_SRC, MAIN_WORLD, "empathy",
                               gamma=gamma, cascade=True)
            store("empathy", seed, MAIN_SRC, MAIN_WORLD, r,
                  gamma=gamma, cascade=True)
    pw_by_gamma = {g: get("empathy", MAIN_SRC, MAIN_WORLD, "P+W",
                          gamma=g, cascade=True) for g in GAMMA_GRID}
    # gamma*: argmax P+W over nonzero grid values; tie -> smallest gamma.
    gamma_star = min((g for g in GAMMA_GRID if g > 0.0),
                     key=lambda g: (-pw_by_gamma[g], g))
    print(f"\nOperating gamma* = {gamma_star} (max P+W under empathy+blend,"
          f" cascade ON).")

    # --- Phase 2: love=0 cells (overwrite, drive A) at every gamma. ---
    for gamma in GAMMA_GRID:
        for seed in SEEDS:
            r = run_projection(seed, MAIN_SRC, MAIN_WORLD, "overwrite",
                               a_overwrite=DRIVE_A, gamma=gamma,
                               cascade=True)
            store("overwrite", seed, MAIN_SRC, MAIN_WORLD, r,
                  gamma=gamma, cascade=True, drive=DRIVE_A)

    # --- Phase 3: disorder sweep for G6 (four factorial cells). ---
    for s_w in (0.05, 0.40):
        for gamma in (0.0, gamma_star):
            for seed in SEEDS:
                r = run_projection(seed, MAIN_SRC, s_w, "empathy",
                                   gamma=gamma, cascade=True)
                store("empathy", seed, MAIN_SRC, s_w, r,
                      gamma=gamma, cascade=True)
                r = run_projection(seed, MAIN_SRC, s_w, "overwrite",
                                   a_overwrite=DRIVE_A, gamma=gamma,
                                   cascade=True)
                store("overwrite", seed, MAIN_SRC, s_w, r,
                      gamma=gamma, cascade=True, drive=DRIVE_A)

    # --- Phase 4: G4 guardrail (D at low sigma, gamma*, cascade ON). ---
    for s_src in (0.00, 0.05):
        for seed in SEEDS:
            r = run_projection(seed, s_src, MAIN_WORLD, "empathy",
                               gamma=gamma_star, cascade=True)
            store("empathy", seed, s_src, MAIN_WORLD, r,
                  gamma=gamma_star, cascade=True)

    with open("results_projection_v0.2.0_data.json", "w") as f:
        json.dump(data, f, indent=1, sort_keys=True)
    print(f"Projection v0.2.0 run done: {len(data)} runs.")

    # --- Helpers for the factorial. ---
    def pw(cond, s_w, gamma):
        # Overwrite runs are stored with their drive budget in the key.
        drive = DRIVE_A if cond == "overwrite" else None
        return get(cond, MAIN_SRC, s_w, "P+W", gamma=gamma, cascade=True,
                   drive=drive)

    def synergy_at(s_w, gamma):
        return synergy(pw("empathy", s_w, gamma),
                       pw("overwrite", s_w, gamma),
                       pw("empathy", s_w, 0.0),
                       pw("overwrite", s_w, 0.0))

    def cascade_mean(cond, s_w, gamma):
        # Mean over seeds that had at least one seed event; None if none did.
        vals = []
        for seed in SEEDS:
            key = (f"{cond}|{seed}|{MAIN_SRC}|{s_w}|g{gamma}|c1")
            v = data[key]["cascade_mean"]
            if v is not None:
                vals.append(v)
        return mean(vals) if vals else None

    def cascade_n_total(cond, s_w, gamma):
        return sum(data[f"{cond}|{seed}|{MAIN_SRC}|{s_w}|g{gamma}|c1"]
                   ["cascade_n"] for seed in SEEDS)

    # --- G1: gravity raises P+W at fixed love. ---
    pw_love_g0 = pw("empathy", MAIN_WORLD, 0.0)
    pw_love_gs = pw("empathy", MAIN_WORLD, gamma_star)
    g1 = pw_love_gs - pw_love_g0 >= 0.03
    # --- G2: synergy S at gamma*. ---
    s_star = synergy_at(MAIN_WORLD, gamma_star)
    g2 = s_star >= 0.03
    # --- G3: cascades propagate at gamma*. ---
    casc_star = cascade_mean("empathy", MAIN_WORLD, gamma_star)
    casc_n_star = cascade_n_total("empathy", MAIN_WORLD, gamma_star)
    g3 = casc_star is not None and casc_star >= 2.0
    # --- G4: source stays stabilized at gamma*. ---
    d_star = mean([get("empathy", s, MAIN_WORLD, "d_src_mean",
                       gamma=gamma_star, cascade=True)
                   for s in (0.00, 0.05)])
    g4 = d_star >= 0.98
    # --- G5: cascade factor grows with gravity. ---
    casc_0 = cascade_mean("empathy", MAIN_WORLD, 0.0)
    casc_hi = cascade_mean("empathy", MAIN_WORLD, 0.02)
    g5 = (casc_0 is not None and casc_hi is not None
          and casc_hi - casc_0 >= 0.5)
    # --- G6: synergy largest at high disorder. ---
    s_low = synergy_at(0.05, gamma_star)
    s_high = synergy_at(0.40, gamma_star)
    g6 = s_high - s_low >= 0.03

    print("\nP/W/P+W per gamma (empathy+blend, cascade ON, main condition):")
    print("gamma | P | W | P+W | D_src | cascade mean | cascade n")
    for g in GAMMA_GRID:
        cm = cascade_mean('empathy', MAIN_WORLD, g)
        cm_s = f"{cm:.3f}" if cm is not None else "none"
        print(f"{g:.3f} | {get('empathy', MAIN_SRC, MAIN_WORLD, 'P', gamma=g, cascade=True):.3f} | "
              f"{get('empathy', MAIN_SRC, MAIN_WORLD, 'W', gamma=g, cascade=True):.3f} | "
              f"{pw_by_gamma[g]:.3f} | "
              f"{get('empathy', MAIN_SRC, MAIN_WORLD, 'd_src_mean', gamma=g, cascade=True):.4f} | "
              f"{cm_s} | "
              f"{cascade_n_total('empathy', MAIN_WORLD, g)}")
    print("\nSynergy S per gamma (cascade ON, main condition):")
    for g in GAMMA_GRID:
        print(f"gamma {g:.3f}: S = {synergy_at(MAIN_WORLD, g):+.3f} "
              f"(love+grav {pw('empathy', MAIN_WORLD, g):.3f}, grav-only "
              f"{pw('overwrite', MAIN_WORLD, g):.3f}, love-only "
              f"{pw('empathy', MAIN_WORLD, 0.0):.3f}, neither "
              f"{pw('overwrite', MAIN_WORLD, 0.0):.3f})")
    print("\nSynergy S per world disorder (gamma*, cascade ON):")
    for s_w in (0.05, 0.20, 0.40):
        print(f"sigma_w {s_w:.2f}: S = {synergy_at(s_w, gamma_star):+.3f}")
    print("\nCascade mean size per gamma (empathy+blend, cascade ON):")
    for g in GAMMA_GRID:
        cm = cascade_mean('empathy', MAIN_WORLD, g)
        cm_s = f"{cm:.3f}" if cm is not None else "none"
        print(f"gamma {g:.3f}: {cm_s}"
              f" (n={cascade_n_total('empathy', MAIN_WORLD, g)})")
    print(f"\nG4: stabilized D at gamma* {gamma_star}, sigma 0.00/0.05:"
          f" {d_star:.4f} (bar >= 0.98).")

    print("\nScoreboard (bars frozen in prereg_v0.2.0.md):")
    print(f"G1 gravity raises P+W by >= 0.03: {pw_love_gs:.3f} -"
          f" {pw_love_g0:.3f} = {pw_love_gs - pw_love_g0:+.3f}"
          f" -> {'PASS' if g1 else 'FAIL'}")
    print(f"G2 synergy S >= 0.03 at gamma* {gamma_star}: {s_star:+.3f}"
          f" -> {'PASS' if g2 else 'FAIL'}")
    print(f"G3 mean cascade size >= 2.0 at gamma*: "
          f"{casc_star if casc_star is not None else 'none'}"
          f" (n={casc_n_star}) -> {'PASS' if g3 else 'FAIL'}")
    print(f"G4 stabilized D >= 0.98 at gamma*: {d_star:.4f}"
          f" -> {'PASS' if g4 else 'FAIL'}")
    print(f"G5 cascade size grows with gravity by >= 0.5:"
          f" {casc_hi if casc_hi is not None else 'none'} -"
          f" {casc_0 if casc_0 is not None else 'none'} ="
          f" {(casc_hi - casc_0) if (casc_hi is not None and casc_0 is not None) else 'n/a'}"
          f" -> {'PASS' if g5 else 'FAIL'}")
    print(f"G6 synergy largest at high disorder by >= 0.03:"
          f" {s_high:+.3f} - {s_low:+.3f} = {s_high - s_low:+.3f}"
          f" -> {'PASS' if g6 else 'FAIL'}")
    n_pass = sum([g1, g2, g3, g4, g5, g6])
    print(f"\nScore: {n_pass}/6 claims PASS.")


if __name__ == "__main__":
    main()
