#!/usr/bin/env python3
"""PREREG_AMENDMENT_15 step 1: sample reasoning traces from the BASE model for the 522 originals (arm A targets).
mode=sample: plain R1 chat prompt, k samples per problem. mode=rationalize: only problems with no correct sample yet; the user turn
also carries the gold final answer as a hint (STaR rationalization); the hint is NEVER put in the training prompt.
Per-request seeds; T 0.6, top-p 0.95 (DeepSeek's recommended R1 settings). Writes one jsonl row per sample, atomically."""
from __future__ import annotations
import argparse, json, os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import a15_common as C  # noqa: E402

HINT = ("\n\nA reference solution follows. Use it only to check your own work: solve the problem yourself from scratch with complete "
        "reasoning, do not mention or quote the reference, and end with the final answer in \\boxed{{}}.\n\n<reference>\n{sol}\n</reference>")
LEAK_WORDS = ("reference solution", "the reference", "<reference>", "given solution", "provided solution", "the hint", "told the answer")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--mode", choices=["sample", "rationalize"], required=True)
    p.add_argument("--k", type=int, default=8)
    p.add_argument("--max-tokens", type=int, default=8192)
    p.add_argument("--prior", type=Path, nargs="*", default=[], help="earlier generation files; only problems with no in-band correct trace there are generated")
    p.add_argument("--only-uncovered", action="store_true")
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--model", default="deepseek-ai/DeepSeek-R1-Distill-Qwen-7B")
    p.add_argument("--k-offset", type=int, default=0, help="sample indices start here (k=16 coverage top-up uses 8)")
    p.add_argument("--limit", type=int, default=0, help="debug: first N problems")
    a = p.parse_args()
    rows = json.loads(C.TRAIN_FILE.read_text())
    if a.limit:
        rows = rows[: a.limit]
    solved = set()
    for f in a.prior:
        for line in open(f):
            r = json.loads(line)
            if r["correct"] and r["finished"] and r["has_think_close"] and not r.get("leak_flag") and 512 <= r.get("band_tokens", r["n_tokens"]) <= 1800:
                solved.add(r["id"])
    if a.mode == "rationalize" or a.only_uncovered:
        rows = [r for r in rows if r["id"] not in solved]
    from transformers import AutoTokenizer
    from vllm import LLM, SamplingParams
    tok = AutoTokenizer.from_pretrained(a.model)
    reqs, meta = [], []
    for r in rows:
        g = C.gold(r["solution"])
        hint = HINT.format(sol=r["solution"]) if a.mode == "rationalize" else None
        pr = C.chat_prompt(tok, r["problem"], hint)
        for j in range(a.k_offset, a.k_offset + a.k):
            reqs.append(pr)
            meta.append((r, g, j, C.rseed(j, a.mode, r["id"], "gen")))
    llm = LLM(a.model, trust_remote_code=True, seed=0, gpu_memory_utilization=0.9, max_model_len=a.max_tokens + 1024)
    sps = [SamplingParams(temperature=0.6, top_p=0.95, max_tokens=a.max_tokens, seed=s) for (_, _, _, s) in meta]
    outs = llm.generate(reqs, sps)
    tmp = str(a.out) + ".tmp"
    with open(tmp, "w") as fh:
        for (r, g, j, s), o in zip(meta, outs):
            t = o.outputs[0].text
            leak = a.mode == "rationalize" and any(w in t.lower() for w in LEAK_WORDS)
            fh.write(json.dumps({"id": r["id"], "mode": a.mode, "sample": j, "seed": s, "gold": g, "correct": C.correct(t, g),
                                 "finished": o.outputs[0].finish_reason == "stop", "has_think_close": "</think>" in t,
                                 "leak_flag": bool(leak), "n_tokens": len(o.outputs[0].token_ids), "token_ids": list(o.outputs[0].token_ids), "text": t}) + "\n")
    os.replace(tmp, a.out)
    n = len(meta)
    print(json.dumps({"mode": a.mode, "problems": len(rows), "samples": n, "out": str(a.out)}))


if __name__ == "__main__":
    main()
