#!/usr/bin/env python3
"""PREREG_AMENDMENT_09 forgetting probe: fixed 200-problem MATH-500 subset (data_a09/math500_probe200_seed0.json),
zero-shot, the model's own chat template (R1 distill: generation prompt opens <think>), greedy, max 4096 tokens,
graded with the same harness process_results. Never trained on."""
from __future__ import annotations
import argparse, json, os, statistics, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import eval_run_snap as ers  # noqa: E402

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--cell", required=True)
    p.add_argument("--model", default="deepseek-ai/DeepSeek-R1-Distill-Qwen-7B")
    p.add_argument("--lora", type=Path, default=None)
    p.add_argument("--out-dir", type=Path, required=True)
    p.add_argument("--data", type=Path, default=HERE.parent / "data_a09" / "math500_probe200_seed0.json")
    a = p.parse_args()
    utils = ers.load_utils()
    rows = json.load(open(a.data)); assert len(rows) == 200
    from vllm import LLM, SamplingParams
    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained(a.model)
    prompts = [tok.apply_chat_template([{"role": "user", "content": r["problem"] + "\nPlease reason step by step, and put your final answer within \\boxed{}."}],
                                       tokenize=False, add_generation_prompt=True) for r in rows]
    # vLLM adds BOS itself; drop the template one so the prompt has exactly one BOS
    prompts = [q[len(tok.bos_token):] if tok.bos_token and q.startswith(tok.bos_token) else q for q in prompts]
    kw = dict(trust_remote_code=True, tensor_parallel_size=1, seed=0, gpu_memory_utilization=float(os.environ.get('A15_GPU_UTIL', '0.85')), max_model_len=8192)
    if os.environ.get('A15_MAX_BATCHED'): kw['max_num_batched_tokens'] = int(os.environ['A15_MAX_BATCHED'])  # scheduling only; shrinks the vLLM profiling peak on a shared GPU
    lreq = None
    if a.lora is not None:
        from vllm.lora.request import LoRARequest
        kw.update(enable_lora=True, max_lora_rank=8, max_loras=1); lreq = LoRARequest(a.cell, 1, str(a.lora))
    llm = LLM(a.model, **kw)
    outs = llm.generate(prompts, SamplingParams(temperature=0.0, max_tokens=4096, seed=0), lora_request=lreq)
    a.out_dir.mkdir(parents=True, exist_ok=True)
    n = 0; lens = []; trunc = 0; boxed = 0
    with (a.out_dir / f"{a.cell}_probe.jsonl").open("w") as fh:
        for r, o in zip(rows, outs):
            t = o.outputs[0].text
            gold = utils.normalize_final_answer(r["answer"])
            em = utils.process_results({"answer": gold}, [t])["exact_match"]
            n += em; lens.append(len(o.outputs[0].token_ids)); trunc += o.outputs[0].finish_reason == "length"; boxed += "\\boxed" in t
            fh.write(json.dumps({"cell": a.cell, "id": r["unique_id"], "exact_match": em, "gold": gold, "finish_reason": o.outputs[0].finish_reason,
                                 "n_tokens": len(o.outputs[0].token_ids), "output": t}) + "\n")
    s = {"cell": a.cell, "lora": str(a.lora) if a.lora else None, "acc_pct": n / 2, "median_tokens": statistics.median(lens),
         "trunc_pct": trunc / 2, "boxed_pct": boxed / 2}
    (a.out_dir / f"{a.cell}_probe_summary.json").write_text(json.dumps(s, indent=2) + "\n"); print(json.dumps(s))

if __name__ == "__main__":
    main()
