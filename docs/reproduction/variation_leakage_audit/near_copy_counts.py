#!/usr/bin/env python3
"""Near-copy counts per variation set (reuses the sanity pass's metric: difflib.SequenceMatcher ratio on raw problem text, and
the harness's normalize_final_answer for 'same gold answer', as in docs/reproduction/sanity_2026-12-05/scripts/c1_data.py).
Usage: near_copy_counts.py REPO_ROOT HF_PARQUET_DIR OUT_JSON   (read-only)"""
import json, sys, difflib, importlib.util, collections
from unittest import mock
for m in ("datasets", "sympy", "sympy.parsing", "sympy.parsing.latex", "sympy.parsing.latex.errors", "lm_eval", "lm_eval.utils"):
    sys.modules[m] = mock.MagicMock()  # utils.py only needs these for the (unused here) equivalence checker
REPO, HF, OUT = sys.argv[1:4]
spec = importlib.util.spec_from_file_location("u", f"{REPO}/src/lm_evaluation_harness/tasks/putnam_axiom/utils.py"); U = importlib.util.module_from_spec(spec); spec.loader.exec_module(U)
ans = lambda s: U.normalize_final_answer(U.remove_boxed(U.last_boxed_only_string(s)))
O = {f"{r['year']}_{r['id']}": r for r in json.load(open(f"{REPO}/data/Putnam-AXIOM_Variations_v4/original.json"))}
def load_hf():
    import pandas as pd
    v = pd.read_parquet(f"{HF}/icml522_variations.parquet")
    return [dict(year=r.year, id=r.id, problem=r.problem, solution=r.solution, variation=str((i % 5) + 1)) for i, r in enumerate(v.itertuples())]
srcs = {"repo v4 test.json": json.load(open(f"{REPO}/data/Putnam-AXIOM_Variations_v4/test.json")), "HF ICML-2025-522 variations": load_hf()}
res = {}; items = {}
for nm, V in srcs.items():
    per = collections.defaultdict(list)
    for r in V:
        k = f"{r['year']}_{r['id']}"; o = O[k]
        ratio = difflib.SequenceMatcher(None, o["problem"], r["problem"]).ratio()
        try: same = ans(r["solution"]) == ans(o["solution"])
        except Exception: same = False
        per[str(r["variation"])].append((k, ratio, same))
    out = {}
    for s in sorted(per) + ["all"]:
        rows = per[s] if s != "all" else [x for v in per.values() for x in v]
        c = lambda f: sum(1 for x in rows if f(x))
        out[s] = {"n": len(rows), "ratio_eq_1": c(lambda x: x[1] == 1.0), "ratio_ge_0.95": c(lambda x: x[1] >= .95), "ratio_ge_0.90": c(lambda x: x[1] >= .90),
                  "same_answer": c(lambda x: x[2]), "same_answer_and_ge_0.95": c(lambda x: x[2] and x[1] >= .95), "same_answer_and_ge_0.90": c(lambda x: x[2] and x[1] >= .90),
                  "same_answer_and_eq_1": c(lambda x: x[2] and x[1] == 1.0)}
    res[nm] = out
    if nm.startswith("repo"):
        items = {s: sorted([(k, round(r, 3), a) for k, r, a in rows if r >= .90], key=lambda t: -t[1]) for s, rows in per.items()}
# distinct items near-copy in ALL five sets
allk = collections.Counter(k for s, rows in items.items() for k, r, a in rows if r >= .95)
res["items_ge_0.95_in_all_5_sets"] = sorted(k for k, n in allk.items() if n == 5)
res["items_ge_0.95_in_>=1_set"] = len(allk)
res["items_ge_0.90"] = {s: [t for t in rows] for s, rows in items.items()}
json.dump(res, open(OUT, "w"), indent=1)
for nm in srcs:
    print(nm)
    for s, d in res[nm].items(): print(" set", s, d)
print("items >=0.95 in all 5 sets:", len(res["items_ge_0.95_in_all_5_sets"]), res["items_ge_0.95_in_all_5_sets"]); print("items >=0.95 in >=1 set:", res["items_ge_0.95_in_>=1_set"])
