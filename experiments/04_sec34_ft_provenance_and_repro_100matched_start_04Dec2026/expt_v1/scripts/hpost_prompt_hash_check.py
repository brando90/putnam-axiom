"""Check T6(b): does the prompt_sha recorded in the A10 Hpost rows equal sha1 of the harness_exact prompt?"""
import gzip, json, hashlib, sys, importlib.util
from pathlib import Path
REPO = Path(__file__).resolve().parents[4]  # repository root
X = REPO / "experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/scripts"
sys.path.insert(0, str(X))
import eval_generate as eg
import eval_run_snap as ers
# Raw A10 Hpost rows are not in the repository; point this at the directory that holds them on SNAP.
SNAP = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "results" / "a10"
samples = eg.load_fewshot()
orig = json.loads((REPO / "data/Putnam-AXIOM_Variations_v4/original.json").read_text())
var = json.loads((REPO / "data/Putnam-AXIOM_Variations_v4/test.json").read_text())
def psha_problem(p): return hashlib.sha1(p.encode()).hexdigest()[:12]
def h12(s): return hashlib.sha1(s.encode()).hexdigest()[:12]
# candidate builders
cands = {
 "harness_exact": lambda p: ers.harness_exact_prompt(p, samples),
 "reconstruction(build_prompt)": lambda p: eg.build_prompt(p, samples),
}
by_psha = {}
for r in orig:
    by_psha.setdefault(psha_problem(r["problem"]), []).append(("org", r["problem"]))
for r in var:
    by_psha.setdefault(psha_problem(r["problem"]), []).append(("var", r["problem"]))
for f in ["base7B","L-conv","base14B","L14-conv","ck800"]:
    rows=[json.loads(l) for l in gzip.open(SNAP/f"{f}__Hpost.jsonl.gz","rt")]
    res={k:0 for k in cands}; unmatched=0; amb=0
    for r in rows:
        c = by_psha.get(r["psha"])
        if not c: unmatched+=1; continue
        probs=[p for s,p in c if (s=="org")==(r["split"]=="org")] or [p for s,p in c]
        for k,fn in cands.items():
            if any(h12(fn(p))==r["prompt_sha"] for p in probs): res[k]+=1
    print(f, "rows", len(rows), "no problem match", unmatched, res)
