#!/usr/bin/env python3
"""SNAP 12-04-2026: generate + grade the 200 Sec 3.4 prompts for one cell, several decoding seeds.

Reuses prompt construction from eval_generate.py (historical harness prompt) and grades with the
harness process_results. Optional --lora serves a PEFT adapter through vLLM LoRARequest (no merge).
Writes <out_dir>/<cell>_seed<k>.jsonl with one graded row per item.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
sys.path.insert(0, str(HERE))
import eval_generate as eg  # noqa: E402


# PREREG_AMENDMENT_04: generate_prompt() from Eric's Mar 31 2025 script (historical_snapshots/ft_0a376c1_2025-03-31.py,
# few-shot block commented out there, so zero-shot), with the solution removed. The prompt ends at "Solution:" with no
# trailing space, because in training the space was tokenized together with the first solution word (" The").
ERIC_INSTR = ("Given a mathematics question, compose a detailed solution. Simplify your answer as much as possible. "
              "Always give the final answer inside a \\boxed{answer}. Give your answer in the format: \n"
              "Final Answer: The final answer is $\\boxed{answer}$.\n")
# Training text ended "{solution}\n" followed by pad=eos tokens whose labels were -100, so the adapter never learned EOS;
# stop where a new training example would begin.
ERIC_STOP = ["\nProblem:", "Given a mathematics question"]


def eric_train_prompt(problem: str) -> str:
    return ERIC_INSTR + f"\n\nProblem: {problem}\n" + "Solution:"


# PREREG_AMENDMENT_12 prompt-prefix ablation. p_raw = Eric's Apr 1 2025 0-shot raw prompt (description with no trailing newline, then
# "Problem:\n{p}\n\nSolution:"; byte-checked against Eric's logged prompts). p_noprefix = the same without the instruction.
# train_noprefix = the training template without the instruction prefix.
def p_raw_prompt(problem: str) -> str:
    return ERIC_INSTR.rstrip("\n") + "Problem:\n" + problem + "\n\n" + "Solution:"


def p_noprefix_prompt(problem: str) -> str:
    return "Problem:\n" + problem + "\n\n" + "Solution:"


def train_noprefix_prompt(problem: str) -> str:
    return f"Problem: {problem}\n" + "Solution:"


# PREREG_AMENDMENT_07: the context exactly as Eric's lm-eval fork (emxia18, d36eb095) renders it for generate_until with
# num_fewshot=4: description, then NO separator, then for each shot doc_to_text + target_delimiter " " + solution +
# fewshot_delimiter "\n\n", then doc_to_text (api/task.py fewshot_context; api/samplers.py get_context; defaults
# target_delimiter=" ", fewshot_delimiter="\n\n"). eval_generate.build_prompt instead puts "\n\n" after the description
# and "\n" between "Solution:" and each shot's solution.
def harness_exact_prompt(problem: str, samples: list) -> str:
    shots = "".join(eg.doc_to_text(s["problem"]) + " " + s["solution"] + "\n\n" for s in samples)
    return eg.DESCRIPTION + shots + eg.doc_to_text(problem)


def load_utils():
    path = REPO / "src" / "lm_evaluation_harness" / "tasks" / "putnam_axiom" / "utils.py"
    spec = importlib.util.spec_from_file_location("pa_utils", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--cell", required=True)
    p.add_argument("--model", default="deepseek-ai/DeepSeek-R1-Distill-Qwen-7B")
    p.add_argument("--lora", type=Path, default=None)
    p.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2, 3, 4])  # PREREG_AMENDMENT_14: >= 5 eval seeds
    p.add_argument("--shared-seed", action="store_true", help="pre-A14 behaviour: one SamplingParams seed shared by every request (correlated noise)")
    p.add_argument("--out-dir", type=Path, required=True)
    p.add_argument("--originals", type=Path, default=REPO / "data/Putnam-AXIOM_Variations_v4/original.json")
    p.add_argument("--variations", type=Path, default=REPO / "data/Putnam-AXIOM_Variations_v4/test.json")
    p.add_argument("--prompt-format", choices=["harness", "eric_train", "harness_exact", "p_raw", "p_noprefix", "train_noprefix"], default="harness",
                   help="harness: 4-shot lm-eval prompt (PREREG). eric_train: Eric's Mar 31 2025 training template, zero-shot, "
                        "cut right after 'Solution:' (PREREG_AMENDMENT_04)")
    p.add_argument("--variation-snapshot", default="1", help="which of the 5 variation snapshots in test.json (AMENDMENT 06)")
    p.add_argument("--decoding", choices=["sample", "greedy"], default="sample",
                   help="sample: T 0.9 top-p 0.95 (PREREG). greedy: T 0, stop ['Problem:'] = lm-eval fork YAML (AMENDMENT 08)")
    p.add_argument("--dtype", default="auto", help="vLLM dtype; AMENDMENT 08 uses float16 (Eric merged in fp16)")
    p.add_argument("--dry-run", action="store_true", help="build + check the 200 prompts, print one, no GPU")
    p.add_argument("--allow-near-copies", action="store_true", help="run even if the variation set fails src/variation_guard.py (logged; needed for the known-bad v4)")
    a = p.parse_args()
    sys.path.insert(0, str(REPO / "src")); import variation_guard  # docs/lessons/variation_near_copies.md
    variation_guard.require_clean(a.variations, a.originals, override=a.allow_near_copies)
    utils = load_utils()
    samples = eg.load_fewshot()
    records = []
    for split, rows in (("original", eg.load_split(a.originals, None)), ("variation", eg.load_split(a.variations, a.variation_snapshot))):
        for r in rows:
            if a.prompt_format == "eric_train":
                pr = eric_train_prompt(r["problem"])
            elif a.prompt_format == "p_raw":
                pr = p_raw_prompt(r["problem"])
            elif a.prompt_format == "p_noprefix":
                pr = p_noprefix_prompt(r["problem"])
            elif a.prompt_format == "train_noprefix":
                pr = train_noprefix_prompt(r["problem"])
            elif a.prompt_format == "harness_exact":
                pr = harness_exact_prompt(r["problem"], samples)
            else:
                pr = eg.build_prompt(r["problem"], samples)
            records.append({"split": split, "id": r["id"], "prompt": pr,
                            "answer": utils.normalize_final_answer(utils.remove_boxed(utils.last_boxed_only_string(r["solution"])))})
    assert len(records) == 200, len(records)
    if a.dry_run:
        print(json.dumps({"dry_run_ok": True, "prompt_format": a.prompt_format, "n": len(records), "example_prompt": records[0]["prompt"][-400:]}))
        return
    from vllm import LLM, SamplingParams
    kw = dict(trust_remote_code=True, tensor_parallel_size=1, seed=0, gpu_memory_utilization=0.85, max_model_len=8192, dtype=a.dtype)
    lora_req = None
    if a.lora is not None:
        from vllm.lora.request import LoRARequest
        kw.update(enable_lora=True, max_lora_rank=8, max_loras=1)
        lora_req = LoRARequest(a.cell, 1, str(a.lora))
    llm = LLM(a.model, **kw)
    a.out_dir.mkdir(parents=True, exist_ok=True)
    summary = {"cell": a.cell, "seeding": "shared" if a.shared_seed else "per_request_A14", "prompt_format": a.prompt_format, "variation_snapshot": a.variation_snapshot, "model": a.model, "lora": str(a.lora) if a.lora else None, "decoding": a.decoding, "dtype": a.dtype, "seeds": {}}
    for seed in a.seeds:
        stop = ERIC_STOP if a.prompt_format in ("eric_train", "train_noprefix") else "Problem:\n"
        if a.decoding == "greedy":
            sp = SamplingParams(temperature=0.0, max_tokens=2048, stop=["Problem:"], seed=seed)
        else:
            sp = SamplingParams(temperature=0.9, top_p=0.95, max_tokens=2048, stop=stop, seed=seed)
        if a.decoding != "greedy" and not a.shared_seed:
            # PREREG_AMENDMENT_14: vLLM 0.8.5 seeds a generator per request from SamplingParams.seed, so one shared seed gives every
            # prompt the same random stream. Per-request seed = hash(eval seed, split, item id, variation snapshot).
            import hashlib
            def rseed(r):
                return int(hashlib.sha256(f"{seed}|{r['split']}|{r['id']}|{a.variation_snapshot}".encode()).hexdigest()[:8], 16)
            sp = [SamplingParams(temperature=0.9, top_p=0.95, max_tokens=2048, stop=stop, seed=rseed(r)) for r in records]
        outs = llm.generate([r["prompt"] for r in records], sp, lora_request=lora_req)
        path = a.out_dir / f"{a.cell}_seed{seed}.jsonl"
        counts = {"original": 0, "variation": 0}
        with path.open("w") as fh:
            for r, o in zip(records, outs):
                text = o.outputs[0].text
                em = utils.process_results({"answer": r["answer"]}, [text])["exact_match"]
                counts[r["split"]] += em
                fh.write(json.dumps({"cell": a.cell, "seed": seed, "split": r["split"], "id": r["id"], "exact_match": em,
                                     "gold_answer": r["answer"], "finish_reason": o.outputs[0].finish_reason,
                                     "n_tokens": len(o.outputs[0].token_ids), "output": text}) + "\n")
        summary["seeds"][seed] = counts
        print(json.dumps({"cell": a.cell, "seed": seed, **counts}), flush=True)
    (a.out_dir / f"{a.cell}_summary.json").write_text(json.dumps(summary, indent=2) + "\n")


if __name__ == "__main__":
    main()
