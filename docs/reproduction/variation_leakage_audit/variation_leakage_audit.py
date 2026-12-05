#!/usr/bin/env python3
"""Read-only audit: are the Putnam-AXIOM 'variations' really different from their originals?
Usage: python3 variation_leakage_audit.py REPO_ROOT [HF_PARQUET_DIR] OUT_DIR
Compares every variation set in the repo (and optionally the published HF parquet / kaifronsdal JSON) with Putnam_AXIOM_Original_v3.json.
Writes OUT_DIR/items.csv and prints the counts used in docs/reproduction/VARIATION_LEAKAGE_AUDIT.md. Never writes into REPO_ROOT."""
import csv, json, re, subprocess, sys, collections, os
REPO, HF, OUT = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else None), sys.argv[3]
os.makedirs(OUT, exist_ok=True)
ws = lambda s: re.sub(r"\s+", " ", s).strip()
nums = lambda s: re.findall(r"\d+(?:\.\d+)?", re.sub(r"\\\[|\\\]", "", s))
def boxed(sol):
    i = sol.rfind("\\boxed{")
    if i < 0: return None
    j, d = i + 7, 1
    while j < len(sol) and d:
        d += (sol[j] == "{") - (sol[j] == "}"); j += 1
    return ws(sol[i + 7:j - 1]) if d == 0 else None
def lev(a, b):
    if len(a) < len(b): a, b = b, a
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1): cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]
O3 = {r["id"]: r for r in json.load(open(f"{REPO}/data/Putnam_AXIOM_Original_v3.json"))}
git = lambda *a: subprocess.check_output(["git", "-C", REPO, *a])
def analyze(name, V):
    rows = []
    for r in V:
        k = f"{r['year']}_{r['id']}"; o = O3[k]
        p_same = ws(r["problem"]) == ws(o["problem"]); d = 0 if p_same else lev(ws(r["problem"]), ws(o["problem"]))
        bv, bo = boxed(r["solution"]), boxed(o["solution"])
        rows.append(dict(dataset=name, set=str(r["variation"]), item=k, type=r.get("type", ""), problem_identical=int(p_same),
            solution_identical=int(ws(r["solution"]) == ws(o["solution"])), problem_lev=d, answer_identical=int(bv is not None and bv == bo),
            numbers_unchanged=int(nums(r["problem"]) == nums(o["problem"]))))
    return rows
def summ(rows):
    n = len(rows); g = lambda f: sum(1 for r in rows if f(r))
    return dict(n=n, identical=g(lambda r: r["problem_identical"]),
        sol_identical_problem_differs=g(lambda r: r["solution_identical"] and not r["problem_identical"]),
        lev_le2=g(lambda r: 0 < r["problem_lev"] <= 2), lev_le5=g(lambda r: 0 < r["problem_lev"] <= 5),
        answer_identical=g(lambda r: r["answer_identical"]), answer_and_numbers_unchanged=g(lambda r: r["answer_identical"] and r["numbers_unchanged"]))
datasets = {}
for d, nm in [("Putnam-AXIOM_Variations", "repo Variations (v1, 53 items)"), ("Putnam-AXIOM_Variations_v3", "repo Variations_v3 (71 items)"), ("Putnam-AXIOM_Variations_v4", "repo Variations_v4 @HEAD (100 items)")]:
    datasets[nm] = json.load(open(f"{REPO}/data/{d}/test.json"))
for c, nm in [("a7b9966", "Variations_v4 @a7b9966 (Jan 31 2025, 'fix boxing')"), ("41ab6b4", "Variations_v4 @41ab6b4 (Mar 30 2025, regenerated)")]:
    datasets[nm] = json.loads(git("show", f"{c}:data/Putnam-AXIOM_Variations_v4/test.json"))
if HF:
    import pandas as pd
    hv = pd.read_parquet(f"{HF}/icml522_variations.parquet")
    datasets["HF Putnam-AXIOM/putnam-axiom-dataset-ICML-2025-522 split 'variations'"] = [
        dict(year=r.year, id=r.id, problem=r.problem, solution=r.solution, type=r.type, variation=(i % 5) + 1) for i, r in enumerate(hv.itertuples())]
    datasets["HF kaifronsdal/Putnam-AXIOM Putnam_AXIOM_Variations.json"] = json.load(open(f"{HF}/kai_var.json"))
allrows = []
for nm, V in datasets.items():
    rows = analyze(nm, V); allrows += rows; s = summ(rows)
    print(f"| {nm} | {s['n']} | {s['identical']} | {s['lev_le2']} | {s['lev_le5']} | {s['sol_identical_problem_differs']} | {s['answer_identical']} | {s['answer_and_numbers_unchanged']} |")
    per = collections.defaultdict(list)
    for r in rows:
        if r["problem_identical"]: per[r["set"]].append(r["item"])
    print("   identical by set:", dict(per))
with open(f"{OUT}/items.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(allrows[0].keys())); w.writeheader(); w.writerows(allrows)
# v4 @HEAD details
v4 = [r for r in allrows if r["dataset"].startswith("repo Variations_v4")]
t = collections.defaultdict(collections.Counter)
for r in v4:
    t[r["type"]]["n"] += 1; t[r["type"]]["answer_identical"] += r["answer_identical"]; t[r["type"]]["numbers_unchanged"] += r["numbers_unchanged"]
    t[r["type"]]["answer_and_numbers_unchanged"] += r["answer_identical"] and r["numbers_unchanged"]
print("v4 by type:", {k: dict(v) for k, v in t.items()})
print("v4 constant-type rows with unchanged numbers and answer:", [(r["set"], r["item"]) for r in v4 if r["type"] == "constant" and r["numbers_unchanged"] and r["answer_identical"]])
byitem = collections.defaultdict(list)
for r in v4:
    if 0 < r["problem_lev"] <= 2: byitem[r["item"]].append((r["set"], r["problem_lev"]))
print("v4 rows within 2 chars of original (not identical):", sum(len(v) for v in byitem.values()), {k: len(v) for k, v in byitem.items()})
print("v4 sol identical but problem differs:", [(r["set"], r["item"]) for r in v4 if r["solution_identical"] and not r["problem_identical"]])
# history of identical rows per commit
print("history:")
for c in "4e0de2e 1007e72 331ae27 07ff8d9 9f19634 ec4db0e e9216da a2c2487 ffec93c a7b9966 41ab6b4".split():
    V = json.loads(git("show", f"{c}:data/Putnam-AXIOM_Variations_v4/test.json"))
    ids = [(f"{r['year']}_{r['id']}", r["variation"]) for r in V if f"{r['year']}_{r['id']}" in O3 and ws(r["problem"]) == ws(O3[f"{r['year']}_{r['id']}"]["problem"])]
    print(f"| {c} | {len(V)} | {len(ids)} | {', '.join(f'{a} (set {b})' for a, b in ids) or 'none'} |")
a, b = [{(r["year"], r["id"], r["variation"]): r for r in json.loads(git("show", f"{c}:data/Putnam-AXIOM_Variations_v4/test.json"))} for c in ("a7b9966", "41ab6b4")]
print("rows whose problem text differs a7b9966 -> 41ab6b4:", sum(ws(a[k]["problem"]) != ws(b[k]["problem"]) for k in a), "of", len(a))
