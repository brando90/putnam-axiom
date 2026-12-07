#!/usr/bin/env python3
"""A15 rescore: render analysis.json (from a15_analyze.py, unchanged) as separate Originals and Variations tables, each cell
'X% -> Y% (Δ +Z pts [lo, hi])' = base exact match -> fine-tuned exact match (paired two-level bootstrap gain, 95%, 10,000 draws),
plus length tables (median output tokens, cap-hit) versus base. Usage: a15_tables.py analysis.json [out.md]"""
import json, sys
A = json.load(open(sys.argv[1]))
C = A["cells"]
ARMS = {"S": "S (short official solutions, training-template prompt)", "C": "C (short official solutions, 4-shot-harness prompt)"}
CK = [("e1", "epoch 1"), ("mid", "epoch 15"), ("stop", "epoch 30")]
FMT = {"eric_train": "training-text prompt (the fine-tuning format cut at 'Solution:')", "p_raw": "Eric's 0-shot P prompt", "harness": "4-shot harness prompt"}
SETS = {"Originals": ("orig_all", "orig_nodemo"), "Variations": ("var_all", "var_clean")}


def cell(e, s, g="raw"):
    x = e[s][g]; b = x["em"]["est"]; gb = x.get("gain_vs_base")
    if not gb: return f"{b:.1f}%"
    return f"{b - gb['est']:.1f}% → {b:.1f}% (Δ {gb['est']:+.1f} pts [{gb['lo']:+.1f}, {gb['hi']:+.1f}])"


out = []
for T in (2048, 8192):
    for fmt in ("eric_train", "p_raw", "harness"):
        key = f"{fmt}@T{T}"
        if key not in C.get("base", {}): continue
        for setname, (sA, sB) in SETS.items():
            if setname == "Originals" and fmt == "harness": subsets = [(sA, "all 100 originals"), (sB, "97 originals without the three 1965 problems that sit inside the 4-shot demonstrations")]
            elif setname == "Variations": subsets = [(sA, "all 100 variations (set 1)"), (sB, "67 clean variations (not near-copies, not the 1970_A6 leak, not a 1965 demonstration problem)")]
            else: subsets = [(sA, "all 100 originals")]
            for s, desc in subsets:
                out += [f"\n### {setname}: {desc}; {FMT[fmt]}; max {T} tokens (raw grader)", "", "| arm | " + " | ".join(l for _, l in CK) + " |", "|---|---|---|---|"]
                for arm, aname in ARMS.items():
                    row = []
                    for ck, _ in CK:
                        e = C.get(f"{arm}_{ck}", {}).get(key)
                        row.append(cell(e, s) if e else "not scored")
                    out.append(f"| {aname} | " + " | ".join(row) + " |")
out += ["\n## Output length versus base (median output tokens; cap-hit = share of outputs that hit the token limit)", "", "| prompt, limit | set | base | S epoch 30 | C epoch 30 |", "|---|---|---|---|---|"]
for T in (2048, 8192):
    for fmt in ("eric_train", "p_raw", "harness"):
        key = f"{fmt}@T{T}"
        if key not in C.get("base", {}): continue
        for s in ("orig_all", "orig_nodemo", "var_all"):
            if fmt != "harness" and s == "orig_nodemo": continue
            row = []
            for c in ("base", "S_stop", "C_stop"):
                e = C.get(c, {}).get(key)
                row.append(f"{e[s]['length']['median']:.0f} tok, cap-hit {100*e[s]['length']['cap_hit']:.0f}%" if e else "not scored")
            out.append(f"| {fmt}, {T} | {s} | " + " | ".join(row) + " |")
out += ["\n## Cut grader (stop at a copied demonstration or a new 'Problem:' header) on the 4-shot prompt", "", "| set | arm | epoch 30 |", "|---|---|---|"]
for s in ("orig_nodemo", "var_all", "var_clean"):
    for arm in ("S", "C"):
        e = C.get(f"{arm}_stop", {}).get("harness@T2048")
        if e: out.append(f"| {s} | {arm} | {cell(e, s, 'cut')} |")
out += ["\n## Floors", "", f"Always-\\boxed{{0}} floor: {json.dumps(A['boxed0_floor_pct'])}", "", "Set sizes: " + json.dumps(A["sets"])]
txt = "\n".join(out) + "\n"
if len(sys.argv) > 2: open(sys.argv[2], "w").write(txt)
print(txt)
