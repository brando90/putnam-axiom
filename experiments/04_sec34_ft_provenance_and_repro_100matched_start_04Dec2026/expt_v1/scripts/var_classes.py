"""PREREG_AMENDMENT_14 (b): classify variation items (near-copy / changed-answer / rest) and score the always-\\boxed{0} baseline."""
import json, sys, os, difflib, importlib.util
from pathlib import Path
X = Path("/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1")
REPO = Path("/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026/putnam-axiom"); D = REPO / "data/Putnam-AXIOM_Variations_v4"
sys.path.insert(0, str(X / "scripts")); import eval_generate as eg
spec = importlib.util.spec_from_file_location("pa_utils", REPO / "src/lm_evaluation_harness/tasks/putnam_axiom/utils.py"); U = importlib.util.module_from_spec(spec); spec.loader.exec_module(U)
def lastbox(s):
    i = s.rfind("\\boxed"); j = s.find("{", i) if i >= 0 else -1
    if j < 0: return None
    dep = 0
    for k in range(j, len(s)):
        dep += (s[k] == "{") - (s[k] == "}")
        if dep == 0: return s[j + 1:k].strip()
def ans(r): return U.normalize_final_answer(U.remove_boxed(U.last_boxed_only_string(r["solution"])))
orig = {r["id"]: r for r in eg.load_split(D / "original.json", None)}
classes = {}; base0 = {}
base0["original"] = sum(U.process_results({"answer": ans(r)}, ["\\boxed{0}"])["exact_match"] for r in orig.values()) / len(orig) * 100
for k in range(1, 6):
    vs = eg.load_split(D / "test.json", str(k)); cnt = {"near_copy": 0, "changed_answer": 0, "rest": 0}
    base0[f"var{k}"] = sum(U.process_results({"answer": ans(r)}, ["\\boxed{0}"])["exact_match"] for r in vs) / len(vs) * 100
    for r in vs:
        o = orig[r["id"]]; ratio = difflib.SequenceMatcher(None, o["problem"], r["problem"]).ratio()
        ca = ans(r) != ans(o)
        c = "near_copy" if ratio >= 0.95 else ("changed_answer" if ca else "rest")
        classes[f"{k}|{r['id']}"] = {"class": c, "ratio": round(ratio, 4), "answer_changed": bool(ca)}; cnt[c] += 1
    base0[f"var{k}_class_counts"] = cnt
out = X / "results/variation_classes.json"
json.dump({"classes": classes, "boxed0_baseline_pct": base0}, open(str(out) + ".tmp", "w"), indent=1); os.replace(str(out) + ".tmp", out)
print(json.dumps(base0, indent=1)); print("near-copies:", sorted(k for k, v in classes.items() if v["class"] == "near_copy"))
