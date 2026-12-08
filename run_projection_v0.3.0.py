# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Run the spooky projection / hot surface membrane / higher cascades
experiment, v0.3.0 (see prereg_v0.3.0.md). Extends v0.2.0; v0.1.0's and
v0.2.0's preregs, results and run scripts are untouched.

Spooky: a eureka ALSO boosts the antipode (j+24) x1.5 for 20 ticks and
switches on a global field (all sites x1.1) for 20 ticks; multipliers
stack multiplicatively (targeted site while the field is active: 1.65).
Local mode is v0.2.0's cascade exactly (neighbours x1.5 only).
Hot: world noise sigma_w swept {0.05, 0.20, 0.40, 0.70, 1.10}; source
sigma stays 0.20. Chains counted RECURSIVELY (no cap) in the same
measure window as P/W (ticks 1500-1999).

Main condition: source sigma 0.20, empathy+blend, drive A = 0.02,
gamma = 0, cascades ON. Regression gates (run aborts before judging
if any fails):
  1. source BOTH mean var ratio == frozen v0.2.0 calibrator value
     0.9158506620072608 within 1e-9 (gamma 0, cascade off).
  2. gamma 0, cascade off reproduces frozen v0.1.0 empathy P/W for
     seed 7 at the main condition within 1e-12.
  3. gamma 0, cascade ON, spooky OFF reproduces frozen v0.2.0 empathy
     P/W for seed 7 at the main condition within 1e-12.
Judges H1-H6. Stdlib only.

Usage: python3 run_projection_v0.3.0.py (writes
results_projection_v0.3.0_data.json; redirect stdout to
results_projection_v0.3.0_raw.txt)
"""
import json
import sys

from projection import (DRIVE_A, load_reference, run_projection)

SEEDS = (7, 21, 42, 3, 11, 13, 17, 23, 29, 31)
SIGMAS = (0.00, 0.05, 0.10, 0.15, 0.20, 0.30, 0.40)
SIGMAS_POS = tuple(s for s in SIGMAS if s > 0.0)
MAIN_SRC = 0.20
MAIN_WORLD = 0.20
HOT_SWEEP = (0.05, 0.20, 0.40, 0.70, 1.10)
FROZEN_RATIO_BOTH = 0.9158506620072608
FROZEN_P7 = 0.7308253922269918  # v0.1.0 empathy, seed 7, main condition
FROZEN_W7 = 0.841957478658132
FROZEN_P7_CASC = 0.742710110077931  # v0.2.0 empathy cascade ON, seed 7
FROZEN_W7_CASC = 0.8282418247383567


def mean(xs):
    return sum(xs) / len(xs)


def main():
    ref = load_reference()
    print(f"Reference loaded: {len(ref)} frozen D* values (v0.1.0 Phase 1).")
    data = {}
    chain_dist = {}  # (mode, s_w) -> list of chain sizes (all seeds)

    def store(cond, seed, s_src, s_w, r, gamma=0.0, cascade=False,
              spooky=False, drive=None):
        key = (f"{cond}|{seed}|{s_src}|{s_w}|g{gamma}|c{int(cascade)}"
               f"|s{int(spooky)}")
        if drive is not None:
            key += f"|{drive}"
        data[key] = {"P": r["P"], "W": r["W"], "P+W": r["P+W"],
                     "varP": r["varP"], "varW": r["varW"],
                     "d_src_mean": r["d_src_mean"],
                     "d_src_var": r["d_src_var"],
                     "offset": r["offset"],
                     "cascade_mean": r["cascade_mean"],
                     "cascade_n": r["cascade_n"],
                     "chain_mean": r["chain_mean"],
                     "chain_n": r["chain_n"],
                     "eureka_rate": r["eureka_rate"],
                     "n_eurekas_window": r["n_eurekas_window"]}

    def get(cond, s_src, s_w, field, gamma=0.0, cascade=False,
            spooky=False, drive=None):
        vals = []
        for seed in SEEDS:
            key = (f"{cond}|{seed}|{s_src}|{s_w}|g{gamma}"
                   f"|c{int(cascade)}|s{int(spooky)}")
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
        vb = mean([data[f"empathy|{seed}|{s}|{MAIN_WORLD}|g0.0|c0|s0"]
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
    p7 = data[f"empathy|7|{MAIN_SRC}|{MAIN_WORLD}|g0.0|c0|s0"]["P"]
    w7 = data[f"empathy|7|{MAIN_SRC}|{MAIN_WORLD}|g0.0|c0|s0"]["W"]
    if abs(p7 - FROZEN_P7) > 1e-12 or abs(w7 - FROZEN_W7) > 1e-12:
        print(f"REGRESSION GATE 2 FAILED: gamma 0, cascade off gives"
              f" P={p7:.15f} W={w7:.15f}, frozen v0.1.0 P={FROZEN_P7:.15f}"
              f" W={FROZEN_W7:.15f}. Aborting before judging.",
              file=sys.stderr)
        sys.exit(1)
    print(f"Regression gate 2 OK: gamma 0, cascade off reproduces frozen"
          f" v0.1.0 (seed 7 P={p7:.6f} W={w7:.6f}).")
    r = run_projection(7, MAIN_SRC, MAIN_WORLD, "empathy", cascade=True)
    store("empathy", 7, MAIN_SRC, MAIN_WORLD, r, cascade=True)
    p7c = data[f"empathy|7|{MAIN_SRC}|{MAIN_WORLD}|g0.0|c1|s0"]["P"]
    w7c = data[f"empathy|7|{MAIN_SRC}|{MAIN_WORLD}|g0.0|c1|s0"]["W"]
    if abs(p7c - FROZEN_P7_CASC) > 1e-12 or abs(w7c - FROZEN_W7_CASC) > 1e-12:
        print(f"REGRESSION GATE 3 FAILED: gamma 0, cascade ON, spooky OFF"
              f" gives P={p7c:.15f} W={w7c:.15f}, frozen v0.2.0"
              f" P={FROZEN_P7_CASC:.15f} W={FROZEN_W7_CASC:.15f}."
              " Aborting before judging.", file=sys.stderr)
        sys.exit(1)
    print(f"Regression gate 3 OK: gamma 0, cascade ON, spooky OFF"
          f" reproduces frozen v0.2.0 (seed 7 P={p7c:.6f} W={w7c:.6f}).")

    # --- Phase 1: hot sweep, local vs spooky (empathy+blend, gamma 0). ---
    for s_w in HOT_SWEEP:
        for spooky in (False, True):
            mode = "spooky" if spooky else "local"
            chain_dist[(mode, s_w)] = []
            for seed in SEEDS:
                r = run_projection(seed, MAIN_SRC, s_w, "empathy",
                                   cascade=True, spooky=spooky)
                store("empathy", seed, MAIN_SRC, s_w, r,
                      cascade=True, spooky=spooky)
                chain_dist[(mode, s_w)].extend(r["chain_sizes"])

    with open("results_projection_v0.3.0_data.json", "w") as f:
        json.dump(data, f, indent=1, sort_keys=True)
    print(f"Projection v0.3.0 run done: {len(data)} runs.")

    # --- Helpers. ---
    def pw(mode, s_w):
        return get("empathy", MAIN_SRC, s_w, "P+W", cascade=True,
                   spooky=(mode == "spooky"))

    def p_mean(mode, s_w):
        return get("empathy", MAIN_SRC, s_w, "P", cascade=True,
                   spooky=(mode == "spooky"))

    def chain_mean(mode, s_w):
        vals = []
        for seed in SEEDS:
            v = data[f"empathy|{seed}|{MAIN_SRC}|{s_w}|g0.0|c1"
                     f"|s{1 if mode == 'spooky' else 0}"]["chain_mean"]
            if v is not None:
                vals.append(v)
        return mean(vals) if vals else None

    def rate(mode, s_w):
        return get("empathy", MAIN_SRC, s_w, "eureka_rate", cascade=True,
                   spooky=(mode == "spooky"))

    def p_seeds(mode, s_w):
        return [data[f"empathy|{seed}|{MAIN_SRC}|{s_w}|g0.0|c1"
                     f"|s{1 if mode == 'spooky' else 0}"]["P"]
                for seed in SEEDS]

    # --- H1: spooky beats local on P+W at sigma_w 0.70. ---
    h1 = pw("spooky", 0.70) - pw("local", 0.70) >= 0.05
    # --- H2: chained cascade size grows with temperature (spooky). ---
    ch_110 = chain_mean("spooky", 1.10)
    ch_020 = chain_mean("spooky", 0.20)
    h2 = (ch_110 is not None and ch_020 is not None
          and ch_110 - ch_020 >= 1.0)
    # --- H3 (cliff): P >= 0.60 at 0.70 AND P < 0.60 at 1.10 (spooky). ---
    p_070 = p_mean("spooky", 0.70)
    p_110 = p_mean("spooky", 1.10)
    h3 = p_070 >= 0.60 and p_110 < 0.60
    # --- H4: cascade rate rises with temperature by >= 20% (spooky). ---
    r_110 = rate("spooky", 1.10)
    r_020 = rate("spooky", 0.20)
    h4 = r_110 >= 1.20 * r_020
    # --- H5 (null): spooky adds nothing at low disorder (0.05). ---
    h5 = pw("spooky", 0.05) - pw("local", 0.05) <= 0.02
    # --- H6 (falsifier): chains peak at intermediate heat (spooky). ---
    ch_070 = chain_mean("spooky", 0.70)
    h6 = (ch_070 is not None and ch_110 is not None
          and ch_070 - ch_110 >= 0.5)

    print("\nP/W/P+W per sigma_w (empathy+blend, cascade ON, gamma 0):")
    print("sigma_w | mode | P | W | P+W | D_src | chain mean | rate/100t")
    for s_w in HOT_SWEEP:
        for spooky in (False, True):
            mode = "spooky" if spooky else "local"
            cm = chain_mean(mode, s_w)
            cm_s = f"{cm:.3f}" if cm is not None else "none"
            print(f"{s_w:.2f} | {mode:6s} | "
                  f"{p_mean(mode, s_w):.3f} | "
                  f"{get('empathy', MAIN_SRC, s_w, 'W', cascade=True, spooky=spooky):.3f} | "
                  f"{pw(mode, s_w):.3f} | "
                  f"{get('empathy', MAIN_SRC, s_w, 'd_src_mean', cascade=True, spooky=spooky):.4f} | "
                  f"{cm_s} | {rate(mode, s_w):.2f}")
    print("\nChain-size distributions (spooky, pooled over seeds):")
    for s_w in (0.20, 0.70, 1.10):
        sizes = chain_dist[("spooky", s_w)]
        n = len(sizes)
        mx = max(sizes) if sizes else 0
        ge3 = sum(1 for s in sizes if s >= 3) / n if n else 0.0
        ge5 = sum(1 for s in sizes if s >= 5) / n if n else 0.0
        print(f"sigma_w {s_w:.2f}: n={n}, max={mx}, "
              f"frac>=3: {ge3:.3f}, frac>=5: {ge5:.3f}")
    print("\nH3 per-seed P (spooky):")
    print(f"sigma_w 0.70: {[round(x, 3) for x in p_seeds('spooky', 0.70)]}"
          f" ({sum(1 for x in p_seeds('spooky', 0.70) if x >= 0.60)}/10"
          f" seeds >= 0.60)")
    print(f"sigma_w 1.10: {[round(x, 3) for x in p_seeds('spooky', 1.10)]}"
          f" ({sum(1 for x in p_seeds('spooky', 1.10) if x < 0.60)}/10"
          f" seeds < 0.60)")
    print("\nv0.2.0 one-step cascade mean per sigma_w (same window):")
    for s_w in HOT_SWEEP:
        for spooky in (False, True):
            mode = "spooky" if spooky else "local"
            v = get("empathy", MAIN_SRC, s_w, "cascade_mean", cascade=True,
                    spooky=spooky)
            print(f"sigma_w {s_w:.2f} {mode:6s}: {v:.3f}")

    print("\nScoreboard (bars frozen in prereg_v0.3.0.md):")
    print(f"H1 spooky-local P+W at 0.70 >= +0.05: "
          f"{pw('spooky', 0.70):.3f} - {pw('local', 0.70):.3f} = "
          f"{pw('spooky', 0.70) - pw('local', 0.70):+.3f}"
          f" -> {'PASS' if h1 else 'FAIL'}")
    print(f"H2 chain size 1.10 - 0.20 >= +1.0 (spooky): "
          f"{ch_110 if ch_110 is not None else 'none'} - "
          f"{ch_020 if ch_020 is not None else 'none'} = "
          f"{(ch_110 - ch_020) if (ch_110 is not None and ch_020 is not None) else 'n/a'}"
          f" -> {'PASS' if h2 else 'FAIL'}")
    print(f"H3 cliff P>=0.60 at 0.70 AND P<0.60 at 1.10 (spooky): "
          f"{p_070:.3f} / {p_110:.3f} -> {'PASS' if h3 else 'FAIL'}")
    print(f"H4 rate 1.10 >= 1.20x rate 0.20 (spooky): "
          f"{r_110:.2f} vs 1.20x{r_020:.2f}={1.20 * r_020:.2f} "
          f"(ratio {r_110 / r_020:.3f}) -> {'PASS' if h4 else 'FAIL'}")
    print(f"H5 spooky-local P+W at 0.05 <= +0.02: "
          f"{pw('spooky', 0.05):.3f} - {pw('local', 0.05):.3f} = "
          f"{pw('spooky', 0.05) - pw('local', 0.05):+.3f}"
          f" -> {'PASS' if h5 else 'FAIL'}")
    print(f"H6 chain size 0.70 - 1.10 >= +0.5 (spooky): "
          f"{ch_070 if ch_070 is not None else 'none'} - "
          f"{ch_110 if ch_110 is not None else 'none'} = "
          f"{(ch_070 - ch_110) if (ch_070 is not None and ch_110 is not None) else 'n/a'}"
          f" -> {'PASS' if h6 else 'FAIL'}")
    n_pass = sum([h1, h2, h3, h4, h5, h6])
    print(f"\nScore: {n_pass}/6 claims PASS.")


if __name__ == "__main__":
    main()
