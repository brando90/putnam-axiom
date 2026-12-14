#!/usr/bin/env python3
"""Write the exact prompt strings used in the study, by calling the real builder functions.

Sources (all on PR #8 branch cursor/sec34-ft-recovery-a3fd):
  expt_v1/scripts/train_sft.py        prompt()               training text (Solution included)
  expt_v1/scripts/eval_run_snap.py    eric_train_prompt, p_raw_prompt, p_noprefix_prompt,
                                      train_noprefix_prompt, harness_exact_prompt
  expt_v1/scripts/eval_generate.py    build_prompt (harness reconstruction), DESCRIPTION
  src/lm_evaluation_harness/tasks/putnam_axiom/utils.py  list_fewshot_samples (4 demonstrations)
One real original is used as the worked example: Putnam 2020 A2 (id 2020_A2, gold answer 4^k).
Output: paper/generated/prompt_*.txt (verbatim bytes) and prompt_manifest.json (sha256, lengths).
"""
import importlib.util, json, hashlib, sys, types
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
X = REPO / "experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/scripts"
OUT = HERE.parent / "generated"
OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(X))
# train_sft imports torch/transformers lazily inside run_training, so a plain import is enough.
import eval_generate as eg
import eval_run_snap as ers

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

ts = load("train_sft", X / "train_sft.py")
samples = eg.load_fewshot()
rows = json.loads((REPO / "data/Putnam_AXIOM_Original_v3.json").read_text())
row = next(r for r in rows if r["id"] == "2020_A2")
prob = row["problem"]
prompts = {
    "train_text_full": ts.prompt({"problem": prob, "solution": row["solution"]}),   # what the model was trained on
    "train_template": ers.eric_train_prompt(prob),                                  # eval 'training text'
    "train_noprefix": ers.train_noprefix_prompt(prob),                              # eval 'no prefix' (A12)
    "p_raw": ers.p_raw_prompt(prob),                                                # Eric's 0-shot P
    "p_noprefix": ers.p_noprefix_prompt(prob),
    "harness_exact": ers.harness_exact_prompt(prob, samples),                       # lm-eval render (A07)
    "harness_reconstruction": eg.build_prompt(prob, samples),                       # our earlier reconstruction
}
manifest = {"example_problem_id": "2020_A2", "n_fewshot": len(samples),
            "fewshot_ids_note": "the four demonstrations of list_fewshot_samples()", "prompts": {}}
for k, v in prompts.items():
    (OUT / f"prompt_{k}.txt").write_text(v)
    manifest["prompts"][k] = {"chars": len(v), "sha256": hashlib.sha256(v.encode()).hexdigest()}
(OUT / "prompt_manifest.json").write_text(json.dumps(manifest, indent=1) + "\n")
print(json.dumps(manifest, indent=1))
