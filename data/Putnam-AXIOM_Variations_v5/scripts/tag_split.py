"""Tag v5 rows with `split` (rewritten | renamed | rest) and `rename_only`, and write renamed_allowlist.json.
renamed = rows that still fail variation_guard (no exemptions) and were NOT rewritten in v5; each must come from a generator that
only renames letters (checked against src/variations), else this script fails. Usage: tag_split.py REPO OUT_DIR"""
import json, sys, datetime
REPO, OUT = sys.argv[1], sys.argv[2]
sys.path.insert(0, f"{REPO}/src")
import variation_guard as G
from pathlib import Path
import generate_variations as gv
from variations.utils import PUTNAM_VARIATIONS
gv.load_generators(Path(f"{REPO}/data/Putnam_AXIOM_Original_v3.json"))
V = json.load(open(f"{OUT}/test.json")); O = json.load(open(f"{OUT}/original.json")); log = json.load(open(f"{OUT}/changelog.json"))
rewritten = {(l["item"], l["set"]) for l in log if l["action"].startswith(("regenerated", "defect"))}
flagged = [(l["item"], l["set"]) for l in log if l["action"].startswith("FLAGGED")]
assert not flagged, f"unresolved flagged rows: {flagged}"
fails = {(b["item"], b["set"]): b for b in G.check(V, O)}
def rename_only_gen(item):
    y, i = item.split("_", 1); f = PUTNAM_VARIATIONS.get(y, {}).get(i)
    return f is not None and hasattr(f, "generators") and all(type(g).__name__ == "RandomVariable" for g in f.generators.values())
rows, bad = [], []
for r in V:
    key = (f"{r['year']}_{r['id']}", str(r["variation"]))
    if key in rewritten:
        r["split"], r["rename_only"], r["near_copy_kind"] = "rewritten", False, None
    elif key in fails:
        ro = rename_only_gen(key[0])
        if not ro and fails[key]["same_answer"]:
            bad.append((key, fails[key]["reasons"]))
        kind = "rename_only" if ro else "small_constant_change"
        r["split"], r["rename_only"], r["near_copy_kind"] = "renamed", ro, kind
        rows.append(dict(item=key[0], set=key[1], kind=kind, ratio=fails[key]["ratio"], same_answer=fails[key]["same_answer"]))
    else:
        r["split"], r["rename_only"], r["near_copy_kind"] = "rest", False, None
assert not bad, f"guard failures that are neither rename-only nor answer-changing: {bad}"
json.dump(V, open(f"{OUT}/test.json", "w"), indent=4, ensure_ascii=False)
json.dump(dict(
    description=("Explicit allowlist of v5 rows that still fail the similarity guard and were not rewritten: kind=rename_only (the item's generator "
                 "only renames symbols) or kind=small_constant_change (numeric constants changed and the final answer differs, but the text stays "
                 ">= 0.95 similar). They are NOT genuine variations: score and report them as the separate "
                 "'renamed' split, never pooled with 'rewritten'/'rest'. Scope decision (Brando, 12-05-2026 11:44 PT): 'fix the 85, report renamed "
                 "items as their own split.' The guard exempts a row only if it is listed here AND tagged rename_only=true; identical rows are never exempt."),
    created=datetime.date.today().isoformat(), thresholds=dict(similarity=0.95, answer_rule="near", answer_near=0.90),
    rows=rows), open(f"{OUT}/renamed_allowlist.json", "w"), indent=1)
from collections import Counter
print("splits:", Counter(r["split"] for r in V), " allowlisted items:", len({x['item'] for x in rows}), " kinds:", Counter(x["kind"] for x in rows))
print("guard with allowlist:", len(G.check(V, O, allow_rename_only=True, allowlist=G.load_allowlist(f"{OUT}/renamed_allowlist.json"))))
