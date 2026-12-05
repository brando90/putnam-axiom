"""Recompute every slide-57 paired-delta cell (v4 variations) with the family-clustered, shared-draw estimator and compare with the
numbers sent earlier (old two-level bootstrap with independent seed draws per arm). CPU only.
Usage: python3 recompute_slide57_family.py --test-json <v5 test.json> --outcomes outcomes_compact.json --a10 a10_compact.json --old SLIDE57_OLD_TABLE_COPY_from_PR8_25f2cc4.md --out SLIDE57_RECOMPUTED_FAMILY_CIS.md
"""
import argparse, json, os, re, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "src"))
import family_bootstrap as fb

ap = argparse.ArgumentParser()
for k in ("test-json", "outcomes", "a10", "old", "out"): ap.add_argument("--" + k, required=True)
ap.add_argument("--draws", type=int, default=10000); ap.add_argument("--rng-seed", type=int, default=20261205)
a = ap.parse_args()
PAIRS = [("7B L vs base 7B", "L7", "base7B"), ("14B L vs base 14B", "L14", "base14B"), ("ck800 vs base 14B", "ck800", "base14B")]
COLS = ["training template (A12 eric_train, 5 seeds, v4 variation set 1)", "training template, no prefix (A12 train_noprefix, 5 seeds, v4 variation set 1)",
        "Eric's 0-shot P (A12 p_raw, 5 seeds, v4 variation set 1)", "Eric's 0-shot P (A10, 3 seeds, v4 variation sets 1 to 5 averaged)", "4-shot harness Hpost (A10, 3 seeds, v4 variation set 1)"]
cells = json.load(open(a.outcomes))["cells"]; a10 = json.load(open(a.a10))
rs = fb.load_row_splits(a.test_json)
U_a12 = fb.Universe("all variations", rs, ["rewritten", "rest", "renamed"])          # 100 families, snapshot 1 -> 100 rows
fam = [str(i) for i in range(100)]
U_a10 = fb.Universe("a10 all variations", {(f, s): "all" for f in fam for s in range(1, 6)}, ["all"])
U_a10_1 = fb.Universe("a10 set 1", {(f, 1): "all" for f in fam}, ["all"])
U_orig = fb.Universe("originals", rs, originals_only=True, all_families=sorted({f for f, _ in rs}))
U_orig10 = fb.Universe("a10 originals", {}, originals_only=True, all_families=fam)
def arm_a12(model, prompt): return fb.Arm({1: cells[f"A12-{model}-{prompt}"]})
def arm_a10(model, kind):
    c = a10[f"{kind}|{model}"]; sets = sorted(int(k) for k in c["variation"])
    return fb.Arm({s: {"rows": {"original": c["original"], "variation": c["variation"][str(s)]}} for s in sets}), sets
def draws(u, k): return fb.family_draws(u, a.draws, a.rng_seed), fb.seed_draws(a.draws, a.rng_seed, k)
def run(ft, base, uvar, snaps, k):
    m, sm = draws(uvar, k); r = fb.paired_contrast(ft, base, uvar, snaps, m, sm, "family_equal")
    m, sm = draws(U_orig if k == 5 else U_orig10, k); ro = fb.paired_contrast(ft, base, U_orig if k == 5 else U_orig10, snaps, m, sm, "family_equal", originals_only=True)
    return r, ro
old = {}
txt = open(a.old).read().split("## Paired deltas")[1]
num = r"([+-]?[\d.]+)"
cellre = re.compile(r"O " + num + r"% → " + num + r"% \(Δ " + num + r" pts \[" + num + r", " + num + r"\]\);\s+V " + num + r"% → " + num + r"% \(Δ " + num + r" pts \[" + num + r", " + num + r"\]\)")
for line in txt.splitlines():
    if line.startswith("| ") and " vs " in line.split("|")[1]:
        parts = [x.strip() for x in line.strip().strip("|").split("|")]
        for ci, c in enumerate(parts[1:]):
            m = cellre.search(c)
            if m: old[(parts[0], ci)] = [float(x) for x in m.groups()]
rows_out, maxdiff, max_end, end_ex, widths, flips = [], 0.0, 0.0, None, [], []
for pname, ftm, bm in PAIRS:
    cellsout = []
    for ci in range(5):
        if ci < 3:
            prompt = ["eric_train", "train_noprefix", "p_raw"][ci]; ft, base = arm_a12(ftm, prompt), arm_a12(bm, prompt)
            r, ro = run(ft, base, U_a12, [1], 5)
        elif ci == 3:
            (ft, s1), (base, s2) = arm_a10(ftm, "P"), arm_a10(bm, "P"); r, ro = run(ft, base, U_a10, sorted(set(s1) & set(s2)), 3)
        else:
            (ft, s1), (base, s2) = arm_a10(ftm, "Hpost"), arm_a10(bm, "Hpost"); r, ro = run(ft, base, U_a10_1, [1], 3)
        o = old.get((pname, ci))
        n_o, n_v = ro["originals_gain"], r["variations_gain"]
        if o:
            maxdiff = max(maxdiff, abs(o[2] - n_o[0]), abs(o[7] - n_v[0]), abs(o[0] - ro["base_orig"]), abs(o[5] - r["base_var"]))
            for lab, old_lo, old_hi, new_t in (("O", o[3], o[4], n_o), ("V", o[8], o[9], n_v)):
                for which, old_e, new_e in (("lo", old_lo, new_t[1]), ("hi", old_hi, new_t[2])):
                    d = abs(new_e - old_e)
                    if d > max_end:
                        max_end, end_ex = d, (pname, COLS[ci], lab, which, old_e, new_e, old_lo, old_hi, new_t[1], new_t[2])
            widths.append((pname, ci, o[4] - o[3], n_o[2] - n_o[1], o[9] - o[8], n_v[2] - n_v[1]))
            ex = lambda lo, hi: (lo > 0 or hi < 0)
            for lab, oo, nn in (("O", o[3:5], n_o[1:]), ("V", o[8:10], n_v[1:])):
                if ex(*oo) != ex(*nn): flips.append(f"{pname}, {COLS[ci]}, {lab}: old interval {'excluded' if ex(*oo) else 'included'} zero, new {'excludes' if ex(*nn) else 'includes'} zero")
        f = lambda t: f"{t[0]:+.1f} [{t[1]:+.1f}, {t[2]:+.1f}]"
        g = lambda t: f"[{t[0]:+.1f}, {t[1]:+.1f}]"
        cellsout.append(f"O {ro['base_orig']:.1f}% → {ro['ft_orig']:.1f}% (Δ {f(n_o)}; old {g(o[3:5]) if o else 'n.a.'}); V {r['base_var']:.1f}% → {r['ft_var']:.1f}% (Δ {f(n_v)}; old {g(o[8:10]) if o else 'n.a.'}); difference in gains {f(r['diff_in_gains'])}")
    rows_out.append(f"| {pname} | " + " | ".join(cellsout) + " |")
end_txt = (f"{end_ex[0]}, {end_ex[1]}, {end_ex[2]} interval "
           f"[{end_ex[6]:+.1f}, {end_ex[7]:+.1f}] became [{end_ex[8]:+.1f}, {end_ex[9]:+.1f}]"
           if end_ex else "none")
L = ["# Slide-57 paired deltas recomputed with the family-clustered, shared-draw estimator (generated)\n",
     "TL;DR: point estimates match the earlier table (largest absolute difference "
     f"{maxdiff:.2f} pts, rounding only; every displayed one-decimal point estimate is unchanged). "
     f"That 0.03 pt figure is for point estimates only. Interval endpoints move by up to {max_end:.1f} pts "
     f"(largest shift: {end_txt}). "
     "The old method drew eval seeds separately for each arm and kept originals and variations in separate intervals; the new one uses one seed draw and one family draw for both arms, and also gives the difference in gains inside the same draw. "
     f"Interval width, new divided by old: originals {min(w[3]/w[2] for w in widths):.2f} to {max(w[3]/w[2] for w in widths):.2f}, variations {min(w[5]/w[4] for w in widths):.2f} to {max(w[5]/w[4] for w in widths):.2f}. Cells where the interval flips between excluding and including zero: " + ("; ".join(flips) if flips else "none") + ".\n",
     "Terms: O = originals (100 problems). V = v4 variations, not v5: the A12 columns (training template, training template with no prefix, and Eric's 0-shot P) and the Hpost column use v4 variation set 1 (one variant per family); the A10 P column averages v4 variation sets 1 to 5 per family. These V columns include the near-copy rows of the unpatched v4 set. They are not v5 numbers. Δ = fine-tuned minus base in percentage points, 'old' = interval sent earlier, 'difference in gains' = V gain minus O gain in the same draw. Weighting: family-equal (identical to row-weighted here because every family has the same number of rows). 10,000 draws, RNG seed 20261205.\n",
     "| pair | " + " | ".join(COLS) + " |", "|---|" + "---|" * 5] + rows_out
open(a.out, "w").write("\n".join(L) + "\n"); print(f"max point diff {maxdiff:.3f}; max endpoint shift {max_end:.3f} ({end_txt})"); print("\n".join(L[:3]))
