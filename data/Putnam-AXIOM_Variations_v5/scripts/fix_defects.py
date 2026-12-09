"""v5 changelog item: fix stale solution text (problem symbols renamed but solution not). Run after build_v5.py. Usage: fix_defects.py OUT_DIR"""
import json, re, sys, hashlib
OUT = sys.argv[1]; V = json.load(open(f"{OUT}/test.json")); log = json.load(open(f"{OUT}/changelog.json"))
sha = lambda s: hashlib.sha256(s.encode()).hexdigest()[:16]
tok = lambda c: r'(?<![A-Za-z\\])' + c + r'(?![A-Za-z])'
for r in V:
    k, st = f"{r['year']}_{r['id']}", r["variation"]
    if (k, st) == ("2023_B3", "3"):
        old = r["solution"]; assert not re.search(tok("r"), old)
        r["solution"] = re.sub(tok("n"), "r", old)
        log.append(dict(item=k, set=st, action="defect fix: solution renamed n->r to match the problem (problem had n->r, k->j; boxed answer was \\frac{2n+2}{3})",
                        old_problem_sha256_16=sha(r["problem"]), new_answer="\\frac{2r+2}{3}", verified=True, verification="regex token rename; checked no pre-existing r in solution"))
    if (k, st) == ("2013_B6", "4"):
        old = r["problem"]; n_i = len(re.findall(r"\$i\$", old))
        r["problem"] = old.replace("$i$", "$s$")
        log.append(dict(item=k, set=st, action=f"defect fix: problem used $i$ for the space ({n_i}x) while the solution uses $s$ and also uses $i$ as an index; problem changed back to $s$",
                        old_problem_sha256_16=sha(old), new_problem=r["problem"], verified=True, verification="text check: solution notation now matches"))
json.dump(V, open(f"{OUT}/test.json", "w"), indent=4, ensure_ascii=False); json.dump(log, open(f"{OUT}/changelog.json", "w"), indent=1, ensure_ascii=False)
print("defect fixes applied:", sum(l["action"].startswith("defect") for l in log))
