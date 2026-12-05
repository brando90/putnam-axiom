"""Render CHANGELOG.md from changelog.json (+ optional QA verdicts). Usage: make_changelog.py OUT_DIR [QA_MERGED_JSON]"""
import json, sys
OUT = sys.argv[1]; log = json.load(open(f"{OUT}/changelog.json"))
qa = {(q["item"], q["set"]): q for q in json.load(open(sys.argv[2]))} if len(sys.argv) > 2 else {}
esc = lambda s: (s or "").replace("|", "\\|").replace("\n", " ")
L = ["# Putnam-AXIOM Variations v5: CHANGELOG (old v4 row -> new v5 row)", "",
     "v4 (`data/Putnam-AXIOM_Variations_v4/`) and the Hugging Face dataset are unchanged. v5 = v4 with the rows below replaced. Scope (core, 12-05-2026): every v4 row that is >= 0.95 "
     "character-similar to its original AND keeps the original's gold answer (82 rows, incl. the 3 byte-identical ones), plus stale-solution defect fixes. "
     "Rename-only rows that still fail `src/variation_guard.py` are NOT changed yet (pending Brando's scope decision). Audit: `docs/reproduction/VARIATION_LEAKAGE_AUDIT.md`.", "",
     f"Totals: regenerated {sum(l['action'].startswith('regenerated') for l in log)}, flagged (kept from v4) {sum(l['action'].startswith('FLAGGED') for l in log)}, defect fixes {sum(l['action'].startswith('defect') for l in log)}.", "",
     "| item | set | action | old problem sha256[:16] | old answer | new answer | code verification | model QA | new problem |", "|---|---|---|---|---|---|---|---|---|"]
for l in log:
    q = qa.get((l["item"], l["set"]), {})
    qs = q.get("summary", "pending")
    L.append(f"| {l['item']} | {l['set']} | {esc(l['action'])} | `{l.get('old_problem_sha256_16','')}` | ${esc(l.get('old_answer',''))}$ | ${esc(l.get('new_answer',''))}$ | {esc(l.get('verification',''))} | {esc(qs)} | {esc(l.get('new_problem',''))} |")
open(f"{OUT}/CHANGELOG.md", "w").write("\n".join(L) + "\n"); print("wrote", len(log), "rows")
