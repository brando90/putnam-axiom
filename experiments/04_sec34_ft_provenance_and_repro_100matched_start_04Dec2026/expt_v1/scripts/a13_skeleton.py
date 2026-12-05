"""ml-training-recipe skeleton checks for the A13 setup (7B, LoRA r8/a32 q,v, full-text loss, training template).
Expectations are written in EXPECT before anything is measured. Output: <out>/skeleton_checks.json + dumps.
Checks: S7 (init loss; LoRA-at-init == base), S12/L4 (decoded batch at the model input + label mask), S14 (gradient dependency:
batch independence and causality), S4 (same seed twice -> same losses), S10/S13 (overfit one batch of 4 with dropout 0, constant LR;
greedy predictions on a fixed example across steps), O2 (constant LR actually used)."""
import json, os, sys, random, time, argparse
from pathlib import Path
import torch
ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); ap.add_argument("--model", default="deepseek-ai/DeepSeek-R1-Distill-Qwen-7B")
ap.add_argument("--data", required=True); ap.add_argument("--matched", required=True); a = ap.parse_args()
OUT = Path(a.out); OUT.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(Path(__file__).parent)); import train_sft as ts
EXPECT = {
 "S7": "LoRA-wrapped model at init (B=0) gives the same loss as the base model (|diff| < 1e-3); mean token loss on PA training text between 0.3 and 2.0 nats (pretrained math LM on competition solutions).",
 "S12_L4": "Decoded input equals the training text (BOS + text); supervised label positions = all real tokens; pad (=eos) positions are -100.",
 "S14": "d(loss of example 0, position t)/d(input embeddings) is exactly 0 for example 1 and for positions > t; nonzero for some position <= t of example 0.",
 "S4": "Two runs from the same LoRA init, same seed, same data order, 10 steps: per-step losses agree to < 1e-3 absolute.",
 "S10": "On one batch of 4 training rows, dropout 0, constant LR 5e-4, <= 400 full-batch steps: loss < 0.05, and greedy decoding from each prompt reproduces the first 64 solution tokens exactly for all 4 rows.",
 "S13": "Greedy continuation of row 0 moves from the base model's own style toward the label as steps increase (token-match count non-decreasing at the saved frames, reaching 64/64).",
 "O2": "The optimizer's LR equals 5e-4 at every S10 step (no schedule).",
}
json.dump(EXPECT, open(OUT / "expectations.json", "w"), indent=1)
R = {"expect": EXPECT, "t0": time.strftime("%F %T")}
from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import LoraConfig, get_peft_model
tok = AutoTokenizer.from_pretrained(a.model)
if tok.pad_token is None: tok.pad_token = tok.eos_token
base = AutoModelForCausalLM.from_pretrained(a.model, torch_dtype=torch.float16).cuda()
rows = json.load(open(a.data)); matched = json.load(open(a.matched))
mids = {f"{r['year']}_{r['id']}" if "year" in r else r["id"] for r in matched}
cand = [i for i, r in enumerate(rows) if r["id"] not in mids]; val_idx = set(random.Random(0).sample(cand, round(0.1 * len(rows))))
train_rows = [r for i, r in enumerate(rows) if i not in val_idx]
texts = [ts.prompt(r) for r in train_rows]
def enc(tx):
    e = tok(tx, return_tensors="pt", padding=True); ids = e["input_ids"].cuda(); att = e["attention_mask"].cuda()
    lab = ids.clone(); lab[att == 0] = -100; return ids, att, lab
def mean_loss(m, tx, bs=2):
    tot = 0.0; n = 0
    with torch.no_grad():
        for i in range(0, len(tx), bs):
            ids, att, lab = enc(tx[i:i + bs]); out = m(input_ids=ids, attention_mask=att, labels=lab)
            k = int((lab[:, 1:] != -100).sum()); tot += float(out.loss) * k; n += k
    return tot / n
# S7
sub = sorted(texts, key=len)[:16]
l_base = mean_loss(base, sub)
pm = get_peft_model(base, LoraConfig(r=8, lora_alpha=32, target_modules=["q_proj", "v_proj"], lora_dropout=0.0, bias="none", task_type="CAUSAL_LM"))
pm.eval(); l_lora = mean_loss(pm, sub)
R["S7"] = {"base_loss": l_base, "lora_init_loss": l_lora, "diff": abs(l_base - l_lora), "n_rows": 16,
           "pass": abs(l_base - l_lora) < 1e-3 and 0.3 <= l_base <= 2.0}
# S12/L4: same tokenization path as train_sft (tokenizer(text, padding=max_length) + DataCollatorForLanguageModeling)
from transformers import DataCollatorForLanguageModeling
coll = DataCollatorForLanguageModeling(tokenizer=tok, mlm=False)
lens = [len(tok(t)["input_ids"]) for t in texts]
R["D2_lengths"] = {"n": len(lens), "median": sorted(lens)[len(lens) // 2], "max": max(lens), "n_over_2048": sum(l > 2048 for l in lens),
                   "longest_ids": [train_rows[i]["id"] for i in sorted(range(len(lens)), key=lambda i: -lens[i])[:5]]}
pick = [i for i in range(len(texts)) if lens[i] < 2000][:2]
feats = [dict(tok(texts[i], truncation=True, max_length=2048, padding="max_length")) for i in pick]
b = coll(feats); dump = []; ok = True
for j in range(2):
    ids = b["input_ids"][j]; lab = b["labels"][j]; att = b["attention_mask"][j]
    real = ids[att == 1]; dec = tok.decode(real)
    sup = int((lab != -100).sum()); nreal = int(att.sum()); pad_masked = bool((lab[att == 0] == -100).all())
    eos_in_real = int((real == tok.eos_token_id).sum())
    match = dec.replace(tok.bos_token or "", "", 1) == texts[pick[j]]
    ok &= match and pad_masked and sup == nreal - eos_in_real
    dump.append({"decoded_head": dec[:400], "decoded_tail": dec[-200:], "n_real": nreal, "n_supervised": sup, "pad_masked": pad_masked,
                 "eos_inside_real": eos_in_real, "padding_side": tok.padding_side, "decoded_equals_text": match})
json.dump(dump, open(OUT / "s12_batch_dump.json", "w"), indent=1)
R["S12_L4"] = {"rows": [{k: v for k, v in d.items() if not k.startswith("decoded_")} for d in dump], "pass": bool(ok)}
# S14: gradient dependency
ids, att, lab = enc([texts[0][:300], texts[1][:300]]); L = int(att[0].sum())
emb = pm.get_input_embeddings()(ids).detach().float().requires_grad_(True)
with torch.autocast("cuda", dtype=torch.float16):
    logits = pm(inputs_embeds=emb.half(), attention_mask=att).logits
first0 = int((att[0] == 0).sum()); t = first0 + (L // 2)
logits[0, t].float().sum().backward(); g = emb.grad.abs().sum(-1)
R["S14"] = {"t": t, "grad_other_example": float(g[1].sum()), "grad_future_positions": float(g[0, t + 1:].sum()),
            "grad_past_or_present": float(g[0, :t + 1].sum())}
R["S14"]["pass"] = R["S14"]["grad_other_example"] == 0.0 and R["S14"]["grad_future_positions"] == 0.0 and R["S14"]["grad_past_or_present"] > 0
del logits, emb; pm.zero_grad(set_to_none=True); torch.cuda.empty_cache()
# helpers for training loops
lora_params = [p for n, p in pm.named_parameters() if "lora_" in n]
for p in lora_params: p.data = p.data.float()
init_state = {n: p.detach().clone() for n, p in pm.named_parameters() if "lora_" in n}
def reset():
    with torch.no_grad():
        for n, p in pm.named_parameters():
            if n in init_state: p.copy_(init_state[n])
def set_dropout(pv):
    for m in pm.modules():
        if hasattr(m, "lora_dropout"):
            for k in m.lora_dropout: 
                if isinstance(m.lora_dropout[k], torch.nn.Dropout): m.lora_dropout[k].p = pv
def run(tx_batches, lr, steps, seed, dropout, frames=None, frame_fn=None):
    reset(); set_dropout(dropout); torch.manual_seed(seed); random.seed(seed)
    opt = torch.optim.AdamW(lora_params, lr=lr, weight_decay=0.0); sc = torch.amp.GradScaler("cuda"); losses = []; lrs = []; fr = {}
    for s in range(steps):
        if frames and s in frames: pm.eval(); fr[s] = frame_fn(); 
        pm.train(); ids, att, lab = enc(tx_batches[s % len(tx_batches)])
        with torch.autocast("cuda", dtype=torch.float16): loss = pm(input_ids=ids, attention_mask=att, labels=lab).loss
        sc.scale(loss).backward(); sc.step(opt); sc.update(); opt.zero_grad(set_to_none=True)
        losses.append(float(loss)); lrs.append(opt.param_groups[0]["lr"])
    if frames and steps in frames: pm.eval(); fr[steps] = frame_fn()
    return losses, lrs, fr
# S4
short = sorted(texts, key=len)[:40]
batches = [short[i:i + 2] for i in range(0, 20, 2)]
l1, _, _ = run(batches, 1e-4, 10, 42, 0.1); l2, _, _ = run(batches, 1e-4, 10, 42, 0.1)
md = max(abs(x - y) for x, y in zip(l1, l2))
R["S4"] = {"run1": l1, "run2": l2, "max_abs_diff": md, "pass": md < 1e-3, "note": "manual loop, fixed order; HF Trainer data shuffling is seeded by --seed 42 in train_sft"}
# S10 / S13 / O2
one = sorted(texts, key=len)[4:8]
def split(t):
    k = t.index("Solution: ") + len("Solution:"); return t[:k], t[k:]
pp = [split(t) for t in one]
def greedy(i, n=64):
    p, sol = pp[i]; e = tok(p, return_tensors="pt").to("cuda")
    with torch.no_grad(), torch.autocast("cuda", dtype=torch.float16):
        o = pm.generate(**e, max_new_tokens=n, do_sample=False, pad_token_id=tok.pad_token_id)
    gen = o[0, e["input_ids"].shape[1]:].tolist(); tgt = tok(sol, add_special_tokens=False)["input_ids"][:n]
    m = 0
    for x, y in zip(gen, tgt):
        if x != y: break
        m += 1
    return {"match_prefix_tokens": m, "of": len(tgt), "text": tok.decode(gen)[:200]}
frames = [0, 25, 50, 100, 200, 400]
losses, lrs, fr = run([one], 5e-4, 400, 42, 0.0, frames=frames, frame_fn=lambda: greedy(0))
final = [greedy(i) for i in range(4)]
R["S10"] = {"loss_first": losses[0], "loss_last": losses[-1], "loss_min": min(losses), "loss_every_25": losses[::25],
            "greedy_final": final, "pass": losses[-1] < 0.05 and all(f["match_prefix_tokens"] == f["of"] for f in final)}
seq = [fr[k]["match_prefix_tokens"] for k in frames]
R["S13"] = {"frames": {k: fr[k] for k in frames}, "match_seq": seq, "pass": seq[-1] == fr[frames[-1]]["of"] and all(x <= y for x, y in zip(seq, seq[1:]))}
R["O2"] = {"lr_min": min(lrs), "lr_max": max(lrs), "pass": min(lrs) == max(lrs) == 5e-4}
R["t1"] = time.strftime("%F %T"); R["all_pass"] = all(R[k]["pass"] for k in ("S7", "S12_L4", "S14", "S4", "S10", "S13", "O2"))
tmp = OUT / "skeleton_checks.json.tmp"; json.dump(R, open(tmp, "w"), indent=1); os.replace(tmp, OUT / "skeleton_checks.json")
print(json.dumps({k: (v["pass"] if isinstance(v, dict) and "pass" in v else None) for k, v in R.items()}))
