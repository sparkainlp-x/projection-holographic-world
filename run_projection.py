# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Run the stabilize-then-project experiment v0.1.0 (see prereg.md).

Source: calibrator v0.2.0 (SELF-fine, gain 4.0, lever both, frozen D*).
World: second ring, native pattern chi = psi + 1.0 rad, own noise.
Main condition: source sigma 0.20, world sigma_w 0.20, drive A = 0.02.
Regression gate: the source BOTH mean var ratio over sigma > 0 must
reproduce the frozen v0.2.0 value 0.9158506620072608 within 1e-9, or the
run aborts before judging. Judges C1-C7. Stdlib only.

Usage: python3 run_projection.py (writes results_projection_data.json;
redirect stdout to results_projection_raw.txt)
"""
import json
import sys

from projection import (DRIVE_A, OVERWRITE_SWEEP, d_star_for,
                        load_reference, run_projection)

SEEDS = (7, 21, 42, 3, 11, 13, 17, 23, 29, 31)
SIGMAS = (0.00, 0.05, 0.10, 0.15, 0.20, 0.30, 0.40)
SIGMAS_POS = tuple(s for s in SIGMAS if s > 0.0)
MAIN_SRC = 0.20
MAIN_WORLD = 0.20
FROZEN_RATIO_BOTH = 0.9158506620072608


def mean(xs):
    return sum(xs) / len(xs)


def main():
    ref = load_reference()
    print(f"Reference loaded: {len(ref)} frozen D* values (v0.1.0 Phase 1).")
    data = {}

    def store(cond, seed, s_src, s_w, r, drive=None):
        key = f"{cond}|{seed}|{s_src}|{s_w}"
        if drive is not None:
            key += f"|{drive}"
        data[key] = {"P": r["P"], "W": r["W"], "P+W": r["P+W"],
                     "varP": r["varP"], "varW": r["varW"],
                     "d_src_mean": r["d_src_mean"],
                     "d_src_var": r["d_src_var"],
                     "offset": r["offset"]}

    # Empathy across the source grid at world 0.20 (gate + C1 + diagnostics).
    for seed in SEEDS:
        for s_src in SIGMAS:
            r = run_projection(seed, s_src, MAIN_WORLD, "empathy")
            store("empathy", seed, s_src, MAIN_WORLD, r)
    # Main condition: blind, unstab, none; C7 worlds; diagnostics.
    for seed in SEEDS:
        for cond in ("blind", "unstab", "none"):
            r = run_projection(seed, MAIN_SRC, MAIN_WORLD, cond)
            store(cond, seed, MAIN_SRC, MAIN_WORLD, r)
        for s_w in (0.05, 0.40):
            for cond in ("empathy", "blind", "none"):
                r = run_projection(seed, MAIN_SRC, s_w, cond)
                store(cond, seed, MAIN_SRC, s_w, r)
        for drive in OVERWRITE_SWEEP:
            r = run_projection(seed, MAIN_SRC, MAIN_WORLD, "overwrite",
                               a_overwrite=drive)
            store("overwrite", seed, MAIN_SRC, MAIN_WORLD, r, drive=drive)
    with open("results_projection_data.json", "w") as f:
        json.dump(data, f, indent=1, sort_keys=True)
    print(f"Projection run done: {len(data)} runs.")

    def get(cond, s_src, s_w, field, drive=None):
        vals = []
        for seed in SEEDS:
            key = f"{cond}|{seed}|{s_src}|{s_w}"
            if drive is not None:
                key += f"|{drive}"
            vals.append(data[key][field])
        return mean(vals)

    # --- Regression gate: source BOTH mean var ratio == frozen v0.2.0. ---
    ratios = []
    for s in SIGMAS_POS:
        vb = mean([data[f"empathy|{seed}|{s}|{MAIN_WORLD}"]["d_src_var"]
                   for seed in SEEDS])
        vo = mean([ref[f"{seed}|{s}"]["var"] for seed in SEEDS])
        ratios.append(vb / vo)
    mean_ratio = mean(ratios)
    if abs(mean_ratio - FROZEN_RATIO_BOTH) > 1e-9:
        print(f"REGRESSION GATE FAILED: source BOTH ratio {mean_ratio:.6f}"
              f" != frozen v0.2.0 {FROZEN_RATIO_BOTH}. Aborting before"
              " judging.", file=sys.stderr)
        sys.exit(1)
    print(f"\nRegression gate OK: source BOTH ratio {mean_ratio:.4f} =="
          f" frozen v0.2.0 {FROZEN_RATIO_BOTH}.")

    # --- C1: stabilized internal D >= 0.98 at low sigma. ---
    d_low = mean([get("empathy", s, MAIN_WORLD, "d_src_mean")
                  for s in (0.00, 0.05)])
    c1 = d_low >= 0.98

    # --- Main condition means. ---
    p_emp = get("empathy", MAIN_SRC, MAIN_WORLD, "P")
    w_emp = get("empathy", MAIN_SRC, MAIN_WORLD, "W")
    pw_emp = get("empathy", MAIN_SRC, MAIN_WORLD, "P+W")
    p_blind = get("blind", MAIN_SRC, MAIN_WORLD, "P")
    w_blind = get("blind", MAIN_SRC, MAIN_WORLD, "W")
    pw_blind = get("blind", MAIN_SRC, MAIN_WORLD, "P+W")
    p_unstab = get("unstab", MAIN_SRC, MAIN_WORLD, "P")
    p_none = get("none", MAIN_SRC, MAIN_WORLD, "P")
    w_none = get("none", MAIN_SRC, MAIN_WORLD, "W")

    c2 = p_emp >= 0.70
    c3 = w_emp >= 0.80
    c4 = pw_emp - pw_blind >= 0.05
    c5 = p_emp - p_unstab >= 0.10

    # --- C6: overwrite drive with P closest to blend P; judge if matched.
    best = None
    for drive in OVERWRITE_SWEEP:
        p_ow = get("overwrite", MAIN_SRC, MAIN_WORLD, "P", drive=drive)
        gap = abs(p_ow - p_emp)
        if best is None or gap < best[0]:
            best = (gap, drive, p_ow,
                    get("overwrite", MAIN_SRC, MAIN_WORLD, "W", drive=drive))
    gap_p, drive_ow, p_ow, w_ow = best
    c6_matched = gap_p <= 0.05
    c6 = c6_matched and (w_emp - w_ow >= 0.10)

    # --- C7: empathy advantage rises with world disorder. ---
    def advantage(s_w):
        return (get("empathy", MAIN_SRC, s_w, "P+W")
                - get("blind", MAIN_SRC, s_w, "P+W"))
    adv_low = advantage(0.05)
    adv_high = advantage(0.40)
    c7 = adv_high - adv_low >= 0.05

    print("\nMain condition (source sigma 0.20, world sigma 0.20, A = 0.02,"
          " 10-seed means):")
    print(f"  none      P={p_none:.3f} W={w_none:.3f} P+W={p_none + w_none:.3f}")
    print(f"  empathy   P={p_emp:.3f} W={w_emp:.3f} P+W={pw_emp:.3f}")
    print(f"  blind     P={p_blind:.3f} W={w_blind:.3f} P+W={pw_blind:.3f}")
    print(f"  unstab    P={p_unstab:.3f}")
    print(f"  overwrite (drive {drive_ow}, closest P) P={p_ow:.3f} W={w_ow:.3f}"
          f" |P gap|={gap_p:.3f}")
    print("\nP/W vs source sigma (empathy, world 0.20):")
    print("sigma | P | W | P+W | D_src")
    for s in SIGMAS_POS:
        print(f"{s:.2f} | {get('empathy', s, MAIN_WORLD, 'P'):.3f} | "
              f"{get('empathy', s, MAIN_WORLD, 'W'):.3f} | "
              f"{get('empathy', s, MAIN_WORLD, 'P+W'):.3f} | "
              f"{get('empathy', s, MAIN_WORLD, 'd_src_mean'):.3f}")
    print("\nP+W vs world sigma (source 0.20):")
    print("sigma_w | empathy | blind | none | advantage")
    for s_w in (0.05, 0.20, 0.40):
        print(f"{s_w:.2f} | "
              f"{get('empathy', MAIN_SRC, s_w, 'P+W'):.3f} | "
              f"{get('blind', MAIN_SRC, s_w, 'P+W'):.3f} | "
              f"{get('none', MAIN_SRC, s_w, 'P+W'):.3f} | "
              f"{advantage(s_w):+.3f}")
    vp_stab = get("empathy", MAIN_SRC, MAIN_WORLD, "varP")
    vp_unstab = get("unstab", MAIN_SRC, MAIN_WORLD, "varP")
    print(f"\nvar(P) stabilized {vp_stab:.5f} vs unstabilized {vp_unstab:.5f}.")

    print("\nScoreboard (bars frozen in prereg.md):")
    print(f"C1 stabilized D >= 0.98 (sigma 0.00/0.05): {d_low:.4f}"
          f" -> {'PASS' if c1 else 'FAIL'}")
    print(f"C2 P >= 0.70: {p_emp:.3f} -> {'PASS' if c2 else 'FAIL'}")
    print(f"C3 W >= 0.80: {w_emp:.3f} -> {'PASS' if c3 else 'FAIL'}")
    print(f"C4 empathy beats blind on P+W by >= 0.05: {pw_emp - pw_blind:+.3f}"
          f" -> {'PASS' if c4 else 'FAIL'}")
    print(f"C5 stabilized beats unstabilized on P by >= 0.10:"
          f" {p_emp - p_unstab:+.3f} -> {'PASS' if c5 else 'FAIL'}")
    print(f"C6 blend beats overwrite on W by >= 0.10 at matched P:"
          f" W gap {w_emp - w_ow:+.3f} (P gap {gap_p:.3f},"
          f" matched={c6_matched}) -> {'PASS' if c6 else 'FAIL'}")
    print(f"C7 advantage rises with disorder by >= 0.05:"
          f" {adv_high:.3f} - {adv_low:.3f} = {adv_high - adv_low:+.3f}"
          f" -> {'PASS' if c7 else 'FAIL'}")
    n_pass = sum([c1, c2, c3, c4, c5, c6, c7])
    print(f"\nScore: {n_pass}/7 claims PASS.")


if __name__ == "__main__":
    main()
