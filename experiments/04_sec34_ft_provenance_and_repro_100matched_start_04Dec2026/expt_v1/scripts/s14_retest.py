"""S14 retest. First attempt (skeleton_checks.json) gave NaN gradients: left-padded rows have fully masked query positions, which produce NaN
in sdpa attention backward. That is a property of the test input (pad rows), not of the model. Retest with NO padding: two real training texts cut to
the same token length (100), fp16 gave NaN again (backward overflow in fp16, no padding), so attempt 3 uses bfloat16 (fp32 range). Expected (written first): grad of one logit at position t of example 0 wrt input embeddings is exactly 0 for example 1 and
for positions > t, finite and nonzero for positions <= t."""
import json, os, sys, torch
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import train_sft as ts
from transformers import AutoTokenizer, AutoModelForCausalLM
m = "deepseek-ai/DeepSeek-R1-Distill-Qwen-7B"; W = "/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026"
tok = AutoTokenizer.from_pretrained(m); model = AutoModelForCausalLM.from_pretrained(m, torch_dtype=torch.bfloat16).cuda().eval()
rows = json.load(open(W + "/putnam-axiom/data/Putnam_AXIOM_Original_v3.json"))[:2]
ids = torch.stack([torch.tensor(tok(ts.prompt(r))["input_ids"][:100]) for r in rows]).cuda(); assert ids.shape == (2, 100)
emb = model.get_input_embeddings()(ids).detach().requires_grad_(True); t = 50
model(inputs_embeds=emb).logits[0, t].float().sum().backward(); g = emb.grad.float().abs().sum(-1)
R = {"t": t, "grad_other_example": float(g[1].sum()), "grad_future_positions": float(g[0, t + 1:].sum()), "grad_past_or_present": float(g[0, : t + 1].sum()), "any_nan": bool(torch.isnan(g).any())}
R["pass"] = R["grad_other_example"] == 0.0 and R["grad_future_positions"] == 0.0 and R["grad_past_or_present"] > 0 and not R["any_nan"]
out = Path("/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/skeleton_checks/s14_retest.json"); out.write_text(json.dumps(R, indent=1)); print(json.dumps(R)); os._exit(0)
