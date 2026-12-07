#!/usr/bin/env python3
"""PREREG_AMENDMENT_15 scoring: one model (base or base+LoRA) in several prompt formats, 100 originals + one variation set,
>= 5 eval seeds with the AMENDMENT 14 per-request seed, T 0.9 top-p 0.95, max tokens 2048 (protocol) or 8192 (secondary).
Formats: eric_train, p_raw, harness (builders imported from eval_run_snap / eval_generate, so bytes match A04/A12/A14),
chat_r1 (R1 native chat template, descriptive P0 probe only). One vLLM load per call. Atomic per-(format, seed) files."""
from __future__ import annotations
import argparse, json, os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import a15_common as C  # noqa: E402
ers = C.ers; eg = C.eg


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--cell", required=True)
    p.add_argument("--model", default="deepseek-ai/DeepSeek-R1-Distill-Qwen-7B")
    p.add_argument("--lora", type=Path, default=None)
    p.add_argument("--formats", nargs="+", default=["eric_train", "p_raw", "harness"])
    p.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2, 3, 4])
    p.add_argument("--max-tokens", type=int, default=2048)
    p.add_argument("--variation-snapshot", default="1")
    p.add_argument("--out-dir", type=Path, required=True)
    a = p.parse_args()
    U = C.utils()
    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained(a.model)
    items = [("original", r) for r in eg.load_split(C.MATCHED, None)] + [("variation", r) for r in eg.load_split(C.VARS, a.variation_snapshot)]
    assert len(items) == 200, len(items)
    from vllm import LLM, SamplingParams
    kw = dict(trust_remote_code=True, tensor_parallel_size=1, seed=0, gpu_memory_utilization=float(os.environ.get('A15_GPU_UTIL', '0.85')), max_model_len=a.max_tokens + 2560)
    if os.environ.get('A15_MAX_BATCHED'): kw['max_num_batched_tokens'] = int(os.environ['A15_MAX_BATCHED'])  # scheduling only; shrinks the vLLM profiling peak on a shared GPU
    lreq = None
    if a.lora is not None:
        from vllm.lora.request import LoRARequest
        kw.update(enable_lora=True, max_lora_rank=16, max_loras=1); lreq = LoRARequest(a.cell, 1, str(a.lora))
    llm = LLM(a.model, **kw)
    a.out_dir.mkdir(parents=True, exist_ok=True)
    summ = {"cell": a.cell, "model": a.model, "lora": str(a.lora) if a.lora else None, "max_tokens": a.max_tokens, "variation_snapshot": a.variation_snapshot,
            "seeding": "per_request_A14", "results": {}}
    for fmt in a.formats:
        recs = []
        for split, r in items:
            if fmt == "eric_train": pr, stop = ers.eric_train_prompt(r["problem"]), ers.ERIC_STOP
            elif fmt == "p_raw": pr, stop = ers.p_raw_prompt(r["problem"]), ["Problem:\n"]
            elif fmt == "harness": pr, stop = C.harness_prompt(r["problem"]), ["Problem:\n"]
            elif fmt == "chat_r1": pr, stop = C.chat_prompt(tok, r["problem"]), None
            else: raise SystemExit(fmt)
            recs.append({"split": split, "id": r["id"], "prompt": pr, "stop": stop, "answer": C.gold(r["solution"])})
        for seed in a.seeds:
            path = a.out_dir / f"{a.cell}__{fmt}__T{a.max_tokens}__seed{seed}.jsonl"
            if path.exists():
                continue
            sps = [SamplingParams(temperature=0.9, top_p=0.95, max_tokens=a.max_tokens, stop=x["stop"],
                                  seed=C.rseed(seed, x["split"], x["id"], a.variation_snapshot)) for x in recs]
            outs = llm.generate([x["prompt"] for x in recs], sps, lora_request=lreq)
            cnt = {"original": 0, "variation": 0}
            with open(str(path) + ".tmp", "w") as fh:
                for x, o in zip(recs, outs):
                    t = o.outputs[0].text
                    em = U.process_results({"answer": x["answer"]}, [t])["exact_match"]
                    cnt[x["split"]] += em
                    fh.write(json.dumps({"cell": a.cell, "format": fmt, "seed": seed, "split": x["split"], "id": x["id"], "exact_match": em,
                                         "gold_answer": x["answer"], "finish_reason": o.outputs[0].finish_reason,
                                         "n_tokens": len(o.outputs[0].token_ids), "output": t}) + "\n")
            os.replace(str(path) + ".tmp", path)
            summ["results"].setdefault(fmt, {})[seed] = cnt
            print(json.dumps({"cell": a.cell, "format": fmt, "seed": seed, **cnt}), flush=True)
    sp = a.out_dir / f"{a.cell}__T{a.max_tokens}__summary.json"
    sp.write_text(json.dumps(summ, indent=1) + "\n")


if __name__ == "__main__":
    main()
