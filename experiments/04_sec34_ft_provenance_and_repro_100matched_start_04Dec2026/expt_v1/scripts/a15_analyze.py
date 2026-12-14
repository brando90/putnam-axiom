#!/usr/bin/env python3
"""PREREG_AMENDMENT_15 analysis (frozen with the amendment, before any A15 score exists).
For each fine-tuned cell vs base, per format and max-tokens: exact match on the decision sets, the paired fine-tune-minus-base gain with a
two-level bootstrap (10,000 draws; each draw resamples problems AND eval seeds with replacement, AMENDMENT 14), under two graders
(raw = the historical grader on the stopped text; cut = the same grader after cutting a copied demonstration / new problem, the run-on fix),
length distribution and cap-hit rate, run-on rate, output similarity to the official solution and to the arm's training target, the
always-\\boxed{0} floor, and the section-4 decision rule. Writes <out>/analysis.json and <out>/analysis.md."""
from __future__ import annotations
import argparse, difflib, json, re, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import a15_common as C  # noqa: E402
eg = C.eg
DEMO_IDS = {"1965_A1", "1965_A2", "1965_B1"}  # inside the 4-shot prompt; excluded from every 4-shot decision denominator
LEAK = {"1970_A6"}  # D3: byte-identical variation in set 1
RUNON = re.compile(r"\n\s*(?:\*\*|#+\s*)?(?:Problem|Question)(?:\s*\d+)?\s*[:.]", re.I)


def cutter():
    heads = [s["problem"].strip()[:60] for s in eg.load_fewshot()]
    def cut(t: str) -> str:
        pos = [m.start() for m in [RUNON.search(t)] if m] + [t.find(h) for h in heads if t.find(h) > 0]
        return t[: min(pos)] if pos else t
    return cut


def var_classes(snap: str) -> dict:
    orig = {r["id"]: r for r in eg.load_split(C.MATCHED, None)}
    out = {}
    for r in eg.load_split(C.VARS, snap):
        o = orig[r["id"]]
        ratio = difflib.SequenceMatcher(None, o["problem"], r["problem"]).ratio()
        ca = C.gold(r["solution"]) != C.gold(o["solution"])
        out[r["id"]] = "near_copy" if ratio >= 0.95 else ("changed_answer" if ca else "rest")
    return out


_CACHE = {}


def load(d: Path, cell: str, fmt: str, T: int):
    if (cell, fmt, T) in _CACHE:
        return _CACHE[(cell, fmt, T)]
    recs = _CACHE[(cell, fmt, T)] = {}
    for f in sorted(d.glob(f"{cell}__{fmt}__T{T}__seed*.jsonl")):
        for line in open(f):
            r = json.loads(line); recs[(r["split"], r["id"], int(r["seed"]))] = r
    return recs


def matrix(recs, split, ids, seeds, key):
    return np.array([[float(key(recs[(split, i, s)])) for s in seeds] for i in ids])


def boot2(Mc, Mb, n=10000):
    rng = np.random.default_rng(15)
    D = (Mc - Mb) if Mb is not None else Mc
    I, S = D.shape
    est = D.mean() * 100
    draws = np.empty(n)
    for k in range(n):
        ii = rng.integers(0, I, I); ss = rng.integers(0, S, S)
        draws[k] = D[np.ix_(ii, ss)].mean() * 100
    lo, hi = np.percentile(draws, [2.5, 97.5])
    return {"est": round(float(est), 2), "lo": round(float(lo), 2), "hi": round(float(hi), 2), "n_items": I, "n_seeds": S}


def lens(recs, split, ids, seeds):
    n = np.array([recs[(split, i, s)]["n_tokens"] for i in ids for s in seeds])
    cap = np.mean([recs[(split, i, s)]["finish_reason"] == "length" for i in ids for s in seeds])
    return {"median": float(np.median(n)), "p25": float(np.percentile(n, 25)), "p75": float(np.percentile(n, 75)),
            "p90": float(np.percentile(n, 90)), "cap_hit": round(float(cap), 4)}


def sim(a: str, b: str) -> float:
    return difflib.SequenceMatcher(None, a.strip()[:3000], b.strip()[:3000], autojunk=False).ratio()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--eval-dir", type=Path, required=True)
    p.add_argument("--base-cell", default="base")
    p.add_argument("--cells", nargs="+", required=True, help="e.g. L_e1 L_stop S_stop P_stop C_stop; arm = text before the first _")
    p.add_argument("--rows-dir", type=Path, required=True, help="arm{K}_rows.jsonl from a15_build.py (training targets)")
    p.add_argument("--formats", nargs="+", default=["eric_train", "p_raw", "harness"])
    p.add_argument("--T", type=int, nargs="+", default=[2048, 8192])
    p.add_argument("--snap", default="1")
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--draws", type=int, default=10000)
    a = p.parse_args()
    cut = cutter(); U = C.utils()
    orig = {r["id"]: r for r in eg.load_split(C.MATCHED, None)}
    var = {r["id"]: r for r in eg.load_split(C.VARS, a.snap)}
    vc = var_classes(a.snap)
    O_all = sorted(orig); O_nodemo = [i for i in O_all if i not in DEMO_IDS]
    V_all = sorted(var); V_noleak = [i for i in V_all if i not in LEAK]
    V_clean = [i for i in V_all if vc[i] != "near_copy" and i not in LEAK and i not in DEMO_IDS]
    sets = {"orig_all": ("original", O_all), "orig_nodemo": ("original", O_nodemo), "var_all": ("variation", V_all),
            "var_noleak": ("variation", V_noleak), "var_clean": ("variation", V_clean)}
    for c in ("near_copy", "changed_answer", "rest"):
        sets[f"var_{c}"] = ("variation", [i for i in V_all if vc[i] == c])
    box0 = {k: round(100 * float(np.mean([C.correct("\\boxed{0}", C.gold((orig if sp == "original" else var)[i]["solution"])) for i in ids])), 2)
            for k, (sp, ids) in sets.items()}
    targets = {}
    for f in a.rows_dir.glob("arm*_rows.jsonl"):
        arm = f.name[3:].split("_")[0]
        targets[arm] = {}
        for l in open(f):
            r = json.loads(l); targets[arm][r["id"]] = r["completion"]
    res = {"sets": {k: len(v[1]) for k, v in sets.items()}, "boxed0_floor_pct": box0, "cells": {}}
    def cutgrade(r):  # cached per record: the harness grader is slow
        if "_cut_em" not in r:
            r["_cut_em"] = U.process_results({"answer": r["gold_answer"]}, [cut(r["output"])])["exact_match"]
        return r["_cut_em"]
    graders = {"raw": lambda r: r["exact_match"], "cut": cutgrade}
    for T in a.T:
        for fmt in a.formats:
            B = load(a.eval_dir, a.base_cell, fmt, T)
            for cell in [a.base_cell] + a.cells:
                R = load(a.eval_dir, cell, fmt, T)
                if not R:
                    continue
                seeds = sorted({k[2] for k in R} & ({k[2] for k in B} if B else {k[2] for k in R}))
                e = res["cells"].setdefault(cell, {}).setdefault(f"{fmt}@T{T}", {"seeds": seeds})
                arm = cell.split("_")[0]
                for sname, (sp, ids) in sets.items():
                    ids = [i for i in ids if all((sp, i, s) in R for s in seeds)]
                    for g, key in graders.items():
                        Mc = matrix(R, sp, ids, seeds, key)
                        e.setdefault(sname, {})[g] = {"em": boot2(Mc, None, a.draws)}
                        if cell != a.base_cell and B:
                            e[sname][g]["gain_vs_base"] = boot2(Mc, matrix(B, sp, ids, seeds, key), a.draws)
                    e[sname]["length"] = lens(R, sp, ids, seeds)
                    e[sname]["runon_rate"] = round(float(np.mean([cut(R[(sp, i, s)]["output"]) != R[(sp, i, s)]["output"] for i in ids for s in seeds])), 4)
                    s0 = seeds[0]
                    src = orig if sp == "original" else var
                    e[sname]["sim_official_median"] = round(float(np.median([sim(R[(sp, i, s0)]["output"], src[i]["solution"]) for i in ids])), 4)
                    if arm in targets:  # variations are compared with their ORIGINAL's training target
                        xs = [sim(R[(sp, i, s0)]["output"], targets[arm][i]) for i in ids if i in targets[arm]]
                        e[sname]["sim_target_median"] = round(float(np.median(xs)), 4) if xs else None
    res["decisions"] = {c: decide(res["cells"], c, a.base_cell) for c in a.cells if c.endswith("_stop")}
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "analysis.json").write_text(json.dumps(res, indent=1) + "\n")
    lines = ["| cell | format@T | set | grader | EM | gain vs base [95% CI] | median tok | cap-hit | run-on |", "|---|---|---|---|---|---|---|---|---|"]
    for cell, d in res["cells"].items():
        for ft, e in d.items():
            for sname in ("orig_all", "orig_nodemo", "var_clean", "var_all"):
                for g in ("raw", "cut"):
                    x = e[sname][g]; gb = x.get("gain_vs_base")
                    lines.append(f"| {cell} | {ft} | {sname} | {g} | {x['em']['est']} | " + (f"{gb['est']:+.1f} [{gb['lo']:+.1f}, {gb['hi']:+.1f}]" if gb else "-")
                                 + f" | {e[sname]['length']['median']:.0f} | {e[sname]['length']['cap_hit']:.2f} | {e[sname]['runon_rate']:.2f} |")
    (a.out / "analysis.md").write_text("\n".join(lines) + "\n\nDecisions: " + json.dumps(res["decisions"], indent=1) + "\n")
    print(json.dumps(res["decisions"], indent=1))


def decide(cells, cell, base):
    """Section 4 of PREREG_AMENDMENT_15. Every interval condition must hold under BOTH graders (raw and cut)."""
    d = cells.get(cell, {})
    h2, et, h8, b8 = d.get("harness@T2048"), d.get("eric_train@T2048"), d.get("harness@T8192"), cells.get(base, {}).get("harness@T8192")
    if not (h2 and et):
        return {"verdict": "pending"}
    L = h2["orig_nodemo"]["length"]
    length2048 = L["median"] >= 1500 or L["cap_hit"] >= 0.25
    length8192 = None if not (h8 and b8) else all(x["orig_nodemo"]["length"]["median"] >= 1500 and x["orig_nodemo"]["length"]["cap_hit"] < 0.5 for x in (h8, b8))
    G = lambda e, s, g: e[s][g]["gain_vs_base"]
    tt = all(G(et, "orig_all", g)["lo"] > 20 for g in ("raw", "cut"))
    fs_pos = all(G(h2, "orig_nodemo", g)["lo"] > 0 for g in ("raw", "cut"))
    fs_small = all(G(h2, "orig_nodemo", g)["hi"] < 5 for g in ("raw", "cut"))
    vclean = all(G(h2, "var_clean", g)["hi"] <= 5 for g in ("raw", "cut"))
    if not (length2048 and length8192 is not False):
        v = "inconclusive_length_manipulation_failed"
    elif tt and fs_pos and vclean:
        v = "support"
    elif tt and fs_small:
        v = "falsify"
    else:
        v = "inconclusive"
    return {"verdict": v, "length2048": length2048, "length8192": length8192, "train_template_gain_gt20": tt,
            "fourshot_orig_gain_gt0": fs_pos, "fourshot_orig_gain_lt5": fs_small, "fourshot_varclean_gain_le5": vclean}


if __name__ == "__main__":
    main()
