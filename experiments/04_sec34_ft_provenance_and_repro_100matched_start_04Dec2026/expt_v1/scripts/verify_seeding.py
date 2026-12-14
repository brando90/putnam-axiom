"""PREREG_AMENDMENT_14 seeding check. The same prompt is sent 8 times in one batch.
Expected (written before running): shared seed -> 8 identical outputs (the bug); per-request seeds -> >= 6 distinct outputs.
Also two different prompts under the shared seed: the first sampled tokens follow the same random stream (documented, not asserted)."""
import json, sys, hashlib, os
from vllm import LLM, SamplingParams
out = sys.argv[1]
llm = LLM("deepseek-ai/DeepSeek-R1-Distill-Qwen-7B", seed=0, gpu_memory_utilization=0.85, max_model_len=4096, dtype="float16")
P = "Given a mathematics question, compose a detailed solution.\n\n\nProblem: Let $k$ be a nonnegative integer. Evaluate \\[ \\sum_{j=0}^k 2^{k-j} \\binom{k+j}{j}. \\]\nSolution:"
sh = SamplingParams(temperature=0.9, top_p=0.95, max_tokens=48, seed=0)
o1 = [o.outputs[0].text for o in llm.generate([P] * 8, sh)]
pr = [SamplingParams(temperature=0.9, top_p=0.95, max_tokens=48, seed=int(hashlib.sha256(f"0|original|x{i}|1".encode()).hexdigest()[:8], 16)) for i in range(8)]
o2 = [o.outputs[0].text for o in llm.generate([P] * 8, pr)]
R = {"shared_distinct": len(set(o1)), "per_request_distinct": len(set(o2)), "shared_sample": o1[:2], "per_request_sample": o2[:3]}
R["bug_reproduced"] = R["shared_distinct"] == 1; R["fix_ok"] = R["per_request_distinct"] >= 6
os.makedirs(os.path.dirname(out), exist_ok=True); json.dump(R, open(out, "w"), indent=1); print(json.dumps({k: R[k] for k in ("shared_distinct", "per_request_distinct", "bug_reproduced", "fix_ok")}))
os._exit(0)
