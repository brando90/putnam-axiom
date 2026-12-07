#!/usr/bin/env python3
"""PREREG_AMENDMENT_05 §D diagnostic (not a test score): teacher-forced mean loss of Eric's recovered 14B adapter on the 522
training rows under candidate training templates. The template the adapter was trained on should show loss near the logged
final train loss (0.0208 at step 800). Uses training data only; reads no eval output."""
import json, sys, torch
from pathlib import Path
from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import PeftModel
W = Path("/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026"); REPO = W / "putnam-axiom"
rows = json.load(open(REPO / "data/Putnam_AXIOM_Original_v3.json"))
INSTR = ("Given a mathematics question, compose a detailed solution. Simplify your answer as much as possible. "
         "Always give the final answer inside a \\boxed{answer}. Give your answer in the format: \nFinal Answer: The final answer is $\\boxed{answer}$.\n")
sys.path.insert(0, str(REPO / "experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/scripts"))
import eval_generate as eg
shots = eg.load_fewshot()
fs = "Here are some examples: \n" + "".join(f"Problem:\n{s['problem']}\n\nSolution: {s['solution']}\n\n" for s in shots)
T = {
  "0a376c1_zero_shot_Problem": lambda r: INSTR + f"\n\nProblem: {r['problem']}\nSolution: {r['solution']}\n",
  "e86c0f7_fewshot_Question": lambda r: INSTR + fs + f"\n\nQuestion: {r['problem']}\nSolution: {r['solution']}\n",
  "e86c0f7_fewshot_Problem": lambda r: INSTR + fs + f"\n\nProblem: {r['problem']}\nSolution: {r['solution']}\n",
}
B = "deepseek-ai/DeepSeek-R1-Distill-Qwen-14B"
tok = AutoTokenizer.from_pretrained(B); tok.pad_token = tok.eos_token
model = AutoModelForCausalLM.from_pretrained(B, torch_dtype=torch.float16).cuda()
out = {}
for adapter in ["checkpoint-800", None]:
    m = PeftModel.from_pretrained(model, str(W / "recovered/lora_finetuned_llama" / adapter)) if adapter else model
    m.eval()
    for name, f in T.items():
        tot, n = 0.0, 0
        for r in rows:
            ids = tok(f(r), truncation=True, max_length=2003, return_tensors="pt").input_ids.cuda()
            with torch.no_grad():
                tot += float(m(input_ids=ids, labels=ids).loss); n += 1
        out[f"{adapter or 'base'}|{name}"] = tot / n
        print(json.dumps({"adapter": adapter or "base", "template": name, "mean_loss": tot / n}), flush=True)
    if adapter:
        model = m.unload()
print(json.dumps(out, indent=1))
