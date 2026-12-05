"""Monte Carlo: probability that a generator draw reproduces the ORIGINAL problem text (read-only).
Run from the repo's src/ directory (paths are relative): cd src && python3 ../docs/reproduction/variation_leakage_audit/collision_monte_carlo.py 3000
Prints sum_i p_i = expected identical problems per 100-item snapshot, and the items with p_i > 0. Results: see VARIATION_LEAKAGE_AUDIT.md."""
import json, re, random, sys, collections, importlib
sys.path.insert(0, ".")
from variations.utils import PUTNAM_VARIATIONS
ws = lambda s: re.sub(r"\s+", " ", s).strip()
O3 = {r["id"]: r for r in json.load(open("../data/Putnam_AXIOM_Original_v3.json"))}
for y in sorted({k.split("_")[0] for k in O3}):
    try: importlib.import_module(f"variations.putnam{y}")
    except Exception: pass
N = int(sys.argv[1]); random.seed(12345)
rows = []
for y, d in PUTNAM_VARIATIONS.items():
    for i, f in d.items():
        k = f"{y}_{i}"
        if k not in O3: continue
        orig = ws(O3[k]["problem"]); hit = 0; fails = 0
        gens = {p: type(g).__name__ + (f"({g.available_values})" if False else "") for p, g in f.generators.items()} if hasattr(f, "generators") else {}
        for _ in range(N):
            try: s = f.sample()
            except Exception: fails += 1; continue
            if ws(s["problem"]) == orig: hit += 1
        rows.append((k, hit / max(1, N - fails), gens))
tot = sum(p for _, p, _ in rows)
print("items", len(rows), "expected identical problems per snapshot (sum p_i):", round(tot, 3), " over 5 snapshots:", round(5 * tot, 2))
print("items with p>0:", [(k, round(p, 4), g) for k, p, g in rows if p > 0])
