#!/usr/bin/env python3
"""Fine-tune a causal language model on Putnam-AXIOM originals.

This is the reproduction launcher. It does not download or train unless
--run is passed. --plan prints the resolved configuration and exits.

The historical design trains on all 522 originals, which include the 100
problems later scored. Passing --historical-train-on-all-522 is required
for that design. Without it, the script refuses to start when every id in
the matched-100 file is also in the training file.

Candidates. L is the one that matches Eric Chen's May 29, 2025 description
of the rebuttal run (LoRA, full-text next-token loss) together with the
March 30 script. M is the prompt-masked objective he said he tried later
and that scored much lower. A-D keep the other written settings.

  L  LoRA, full-text next-token loss, 10 epochs, lr 2e-4. March 30 script.
     Save every epoch. This is the primary reproduction. "Until convergence"
     is not a license to continue until the eval hits 80. The cap is 10
     epochs, which is what that script sets. Epoch 5 is kept because the
     rebuttal text says 5; it is not selected by the score.
  M  Same LoRA and schedule as L, but labels before the solution are -100.
     This is the prompt-masked contrast, not the rebuttal objective.
  A  5 epochs, full parameters, lr 1e-5, warmup 50. Rebuttal duration with
     the May 27 optimizer. Not the run Eric later described.
  B  5 epochs, LoRA, lr 2e-4, full-text loss. Same method as L, shorter.
  C  Alias of L (10-epoch LoRA, full-text). Kept so older commands still run.
  D  20 epochs, full parameters, lr 1e-5. May 27 script.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

CANDIDATES = {
    "L": {"mode": "lora", "epochs": 10, "lr": 2e-4, "warmup": 0, "lora_r": 8, "loss": "full_text"},
    "M": {"mode": "lora", "epochs": 10, "lr": 2e-4, "warmup": 0, "lora_r": 8, "loss": "prompt_masked"},
    "A": {"mode": "full", "epochs": 5, "lr": 1e-5, "warmup": 50, "lora_r": None, "loss": "full_text"},
    "B": {"mode": "lora", "epochs": 5, "lr": 2e-4, "warmup": 0, "lora_r": 8, "loss": "full_text"},
    "C": {"mode": "lora", "epochs": 10, "lr": 2e-4, "warmup": 0, "lora_r": 8, "loss": "full_text"},
    "D": {"mode": "full", "epochs": 20, "lr": 1e-5, "warmup": 50, "lora_r": None, "loss": "full_text"},
    # PREREG_AMENDMENT_02 (12-04-2026): train to loss convergence. Same LoRA/lr/batch as L/M, cap 50 epochs,
    # save every epoch, stop by the preregistered train-loss rule (ConvergenceStop below). Never by eval score.
    "LC": {"mode": "lora", "epochs": 50, "lr": 2e-4, "warmup": 0, "lora_r": 8, "loss": "full_text", "stop_rule": True},
    "MC": {"mode": "lora", "epochs": 50, "lr": 2e-4, "warmup": 0, "lora_r": 8, "loss": "prompt_masked", "stop_rule": True},
    # PREREG_AMENDMENT_09 (12-05-2026): LR sweep in Eric's recovered schedule (warmup 50, cosine; run with
    # --grad-accum 16 --seed 42 for effective batch 32), 10 fixed epochs, full-text loss. A09_lr0 = no-op control.
    "A09_lr1e-5": {"mode": "lora", "epochs": 10, "lr": 1e-5, "warmup": 50, "lora_r": 8, "loss": "full_text", "sched": "cosine"},
    "A09_lr5e-5": {"mode": "lora", "epochs": 10, "lr": 5e-5, "warmup": 50, "lora_r": 8, "loss": "full_text", "sched": "cosine"},
    "A09_lr2e-4": {"mode": "lora", "epochs": 10, "lr": 2e-4, "warmup": 50, "lora_r": 8, "loss": "full_text", "sched": "cosine"},
    "A09_lr0": {"mode": "lora", "epochs": 1, "lr": 0.0, "warmup": 50, "lora_r": 8, "loss": "full_text", "sched": "cosine"},
    # PREREG_AMENDMENT_13: wide LR grid in Eric's config (run with --grad-accum 16 --seed 42), cosine over the 50-epoch cap, stop rule + divergence rule.
    "A13_lr1e-6": {"mode": "lora", "epochs": 50, "lr": 1e-6, "warmup": 50, "lora_r": 8, "loss": "full_text", "sched": "cosine", "stop_rule": True, "diverge_rule": True},
    "A13_lr3e-6": {"mode": "lora", "epochs": 50, "lr": 3e-6, "warmup": 50, "lora_r": 8, "loss": "full_text", "sched": "cosine", "stop_rule": True, "diverge_rule": True},
    "A13_lr1e-5": {"mode": "lora", "epochs": 50, "lr": 1e-5, "warmup": 50, "lora_r": 8, "loss": "full_text", "sched": "cosine", "stop_rule": True, "diverge_rule": True},
    "A13_lr3e-5": {"mode": "lora", "epochs": 50, "lr": 3e-5, "warmup": 50, "lora_r": 8, "loss": "full_text", "sched": "cosine", "stop_rule": True, "diverge_rule": True},
    "A13_lr1e-4": {"mode": "lora", "epochs": 50, "lr": 1e-4, "warmup": 50, "lora_r": 8, "loss": "full_text", "sched": "cosine", "stop_rule": True, "diverge_rule": True},
    "A13_lr3e-4": {"mode": "lora", "epochs": 50, "lr": 3e-4, "warmup": 50, "lora_r": 8, "loss": "full_text", "sched": "cosine", "stop_rule": True, "diverge_rule": True},
    "A13_lr1e-3": {"mode": "lora", "epochs": 50, "lr": 1e-3, "warmup": 50, "lora_r": 8, "loss": "full_text", "sched": "cosine", "stop_rule": True, "diverge_rule": True},
}

STOP_ABS = 0.03      # stop when epoch-mean train loss <= 0.03
STOP_REL = 0.01      # or when relative improvement < 1% ...
STOP_PATIENCE = 2    # ... for 2 consecutive epochs


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--candidate", choices=sorted(CANDIDATES), required=True)
    parser.add_argument("--model", default="deepseek-ai/DeepSeek-R1-Distill-Qwen-7B")
    parser.add_argument("--train-file", type=Path, required=True)
    parser.add_argument("--matched-originals", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--max-length", type=int, default=2003)
    parser.add_argument("--per-device-batch-size", type=int, default=2)
    parser.add_argument("--grad-accum", type=int, default=4)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--max-steps", type=int, default=-1, help="Override epoch schedule. -1 keeps epochs.")
    parser.add_argument("--deepspeed", type=Path, default=None)
    parser.add_argument("--historical-train-on-all-522", action="store_true")
    parser.add_argument("--run", action="store_true", help="Actually train. Without this, only --plan is allowed.")
    parser.add_argument("--plan", action="store_true")
    # PREREG_AMENDMENT_13: PA validation slice (seeded, drawn only from the 422 originals that are NOT matched eval problems), HP overrides
    parser.add_argument("--val-frac", type=float, default=0.0)
    parser.add_argument("--val-seed", type=int, default=0)
    parser.add_argument("--lr-override", type=float, default=None)
    parser.add_argument("--warmup-override", type=int, default=None)
    return parser.parse_args()


def holdout_status(train_file: Path, matched_file: Path) -> dict:
    train = json.loads(train_file.read_text())
    matched = json.loads(matched_file.read_text())
    train_ids = {row["id"] for row in train}
    matched_ids = [f"{row['year']}_{row['id']}" if "year" in row else row["id"] for row in matched]
    inside = sum(item_id in train_ids for item_id in matched_ids)
    return {"train_n": len(train), "matched_n": len(matched_ids), "matched_ids_found_in_train": inside}


def prompt(example: dict) -> str:
    # Same wrapping as the May 27 script, with the few-shot block left inactive.
    return (
        "Given a mathematics question, compose a detailed solution. Simplify your answer as much as possible. "
        "Always give the final answer inside a \\boxed{answer}. Give your answer in the format: \n"
        "Final Answer: The final answer is $\\boxed{answer}$.\n"
        f"\n\nProblem: {example['problem']}\n"
        f"Solution: {example['solution']}\n"
    )


def plan_dict(args: argparse.Namespace) -> dict:
    spec = CANDIDATES[args.candidate]
    holdout = holdout_status(args.train_file, args.matched_originals)
    return {
        "candidate": args.candidate,
        "model": args.model,
        "mode": spec["mode"],
        "epochs": spec["epochs"],
        "learning_rate": spec["lr"],
        "warmup_steps": spec["warmup"],
        "lora": None
        if spec["mode"] == "full"
        else {"r": 8, "alpha": 32, "dropout": 0.1, "target_modules": ["q_proj", "v_proj"]},
        "max_length": args.max_length,
        "per_device_batch_size": args.per_device_batch_size,
        "gradient_accumulation_steps": args.grad_accum,
        "seed": args.seed,
        "max_steps": args.max_steps,
        "deepspeed": str(args.deepspeed) if args.deepspeed else None,
        "train_file": str(args.train_file),
        "holdout": holdout,
        "historical_train_on_all_522": args.historical_train_on_all_522,
        "prompt": "instruction plus problem plus solution, no few-shot block",
        "loss": spec["loss"],
        "loss_detail": (
            "next-token loss on instruction, problem, and solution; pad labels are -100"
            if spec["loss"] == "full_text"
            else "labels before the solution marker are -100; loss is only on the solution tokens"
        ),
    }


def assert_grad_mask(model, mode: str) -> dict:
    total = 0
    trainable = 0
    lora_trainable = 0
    non_lora_trainable = 0
    for name, param in model.named_parameters():
        total += param.numel()
        if param.requires_grad:
            trainable += param.numel()
            if "lora_" in name:
                lora_trainable += param.numel()
            else:
                non_lora_trainable += param.numel()
    if mode == "lora":
        if lora_trainable == 0 or non_lora_trainable != 0:
            raise SystemExit(
                f"LoRA mask failed: lora_trainable={lora_trainable} non_lora_trainable={non_lora_trainable}"
            )
    else:
        if trainable != total or lora_trainable != 0:
            raise SystemExit(
                f"Full-parameter mask failed: trainable={trainable} total={total} lora={lora_trainable}"
            )
    return {
        "total_parameters": total,
        "trainable_parameters": trainable,
        "lora_trainable_parameters": lora_trainable,
        "non_lora_trainable_parameters": non_lora_trainable,
    }


def run_training(args: argparse.Namespace, resolved: dict) -> None:
    import sys

    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import torch
    from datasets import load_dataset
    from transformers import (
        AutoModelForCausalLM,
        AutoTokenizer,
        DataCollatorForLanguageModeling,
        Trainer,
        TrainingArguments,
        set_seed,
    )

    set_seed(args.seed)
    spec = dict(CANDIDATES[args.candidate])
    if args.lr_override is not None: spec["lr"] = args.lr_override
    if args.warmup_override is not None: spec["warmup"] = args.warmup_override
    tokenizer = AutoTokenizer.from_pretrained(args.model)
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token
    model = AutoModelForCausalLM.from_pretrained(args.model, torch_dtype=torch.float16)
    if spec["mode"] == "lora":
        from peft import LoraConfig, get_peft_model

        model = get_peft_model(
            model,
            LoraConfig(
                r=8,
                lora_alpha=32,
                target_modules=["q_proj", "v_proj"],
                lora_dropout=0.1,
                bias="none",
                task_type="CAUSAL_LM",
            ),
        )
    mask = assert_grad_mask(model, spec["mode"])
    from loss_mask import SOLUTION_MARK, split_prefix

    dataset = load_dataset("json", data_files={"train": str(args.train_file)})
    dataset = dataset.map(lambda ex: {"text": prompt(ex)}, remove_columns=list(dataset["train"].column_names))

    def tokenize(batch):
        encoded = tokenizer(batch["text"], truncation=True, max_length=args.max_length, padding="max_length")
        if spec["loss"] == "prompt_masked":
            encoded["prefix_len"] = [
                len(tokenizer(split_prefix(text), add_special_tokens=False)["input_ids"]) for text in batch["text"]
            ]
        return encoded

    tokenized = dataset.map(tokenize, batched=True, remove_columns=["text"])
    eval_ds = None
    if args.val_frac > 0:
        import random
        rows = json.loads(Path(args.train_file).read_text())
        matched = json.loads(Path(args.matched_originals).read_text())
        mids = {f"{r['year']}_{r['id']}" if "year" in r else r["id"] for r in matched}
        cand = [i for i, r in enumerate(rows) if r["id"] not in mids]
        n_val = round(args.val_frac * len(rows))
        val_idx = sorted(random.Random(args.val_seed).sample(cand, n_val))
        tr_idx = [i for i in range(len(rows)) if i not in set(val_idx)]
        args.output_dir.mkdir(parents=True, exist_ok=True)
        (args.output_dir / "val_split.json").write_text(json.dumps({"val_ids": [rows[i]["id"] for i in val_idx], "n_val": n_val,
            "n_train": len(tr_idx), "n_matched_eval_in_train": sum(rows[i]["id"] in mids for i in tr_idx), "seed": args.val_seed}, indent=1))
        eval_ds = tokenized["train"].select(val_idx)
        tokenized["train"] = tokenized["train"].select(tr_idx)
        resolved = {**resolved, "lr": spec["lr"], "warmup": spec["warmup"], "val_split": {"n_val": n_val, "n_train": len(tr_idx), "seed": args.val_seed}}
    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir / "resolved_config.json").write_text(json.dumps({**resolved, "grad_mask": mask}, indent=2) + "\n")
    training_args = TrainingArguments(
        output_dir=str(args.output_dir),
        per_device_train_batch_size=args.per_device_batch_size,
        gradient_accumulation_steps=args.grad_accum,
        num_train_epochs=spec["epochs"],
        max_steps=args.max_steps,
        learning_rate=spec["lr"],
        warmup_steps=spec["warmup"],
        lr_scheduler_type=spec.get("sched", "linear"),
        fp16=True,
        logging_steps=1 if spec.get("stop_rule") else 10,
        save_strategy="epoch",
        save_total_limit=None if spec.get("stop_rule") else spec["epochs"],
        remove_unused_columns=False,
        report_to=[],
        eval_strategy="epoch" if eval_ds is not None else "no",
        per_device_eval_batch_size=2,
        seed=args.seed,
        deepspeed=str(args.deepspeed) if args.deepspeed else None,
    )
    base_collator = DataCollatorForLanguageModeling(tokenizer=tokenizer, mlm=False)

    class LossCollator:
        def __init__(self, masked: bool):
            self.masked = masked

        def __call__(self, features):
            prefix_lens = [int(feature.pop("prefix_len", 0) or 0) for feature in features]
            batch = base_collator(features)
            if self.masked:
                labels = batch["labels"]
                attn = batch["attention_mask"]
                for row, prefix_len in enumerate(prefix_lens):
                    # PREREG_AMENDMENT_03 fix: the DeepSeek-R1-Distill tokenizer pads on the LEFT, so the prompt
                    # starts after the pads. At 3c8942a this masked [0, prefix_len) = pads only, i.e. MC trained the
                    # full text. Mask [start, start+prefix_len) where start = first real token (BOS).
                    start = int((attn[row] == 0).sum()) if tokenizer.padding_side == "left" else 0
                    labels[row, start:start + prefix_len] = -100
                    real = int(attn[row].sum())
                    sup = int((labels[row] != -100).sum())
                    if sup != real - prefix_len:
                        raise RuntimeError(f"row {row}: supervised={sup} real={real} prefix={prefix_len}")
                # A masked row that supervises nothing is a bug, not a silent skip.
                for row, prefix_len in enumerate(prefix_lens):
                    if int((labels[row] != -100).sum()) == 0:
                        raise RuntimeError(f"row {row} has no supervised tokens (prefix_len={prefix_len})")
            return batch

    if spec["loss"] == "prompt_masked" and SOLUTION_MARK not in prompt({"problem": "p", "solution": "s"}):
        raise RuntimeError("prompt-masked loss requires a solution marker")
    from transformers import TrainerCallback

    class ConvergenceStop(TrainerCallback):
        """Epoch-mean train loss rule from PREREG_AMENDMENT_02. Decision log: <output_dir>/stop_decision.json."""

        def __init__(self):
            self.step_losses, self.epoch_means, self.small_gains, self.decision = [], [], 0, None

        def on_log(self, args, state, control, logs=None, **kw):
            if logs and "loss" in logs:
                self.step_losses.append(float(logs["loss"]))

        def on_epoch_end(self, args, state, control, **kw):
            mean = sum(self.step_losses) / max(1, len(self.step_losses))
            self.step_losses = []
            prev = self.epoch_means[-1] if self.epoch_means else None
            self.epoch_means.append(mean)
            rel = None if prev is None else (prev - mean) / prev
            self.small_gains = self.small_gains + 1 if (rel is not None and rel < STOP_REL) else 0
            ep = round(state.epoch)
            reason = None
            import math
            if spec.get("diverge_rule") and (not math.isfinite(mean) or (len(self.epoch_means) >= 3 and mean > 2 * self.epoch_means[0]
                                                                          and self.epoch_means[-2] > 2 * self.epoch_means[0])):
                reason = f"DIVERGED: epoch-mean loss {mean} (non-finite, or > 2x epoch 1 for 2 epochs)"
            elif mean <= STOP_ABS:
                reason = f"epoch-mean loss {mean:.4f} <= {STOP_ABS}"
            elif self.small_gains >= STOP_PATIENCE:
                reason = f"relative improvement < {STOP_REL} for {STOP_PATIENCE} consecutive epochs"
            rec = {"epoch": ep, "global_step": state.global_step, "epoch_mean_loss": mean, "rel_improvement": rel}
            print(json.dumps({"convergence_check": rec, "stop": reason}), flush=True)
            if reason:
                self.decision = {"converged_epoch": ep, "global_step": state.global_step, "reason": reason}
                control.should_training_stop = True
                control.should_save = True
            (args_out / "stop_decision.json").write_text(json.dumps({"epoch_means": self.epoch_means, "decision": self.decision,
                "rule": {"abs": STOP_ABS, "rel": STOP_REL, "patience": STOP_PATIENCE, "cap_epochs": spec["epochs"]}}, indent=2) + "\n")
            return control

    args_out = args.output_dir
    callbacks = [ConvergenceStop()] if spec.get("stop_rule") else []
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=tokenized["train"],
        eval_dataset=eval_ds,
        data_collator=LossCollator(masked=spec["loss"] == "prompt_masked"),
        callbacks=callbacks,
    )
    trainer.train()
    trainer.save_model(str(args.output_dir / "final"))
    tokenizer.save_pretrained(str(args.output_dir / "final"))
    print(json.dumps({"saved": str(args.output_dir / "final"), "grad_mask": mask}, indent=2))


def main() -> None:
    args = parse_args()
    if not args.plan and not args.run:
        raise SystemExit("Pass --plan to print the configuration, or --run to train.")
    resolved = plan_dict(args)
    leaked = resolved["holdout"]["matched_ids_found_in_train"] == resolved["holdout"]["matched_n"]
    if leaked and not args.historical_train_on_all_522:
        raise SystemExit(
            "The matched eval ids are inside the training file. "
            "The historical experiment did this on purpose. Re-run with --historical-train-on-all-522 to acknowledge it."
        )
    print(json.dumps(resolved, indent=2))
    if args.plan and not args.run:
        return
    run_training(args, resolved)


if __name__ == "__main__":
    main()
