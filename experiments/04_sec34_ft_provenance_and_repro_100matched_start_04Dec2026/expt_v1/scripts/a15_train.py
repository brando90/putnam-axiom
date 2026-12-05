#!/usr/bin/env python3
"""PREREG_AMENDMENT_15 step 3: LoRA SFT on prompt/completion rows (conditions L, S, P, C).
Loss on completion tokens only, EOS inside the supervised span, right padding, no packing. Recipe frozen from the run that memorized
(LoRA r8 / alpha 32 / dropout 0.1 on q,v; LR 2e-4; effective batch 8) with three preregistered changes: constant LR (no warmup, no
decay), completion-only loss + EOS, and a recitation stop (greedy exact match on 30 fixed non-scored TRAIN originals >= 70% for 2
consecutive epochs; else the epoch cap). The 52-row validation slice is logged, never used to select anything.
  --gate : S7 init loss (zero-init LoRA == base) on train/val, U1 byte dump, U2 mask + EOS label check, zero truncation, then S10:
           overfit 4 fixed train rows (80 steps, LR 1e-3) and greedy-decode them (must reach the training target's answer and emit EOS).
  --run  : the training run. Outputs: resolved_config.json, curves.json, epoch-<k>/ adapters, stop_decision.json."""
from __future__ import annotations
import argparse, json, math, random, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))


def load(path):
    return [json.loads(l) for l in open(path)]


def encode(tok, row, max_len):
    p = tok(row["prompt"], add_special_tokens=True)["input_ids"]  # BOS + prompt: what vLLM feeds at eval
    c = list(row["completion_ids"])
    return {"id": row["id"], "gold": row.get("gold"), "prompt_ids": p, "input_ids": (p + c)[:max_len], "labels": ([-100] * len(p) + c)[:max_len],
            "n_prompt": len(p), "n_completion": len(c), "truncated": len(p) + len(c) > max_len}


def collate(batch, pad_id):
    import torch
    L = max(len(b["input_ids"]) for b in batch)
    ids = torch.full((len(batch), L), pad_id, dtype=torch.long); lab = torch.full((len(batch), L), -100, dtype=torch.long)
    att = torch.zeros((len(batch), L), dtype=torch.long)
    for i, b in enumerate(batch):
        n = len(b["input_ids"]); ids[i, :n] = torch.tensor(b["input_ids"]); lab[i, :n] = torch.tensor(b["labels"]); att[i, :n] = 1
    return {"input_ids": ids, "labels": lab, "attention_mask": att}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rows", type=Path, required=True)
    ap.add_argument("--build-report", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--model", default="deepseek-ai/DeepSeek-R1-Distill-Qwen-7B")
    ap.add_argument("--lr", type=float, default=2e-4)
    ap.add_argument("--epochs", type=int, default=20)
    ap.add_argument("--grad-accum", type=int, default=8)
    ap.add_argument("--lora-r", type=int, default=8)
    ap.add_argument("--lora-dropout", type=float, default=0.1)
    ap.add_argument("--max-len", type=int, default=12288)
    ap.add_argument("--recite-max-new", type=int, default=2048)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--gate", action="store_true")
    ap.add_argument("--run", action="store_true")
    a = ap.parse_args()
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer, set_seed
    from peft import LoraConfig, get_peft_model
    import a15_common as C
    set_seed(a.seed); random.seed(a.seed)
    a.out.mkdir(parents=True, exist_ok=True)
    tok = AutoTokenizer.from_pretrained(a.model)
    pad_id = tok.pad_token_id if tok.pad_token_id is not None else tok.eos_token_id
    rows = load(a.rows)
    tr = [encode(tok, r, a.max_len) for r in rows if r["split"] == "train"]
    va = [encode(tok, r, a.max_len) for r in rows if r["split"] == "val"]
    rep = json.loads(a.build_report.read_text())
    rec = [x for x in tr if x["id"] in set(rep["recitation_ids"])]
    model = AutoModelForCausalLM.from_pretrained(a.model, torch_dtype=torch.bfloat16, attn_implementation="sdpa").cuda()
    model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False}); model.enable_input_require_grads()
    model = get_peft_model(model, LoraConfig(r=a.lora_r, lora_alpha=32, lora_dropout=a.lora_dropout, target_modules=["q_proj", "v_proj"], bias="none", task_type="CAUSAL_LM"))
    params = [p for p in model.parameters() if p.requires_grad]
    bad = [n for n, p in model.named_parameters() if p.requires_grad and "lora_" not in n]
    assert params and not bad, bad
    cfg = {**{k: str(v) for k, v in vars(a).items()}, "n_train": len(tr), "n_val": len(va), "n_recite": len(rec), "trainable_params": sum(p.numel() for p in params),
           "dtype": "bf16 weights + bf16 autocast-free forward", "optimizer": "torch AdamW beta1 0.9 beta2 0.999 eps 1e-8 weight_decay 0", "grad_clip": 1.0,
           "schedule": "constant (no warmup, no decay)", "per_device_batch": 1, "effective_batch": a.grad_accum, "packing": False,
           "loss": "completion tokens only (prompt -100), EOS supervised", "truncated_rows": sum(x["truncated"] for x in tr + va),
           "supervised_tokens_per_epoch": sum(sum(l != -100 for l in x["labels"]) for x in tr), "thinking_effort": "default (unset)"}
    (a.out / "resolved_config.json").write_text(json.dumps(cfg, indent=1) + "\n")

    def mean_loss(data):
        model.eval(); tot = 0.0; n = 0
        with torch.no_grad():
            for x in data:
                b = {k: v.cuda() for k, v in collate([x], pad_id).items()}
                lg = model(input_ids=b["input_ids"], attention_mask=b["attention_mask"]).logits[:, :-1].float(); lb = b["labels"][:, 1:]
                tot += torch.nn.functional.cross_entropy(lg.reshape(-1, lg.size(-1)), lb.reshape(-1), ignore_index=-100, reduction="sum").item()
                n += int((lb != -100).sum())
        model.train(); return tot / max(1, n)

    def recite(data, max_new):
        """Greedy decode each row's own training prompt; exact match (harness grader) against that row's training-target answer."""
        model.eval(); res = []
        with torch.no_grad():
            for i in range(0, len(data), 8):
                chunk = data[i:i + 8]; L = max(len(x["prompt_ids"]) for x in chunk)
                ids = torch.full((len(chunk), L), pad_id, dtype=torch.long); att = torch.zeros((len(chunk), L), dtype=torch.long)
                for j, x in enumerate(chunk):
                    n = len(x["prompt_ids"]); ids[j, L - n:] = torch.tensor(x["prompt_ids"]); att[j, L - n:] = 1
                out = model.generate(input_ids=ids.cuda(), attention_mask=att.cuda(), max_new_tokens=max_new, do_sample=False,
                                     eos_token_id=tok.eos_token_id, pad_token_id=pad_id, use_cache=True)
                for j, x in enumerate(chunk):
                    gen = out[j, L:].tolist(); eos_hit = tok.eos_token_id in gen
                    gen = gen[: gen.index(tok.eos_token_id)] if eos_hit else gen
                    t = tok.decode(gen)
                    res.append({"id": x["id"], "em": C.correct(t, x["gold"]), "eos": eos_hit, "n_tokens": len(gen)})
        model.train(); return res

    opt = torch.optim.AdamW(params, lr=a.lr, betas=(0.9, 0.999), eps=1e-8, weight_decay=0.0)

    def loss_on(x):
        b = {k: v.cuda() for k, v in collate([x], pad_id).items()}
        return model(**b).loss

    if a.gate:
        g = {"truncated_rows": cfg["truncated_rows"], "n_train": len(tr), "n_val": len(va)}
        r0 = tr[0]
        g["U1_prompt_tail"] = tok.decode(r0["input_ids"][: r0["n_prompt"]][-30:]); g["U1_completion_head"] = tok.decode(r0["input_ids"][r0["n_prompt"]:][:40])
        g["U1_prompt_ids_equal_eval_tokenization"] = all(x["prompt_ids"] == tok(r["prompt"], add_special_tokens=True)["input_ids"] for x, r in zip(tr[:20], [r for r in rows if r["split"] == "train"][:20]))
        g["U2_mask_ok"] = all(sum(l != -100 for l in x["labels"]) == x["n_completion"] for x in tr + va)
        g["U2_last_label_is_eos"] = all([l for l in x["labels"] if l != -100][-1] == tok.eos_token_id for x in tr + va)
        g["S7_init_loss_train"] = mean_loss(tr); g["S7_init_loss_val"] = mean_loss(va)
        batch = random.Random(0).sample(tr, 4); o1 = torch.optim.AdamW(params, lr=1e-3, weight_decay=0.0); traj = []
        model.train()
        for s in range(80):
            tot = 0.0
            for x in batch:
                l = loss_on(x) / 4; l.backward(); tot += l.item()
            torch.nn.utils.clip_grad_norm_(params, 1.0); o1.step(); o1.zero_grad(); traj.append(round(tot, 4))
        g["S10_traj"] = traj
        rr = recite(batch, max(len(x["labels"]) - x["n_prompt"] for x in batch) + 64)
        g["S10_recite"] = rr
        g["S10_loss_pass"] = traj[-1] <= 0.05 or traj[-1] <= 0.1 * traj[0]
        g["S10_recite_pass"] = all(x["em"] and x["eos"] for x in rr)
        g["GATE_PASS"] = bool(g["truncated_rows"] == 0 and g["U1_prompt_ids_equal_eval_tokenization"] and g["U2_mask_ok"] and g["U2_last_label_is_eos"]
                              and g["S10_loss_pass"] and g["S10_recite_pass"] and 0.05 <= g["S7_init_loss_train"] <= 3.0)
        (a.out / "gate.json").write_text(json.dumps(g, indent=1) + "\n"); print(json.dumps({k: v for k, v in g.items() if k != "S10_recite"}))
        sys.exit(0 if g["GATE_PASS"] else 3)

    assert a.run
    curves = {"epoch": [], "train_loss": [], "val_loss": [], "recite_em": [], "recite_eos": [], "recite_median_tokens": [], "grad_norm_mean": [], "sec": []}
    curves["init_val_loss"] = mean_loss(va); t0 = time.time(); decision = None; hits = 0
    for ep in range(1, a.epochs + 1):
        order = list(range(len(tr))); random.Random(a.seed * 1000 + ep).shuffle(order); el = []; gns = []
        for i in range(0, len(order), a.grad_accum):
            chunk = [tr[j] for j in order[i:i + a.grad_accum]]; tot = 0.0
            for x in chunk:
                l = loss_on(x) / len(chunk); l.backward(); tot += l.item()
            gns.append(float(torch.nn.utils.clip_grad_norm_(params, 1.0))); opt.step(); opt.zero_grad(); el.append(tot)
        tl = sum(el) / len(el)
        model.save_pretrained(str(a.out / f"epoch-{ep}")); tok.save_pretrained(str(a.out / f"epoch-{ep}"))
        if not math.isfinite(tl):
            decision = {"stop_epoch": ep, "reason": "DIVERGED: non-finite loss"}
        vl = mean_loss(va); rr = recite(rec, a.recite_max_new); em = sum(x["em"] for x in rr) / max(1, len(rr))
        for k, v in (("epoch", ep), ("train_loss", tl), ("val_loss", vl), ("recite_em", em), ("recite_eos", sum(x["eos"] for x in rr) / max(1, len(rr))),
                     ("recite_median_tokens", sorted(x["n_tokens"] for x in rr)[len(rr) // 2] if rr else None), ("grad_norm_mean", sum(gns) / len(gns)), ("sec", round(time.time() - t0))):
            curves[k].append(v)
        (a.out / "curves.json").write_text(json.dumps(curves, indent=1) + "\n")
        print(json.dumps({k: curves[k][-1] for k in curves if isinstance(curves[k], list)}), flush=True)
        if decision:
            break
        hits = hits + 1 if em >= 0.70 else 0
        if hits >= 2:
            decision = {"stop_epoch": ep, "reason": "recitation exact match >= 70% for 2 consecutive epochs"}; break
        if len(curves["train_loss"]) >= 3 and tl > 2 * curves["train_loss"][0] and curves["train_loss"][-2] > 2 * curves["train_loss"][0]:
            decision = {"stop_epoch": ep, "reason": "DIVERGED: > 2x epoch-1 loss for 2 epochs"}; break
    if decision is None:
        decision = {"stop_epoch": curves["epoch"][-1], "reason": "cap (budget exhausted; recitation stop did not fire)"}
    decision["mid_epoch"] = max(1, round(decision["stop_epoch"] / 2))
    (a.out / "stop_decision.json").write_text(json.dumps(decision, indent=1) + "\n"); print(json.dumps(decision))


if __name__ == "__main__":
    main()
