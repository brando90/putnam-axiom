"""Build the family-clustered interval tables for v4 and v5 rescore outputs.

Usage (CPU only, ~1 min):
  python3 src/family_bootstrap_report.py --test-json data/Putnam-AXIOM_Variations_v5/test.json \
      --outcomes <dir>/outcomes_compact.json --out-dir <dir> [--draws 10000] [--rng-seed 20261205]
`outcomes_compact.json` is produced by extract_outcomes.py from the raw eval jsonl (read only).
"""
import argparse, json, os, sys
from collections import defaultdict
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import family_bootstrap as fb

CONTRASTS = [("7B L", "L7", "base7B"), ("14B L", "L14", "base14B"), ("ck800", "ck800", "base14B")]
PROMPTS = ["eric_train", "p_raw", "harness_exact"]
SPLIT_SETS = [("rewritten", ["rewritten"]), ("rewritten + rest", ["rewritten", "rest"]), ("renamed", ["renamed"])]
ETA_NOTE = "pending"


def build_arms(cells):
    arms = defaultdict(dict)  # (version, model, prompt) -> {snapshot: cell}
    for name, c in cells.items():
        arms[(c["version"], c["model"], c["prompt"])][c["snapshot"]] = dict(c, name=name)
    return arms


def common_snaps(arms, version, models, prompt, v4_snap1_only=False):
    sets = []
    for m in models:
        a = arms.get((version, m, prompt))
        if not a:
            return []
        sets.append(set(a))
    s = sorted(set.intersection(*sets))
    return [1] if (v4_snap1_only and 1 in s) else s


def fmt_cell(res, key_var):
    """X% -> Y% (Δ +Z pts [lo, hi]) for variations (key_var=True) or originals."""
    b, f = (res["base_var"], res["ft_var"]) if key_var else (res["base_orig"], res["ft_orig"])
    z, lo, hi = res["variations_gain"] if key_var else res["originals_gain"]
    return f"{b:.1f}% → {f:.1f}% (Δ {z:+.1f} pts [{lo:+.1f}, {hi:+.1f}])"


def f3(t):
    return f"{t[0]:+.1f} [{t[1]:+.1f}, {t[2]:+.1f}]"


def rowwise_interval(ft, base, universe, snaps, sm):
    """NAIVE row-wise interval for comparison only (the thing the audit says not to use): rows resampled independently."""
    rows = [(f, s) for (f, s) in universe.rowmap if s in snaps]
    idx_f = [f for f, _ in rows]
    Y = lambda arm: np.array([arm.cells[s]["rows"]["variation"][f] for f, s in rows], float)
    O = lambda arm: np.array([arm.cells[s]["rows"]["original"][f] for f, s in rows], float)
    yf, yb, of, ob = Y(ft), Y(base), O(ft), O(base)
    rng = np.random.default_rng(7)
    n = len(rows); D = sm.shape[0]
    pick = rng.integers(0, n, size=(D, n))
    k = sm.sum(1)[:, None]
    def acc(M):  # (n,K) -> (D,) mean over drawn rows and drawn seeds
        per_row = (sm @ M.T) / k  # (D,n)
        return np.take_along_axis(per_row, pick, 1).mean(1)
    gv = acc(yf) - acc(yb); go = acc(of) - acc(ob)
    return len(rows), len(set(idx_f)), np.percentile(gv * 100, [2.5, 97.5]), np.percentile((gv - go) * 100, [2.5, 97.5])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--test-json", required=True); ap.add_argument("--outcomes", required=True); ap.add_argument("--out-dir", required=True)
    ap.add_argument("--draws", type=int, default=10000); ap.add_argument("--rng-seed", type=int, default=20261205)
    a = ap.parse_args()
    row_splits = fb.load_row_splits(a.test_json)
    all_fams = sorted({f for f, _ in row_splits})
    cells = json.load(open(a.outcomes))["cells"]
    arms_raw = build_arms(cells)
    arms = {k: fb.Arm(v) for k, v in arms_raw.items()}
    U = {"originals": fb.Universe("originals", row_splits, originals_only=True, all_families=all_fams)}
    for lab, sp in SPLIT_SETS:
        U[lab] = fb.Universe(lab, row_splits, sp)
    U["all variations"] = fb.Universe("all variations", row_splits, ["rewritten", "rest", "renamed"])
    SM = fb.seed_draws(a.draws, a.rng_seed)
    Mcache, fp = {}, {}
    def frame(uname, snaps):
        """(universe restricted to the scored snapshots, shared family draws for it)."""
        u = U[uname].restrict(snaps)
        if u.label not in Mcache:
            Mcache[u.label] = fb.family_draws(u, a.draws, a.rng_seed); fp[u.label] = fb.draw_fingerprint(Mcache[u.label], SM)
        return u, Mcache[u.label]
    out = {"meta": {"draws": a.draws, "rng_seed": a.rng_seed, "primary_weighting": "family_equal", "sensitivity_weighting": "row_weighted",
                    "draw_fingerprints": fp, "families_rows": {k: {"families": len(u), "multiplicity_rows_to_families": u.multiplicity_table(),
                    "rows_all_snapshots": len(u.rowmap)} for k, u in U.items()}}, "cells": {}}
    cov, R = [], {}
    def run(version, prompt, cname, ft_m, b_m, uname, weighting, snaps_mode):
        models = [ft_m, b_m]
        sn = common_snaps(arms_raw, version, models, prompt, v4_snap1_only=(snaps_mode == "snap1"))
        if version == "v5" and snaps_mode == "snap1":
            sn = [1] if (all(1 in arms_raw.get((version, m, prompt), {}) for m in models)) else []
        if not sn:
            return None, []
        u, m = frame(uname, sn)
        r = fb.paired_contrast(arms[(version, ft_m, prompt)], arms[(version, b_m, prompt)], u, sn, m, SM, weighting, originals_only=(uname == "originals"))
        return r, sn
    for version in ("v5", "v4"):
        for prompt in PROMPTS:
            for cname, ft_m, b_m in CONTRASTS:
                for uname in U:
                    for weighting in fb.WEIGHTINGS:
                        if uname == "originals" and weighting == "row_weighted":
                            continue
                        for mode in ("all", "snap1"):
                            if version == "v4" and mode == "all":
                                continue
                            r, sn = run(version, prompt, cname, ft_m, b_m, uname, weighting, mode)
                            key = f"{version}|{prompt}|{cname}|{uname}|{weighting}|{mode}"
                            if r is None:
                                R[key] = None; continue
                            R[key] = dict(r, snapshots=sn)
                            if weighting == "family_equal" and mode == ("all" if version == "v5" else "snap1"):
                                u = U[uname].restrict(sn)
                                nrows = int(u.rows_per_family(set(sn)).sum()) if uname != "originals" else len(all_fams) * len(sn)
                                nfam = len(u)
                                cov.append(dict(version=version, prompt=prompt, contrast=cname, split=uname, snapshots=sn, rows=nrows,
                                                families_with_rows=nfam, universe_families=len(U[uname]), eval_seeds=5, original_replicates=len(sn) * 5,
                                                cells=[arms_raw[(version, m, prompt)][s]["name"] for m in (ft_m, b_m) for s in sn]))
    # version change in the diff-in-gains, inside the SAME draws, on the same rows (snapshot 1), both weightings
    V = {}
    for prompt in PROMPTS:
        for cname, ft_m, b_m in CONTRASTS:
            for uname in U:
                if uname == "originals":
                    continue
                for weighting in fb.WEIGHTINGS:
                    if not all((v, m, prompt) in arms and 1 in arms[(v, m, prompt)].cells for v in ("v4", "v5") for m in (ft_m, b_m)):
                        continue
                    uu, mm = frame(uname, [1])
                    d = {v: fb.contrast_draws(arms[(v, ft_m, prompt)], arms[(v, b_m, prompt)], uu, [1], mm, SM, weighting) for v in ("v4", "v5")}
                    pt = {v: R[f"{v}|{prompt}|{cname}|{uname}|{weighting}|snap1"] for v in ("v4", "v5")}
                    V[f"{prompt}|{cname}|{uname}|{weighting}"] = {
                        "v5_minus_v4_variations_gain": fb.summarize(d["v5"]["variations_gain"] - d["v4"]["variations_gain"], (pt["v5"]["variations_gain"][0] - pt["v4"]["variations_gain"][0]) / 100),
                        "v5_minus_v4_diff_in_gains": fb.summarize(d["v5"]["diff_in_gains"] - d["v4"]["diff_in_gains"], (pt["v5"]["diff_in_gains"][0] - pt["v4"]["diff_in_gains"][0]) / 100)}
    # naive row-wise intervals (comparison only), v5 eric_train, snapshots in common
    RW = {}
    for cname, ft_m, b_m in CONTRASTS:
        sn = common_snaps(arms_raw, "v5", [ft_m, b_m], "eric_train")
        for uname in ("rewritten", "rewritten + rest"):
            n, nf, ci_g, ci_d = rowwise_interval(arms[("v5", ft_m, "eric_train")], arms[("v5", b_m, "eric_train")], U[uname], set(sn), SM)
            fe = R[f"v5|eric_train|{cname}|{uname}|row_weighted|all"]
            RW[f"{cname}|{uname}"] = dict(rows=n, families=nf, snapshots=sn, rowwise_var_gain_ci=[float(x) for x in ci_g], rowwise_diff_ci=[float(x) for x in ci_d],
                                         family_var_gain=fe["variations_gain"], family_diff=fe["diff_in_gains"])
    meta_fp = out["meta"]["draw_fingerprints"]; meta_fp.update(fp)
    out["results"] = R; out["v5_minus_v4"] = V; out["rowwise_comparison"] = RW; out["coverage"] = cov
    os.makedirs(a.out_dir, exist_ok=True)
    json.dump(out, open(os.path.join(a.out_dir, "family_bootstrap_results.json"), "w"), indent=1, default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o))
    open(os.path.join(a.out_dir, "FAMILY_BOOTSTRAP_TABLES.md"), "w").write(render(out, arms_raw, U))
    print("wrote", a.out_dir)


def render(out, arms_raw, U):
    R, V, RW, cov, meta = out["results"], out["v5_minus_v4"], out["rowwise_comparison"], out["coverage"], out["meta"]
    fr = meta["families_rows"]
    covx = {(c["version"], c["prompt"], c["contrast"], c["split"]): c for c in cov}
    L = []; p = L.append
    SPL = [x[0] for x in SPLIT_SETS]
    def get(version, prompt, cname, uname, weighting="family_equal", mode=None):
        mode = mode or ("all" if version == "v5" else "snap1")
        return R.get(f"{version}|{prompt}|{cname}|{uname}|{weighting}|{mode}")
    def gains_cell(r, kind):
        if r is None: return "pending"
        return fmt_cell(r, kind == "var")
    def diff_cell(r):
        if r is None: return "pending"
        return f"originals Δ {r['originals_gain'][0]:+.1f} → variations Δ {r['variations_gain'][0]:+.1f} (difference in gains {f3(r['diff_in_gains'])} pts)"
    def snaps_txt(r):
        return ",".join(map(str, r["snapshots"])) if r else "none"
    p("# Family-clustered intervals for v4 and v5 (generated by src/family_bootstrap_report.py; do not edit by hand)\n")
    p("## TL;DR\n")
    p("- Every interval below resamples whole original-problem families (year, id). A drawn family brings all its variants across all snapshots, the same family draws and the same eval-seed draws are used for every arm, prompt and version, and each gain is computed inside the draw. A row-wise interval on pooled snapshots would be too narrow (table 7); the earlier scripts resampled problem slots and were not row-wise, but they drew seeds separately per arm and did not compute the difference in gains inside one draw against same-family originals (see the audit file).")
    p(f"- Actual sizes (all five snapshots): rewritten {fr['rewritten']['rows_all_snapshots']} rows from {fr['rewritten']['families']} families (rows per family to number of families: {fr['rewritten']['multiplicity_rows_to_families']}); rewritten + rest {fr['rewritten + rest']['rows_all_snapshots']} rows from {fr['rewritten + rest']['families']} families; renamed (its own split, never merged) {fr['renamed']['rows_all_snapshots']} rows from {fr['renamed']['families']} families; originals {fr['originals']['families']} problems.")
    for cname, _f, _b in CONTRASTS:
        r = [get("v5", "eric_train", cname, u) for u in SPL]
        if all(r):
            p(f"- v5, training-template prompt, {cname} minus base (snapshots {snaps_txt(r[0])}): variations gain on rewritten {f3(r[0]['variations_gain'])} pts, rewritten + rest {f3(r[1]['variations_gain'])} pts, renamed {f3(r[2]['variations_gain'])} pts; originals gain {f3(get('v5','eric_train',cname,'originals')['originals_gain'])} pts. Difference in gains on rewritten {f3(r[0]['diff_in_gains'])} pts.")
    def listed(prompt, weighting):
        """The 9 primary reported cells: 3 contrasts × 3 splits (rewritten, rewritten + rest, renamed), mode=all."""
        out = []
        for cname, _f, _b in CONTRASTS:
            for u in SPL:
                r = get("v5", prompt, cname, u, weighting)
                if r and "diff_in_gains" in r:
                    out.append((cname, u, r))
        return out
    def n_excl0(cells):
        return sum(1 for _c, _u, r in cells if r["diff_in_gains"][2] < 0)
    fe = listed("eric_train", "family_equal")
    rw = listed("eric_train", "row_weighted")
    praw = listed("p_raw", "family_equal")
    harn = listed("harness_exact", "family_equal")
    p(f"- Difference in gains, training-template prompt, family-equal weighting (primary): below zero with the 95% interval excluding zero in {n_excl0(fe)} of {len(fe)} v5 cells. That is all three reported splits (rewritten, rewritten + rest, and renamed) × all three contrasts (7B L, 14B L snapshot 1, ck800). An earlier wording said 12 cells and named only rewritten and rewritten + rest (which is 6, not 12). That 12 was a filter bug: the key test `|all` in the result name also matched the unreported `all variations` split and its snapshot-1 copy, and it dropped renamed. It did not count other prompts or the row-weighted table.")
    p("- The nine training-template, family-equal cells (difference in gains, pts):")
    for cname, u, r in fe:
        p(f"  - {cname}, {u} (snapshots {snaps_txt(r)}): {f3(r['diff_in_gains'])}")
    p(f"- Same nine cells, row-weighted sensitivity: also {n_excl0(rw)} of {len(rw)} exclude zero (values in table 5). Other prompts, family-equal, same nine-cell grid, snapshot 1 only: p_raw {n_excl0(praw)} of {len(praw)} (14B L rewritten {f3(get('v5','p_raw','14B L','rewritten')['diff_in_gains'])} and 14B L rewritten + rest {f3(get('v5','p_raw','14B L','rewritten + rest')['diff_in_gains'])}; the other seven intervals include zero); harness_exact {n_excl0(harn)} of {len(harn)} (every interval includes zero).")
    ws = [(RW[k]["rowwise_var_gain_ci"][1] - RW[k]["rowwise_var_gain_ci"][0], RW[k]["family_var_gain"][2] - RW[k]["family_var_gain"][1]) for k in RW if len(RW[k]["snapshots"]) > 1]
    p(f"- Where several snapshots of a family are pooled (7B L and ck800, snapshots 1 to 5), a naive row-wise interval is narrower than the family-clustered one by a factor of {min(b/a for a,b in ws):.2f} to {max(b/a for a,b in ws):.2f} in width (family-clustered divided by row-wise, same estimator, table 7). With snapshot 1 only (14B L) each family has one row, so the two units coincide and the intervals differ only by Monte Carlo noise.")
    p("- Data present now: all 15 v5 first-snapshot cells, all 16 v5 snapshot 2 to 5 cells (training-template prompt, 7B, 7B L, 14B, ck800; no 14B L, as preregistered), the 5 v4 4-shot cells and the 20 A12 v4 cells. Nothing is pending. Prompts p_raw and harness_exact exist for snapshot 1 only.")
    p("\n## Definitions\n")
    for t in [
        "**Family**: one original problem, keyed by (year, id). All its variants (one per variation snapshot, 1 to 5) belong to it. The bootstrap resamples families, never single rows.",
        "**Snapshot**: one of the five variation sets of a dataset version (variation field 1 to 5). A family has at most one row per snapshot.",
        "**Split** (v5 labels, applied to the same row keys for v4 so versions are comparable): rewritten = genuinely regenerated variants; rest = other changed variants; renamed = rename-only or small constant changes (kept separate, never merged into rewritten or rest); rewritten + rest = the two together (388 rows).",
        "**Eval seed**: one of the five decoding seeds, 0 to 4 (per-request seeds, AMENDMENT 14). Each draw also resamples the five seeds with replacement; the same seed draw is used by every cell.",
        "**Accuracy**: exact match of the boxed answer, in percent, averaged as described under Weighting.",
        "**Gain**: fine-tuned accuracy minus base accuracy, in percentage points (pts). The pair is 7B L against base 7B, 14B L against base 14B, ck800 against base 14B.",
        "**Difference in gains**: variations gain minus originals gain, where the originals are the originals of the same drawn families scored with the same drawn seeds. Negative means the fine-tune helped the originals more than the variations.",
        "**Weighting, primary (family-equal)**: the mean over a family's rows and drawn seeds is taken first, then the mean over drawn families, so every family counts once whatever its number of variants (1 to 5). **Weighting, sensitivity (row-weighted)**: every variant row counts once, so a family with 5 variants weighs 5 times a family with 1; originals get the same family weights. Families with no row at the scored snapshots drop out.",
        "**Interval**: 95% percentile interval over 10,000 draws, fixed RNG seed 20261205. Draw fingerprints are in the JSON output.",
        "**Cell format**: X% → Y% (Δ +Z pts [lo, hi]) reads base accuracy, then fine-tuned accuracy, then the gain with its interval.",
        "**Snapshots used**: a contrast uses the snapshots scored for both of its arms, and the originals are averaged over those snapshots' original runs (more replicates of the same originals). v4 has snapshot 1 only. Version comparisons (table 4) use snapshot 1 for both versions."]:
        p("- " + t)
    p("\n## Table 1. Originals (100 problems; originals text is identical in v4 and v5)\n")
    p("| contrast | run set | " + " | ".join(PROMPTS) + " |"); p("|---|---|---|---|---|")
    for cname, _f, _b in CONTRASTS:
        for ver, lab in (("v5", "v5 runs"), ("v4", "v4 runs (snapshot 1)")):
            cells = []
            for pr in PROMPTS:
                r = get(ver, pr, cname, "originals")
                cells.append(gains_cell(r, "orig") + (f" [snapshots {snaps_txt(r)}]" if r and ver == "v5" else ""))
            p(f"| {cname} | {lab} | " + " | ".join(cells) + " |")
    p("\nThe v4 and v5 originals rows differ only by decoding nondeterminism between separate runs.\n")
    p("## Table 2. Variations, v5, family-equal weighting (primary)\n")
    p("| contrast | split (rows, families at the scored snapshots, training-template prompt) | " + " | ".join(PROMPTS) + " |"); p("|---|---|---|---|---|")
    for cname, _f, _b in CONTRASTS:
        for u in SPL:
            c = covx.get(("v5", "eric_train", cname, u))
            lab = f"{u} ({c['rows']} rows, {c['families_with_rows']} families)" if c else u
            p(f"| {cname} | {lab} | " + " | ".join(gains_cell(get("v5", pr, cname, u), "var") + (f" [snapshots {snaps_txt(get('v5', pr, cname, u))}]" if pr == "eric_train" and get('v5', pr, cname, u) else "") for pr in PROMPTS) + " |")
    p("\nFor p_raw and harness_exact only snapshot 1 is scored, so the rows and families there are those of snapshot 1 (table 6).\n")
    p("## Table 3. Difference in gains, v5, family-equal weighting (primary)\n")
    p("| contrast | split | " + " | ".join(PROMPTS) + " |"); p("|---|---|---|---|---|")
    for cname, _f, _b in CONTRASTS:
        for u in SPL:
            p(f"| {cname} | {u} | " + " | ".join(diff_cell(get("v5", pr, cname, u)) for pr in PROMPTS) + " |")
    p("\n## Table 4. v4 against v5 on the same rows and the same draws (snapshot 1 only, family-equal weighting)\n")
    p("Each cell: difference in gains for v4, for v5, and the change v5 minus v4 computed inside each draw.\n")
    p("| contrast | split | " + " | ".join(PROMPTS) + " |"); p("|---|---|---|---|---|")
    for cname, _f, _b in CONTRASTS:
        for u in SPL:
            cells = []
            for pr in PROMPTS:
                r4, r5, v = get("v4", pr, cname, u), get("v5", pr, cname, u, mode="snap1"), V.get(f"{pr}|{cname}|{u}|family_equal")
                cells.append("pending" if not (r4 and r5 and v) else f"v4 {f3(r4['diff_in_gains'])}; v5 {f3(r5['diff_in_gains'])}; v5 minus v4 {f3(v['v5_minus_v4_diff_in_gains'])}")
            p(f"| {cname} | {u} | " + " | ".join(cells) + " |")
    p("\n## Table 5. Sensitivity, row-weighted (every variant row counts once), v5, all scored snapshots\n")
    p("Cell: variations gain, then difference in gains, each with its interval, in pts.\n")
    p("| contrast | split | " + " | ".join(PROMPTS) + " |"); p("|---|---|---|---|---|")
    for cname, _f, _b in CONTRASTS:
        for u in SPL:
            cells = []
            for pr in PROMPTS:
                r = get("v5", pr, cname, u, "row_weighted")
                cells.append("pending" if not r else f"variations gain {f3(r['variations_gain'])}; difference in gains {f3(r['diff_in_gains'])}")
            p(f"| {cname} | {u} | " + " | ".join(cells) + " |")
    p("\n## Table 6. Coverage: actual rows, families and seeds behind every cell\n")
    p("| version | prompt | contrast | split | snapshots scored in both arms | scored rows (originals row: original runs, problems times snapshots) | families with rows (the resampling frame) | families in the split across all five snapshots | eval seeds | original replicates per problem and arm |"); p("|---|---|---|---|---|---|---|---|---|---|")
    for c in cov:
        p(f"| {c['version']} | {c['prompt']} | {c['contrast']} | {c['split']} | {','.join(map(str, c['snapshots']))} | {c['rows']} | {c['families_with_rows']} | {c['universe_families']} | {c['eval_seeds']} | {c['original_replicates']} |")
    p("\n## Table 7. Why row-wise intervals were wrong: same estimator, rows resampled singly against families resampled whole (v5, training-template prompt, row-weighted)\n")
    p("| contrast | split | rows | families | variations gain, row-wise interval | variations gain, family-clustered interval | width ratio (family over row-wise) |"); p("|---|---|---|---|---|---|---|")
    for k, v in RW.items():
        c, u = k.split("|")
        a, b = v["rowwise_var_gain_ci"], v["family_var_gain"]
        p(f"| {c} | {u} | {v['rows']} | {v['families']} | {v['family_var_gain'][0]:+.1f} [{a[0]:+.1f}, {a[1]:+.1f}] | {b[0]:+.1f} [{b[1]:+.1f}, {b[2]:+.1f}] | {(b[2]-b[1])/(a[1]-a[0]):.2f} |")
    p("\nNote: when a cell scores snapshot 1 only, each family has exactly one row, so resampling rows and resampling families are the same operation and the two intervals differ only by Monte Carlo noise; the clustering matters when several snapshots of one family are pooled. Each family-clustered draw uses the families that have rows at the scored snapshots (frame restricted to what was scored).")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    main()
