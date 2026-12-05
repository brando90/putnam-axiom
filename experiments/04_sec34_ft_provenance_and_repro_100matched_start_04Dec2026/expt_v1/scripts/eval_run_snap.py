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
    p.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2])
    p.add_argument("--out-dir", type=Path, required=True)
    p.add_argument("--originals", type=Path, default=REPO / "data/Putnam-AXIOM_Variations_v4/original.json")
    p.add_argument("--variations", type=Path, default=REPO / "data/Putnam-AXIOM_Variations_v4/test.json")
    a = p.parse_args()
    utils = load_utils()
    samples = eg.load_fewshot()
    records = []
    for split, rows in (("original", eg.load_split(a.originals, None)), ("variation", eg.load_split(a.variations, "1"))):
        for r in rows:
            records.append({"split": split, "id": r["id"], "prompt": eg.build_prompt(r["problem"], samples),
                            "answer": utils.normalize_final_answer(utils.remove_boxed(utils.last_boxed_only_string(r["solution"])))})
    assert len(records) == 200, len(records)
    from vllm import LLM, SamplingParams
    kw = dict(trust_remote_code=True, tensor_parallel_size=1, seed=0, gpu_memory_utilization=0.85, max_model_len=8192)
    lora_req = None
    if a.lora is not None:
        from vllm.lora.request import LoRARequest
        kw.update(enable_lora=True, max_lora_rank=8, max_loras=1)
        lora_req = LoRARequest(a.cell, 1, str(a.lora))
    llm = LLM(a.model, **kw)
    a.out_dir.mkdir(parents=True, exist_ok=True)
    summary = {"cell": a.cell, "model": a.model, "lora": str(a.lora) if a.lora else None, "seeds": {}}
    for seed in a.seeds:
        sp = SamplingParams(temperature=0.9, top_p=0.95, max_tokens=2048, stop="Problem:\n", seed=seed)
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
