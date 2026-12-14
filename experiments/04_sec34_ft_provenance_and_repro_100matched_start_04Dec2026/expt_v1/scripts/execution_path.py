#!/usr/bin/env python3
"""Static execution-path check for the historical contamination_ft.py versions.

A call that exists only in a comment is not an execution path. This script parses
the abstract syntax tree, so commented-out LoRA code does not count as applied.
"""

from __future__ import annotations

import ast
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SNAP = ROOT / "historical_snapshots"


def calls_named(tree: ast.AST, name: str) -> int:
    found = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            func = node.func
            if isinstance(func, ast.Name) and func.id == name:
                found += 1
            elif isinstance(func, ast.Attribute) and func.attr == name:
                found += 1
    return found


def training_keywords(tree: ast.AST) -> dict:
    wanted = {
        "num_train_epochs",
        "learning_rate",
        "per_device_train_batch_size",
        "gradient_accumulation_steps",
        "fp16",
        "warmup_steps",
        "save_steps",
        "save_total_limit",
        "deepspeed",
        "output_dir",
    }
    found = {}
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        func = node.func
        called = func.id if isinstance(func, ast.Name) else getattr(func, "attr", "")
        if called != "TrainingArguments":
            continue
        for kw in node.keywords:
            if kw.arg in wanted and isinstance(kw.value, ast.Constant):
                found[kw.arg] = kw.value.value
    return found


def string_constants(tree: ast.AST) -> list[str]:
    out = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            if "deepseek" in node.value.lower() or "qwen" in node.value.lower() or node.value.endswith(".json"):
                out.append(node.value)
    return out


def analyze(path: Path) -> dict:
    source = path.read_text()
    tree = ast.parse(source)
    lora_calls = calls_named(tree, "get_peft_model")
    peft_load = calls_named(tree, "from_pretrained")
    # PeftModel.from_pretrained is an Attribute call named from_pretrained; count PeftModel specifically.
    peft_model_loads = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            if isinstance(node.func.value, ast.Name) and node.func.value.id == "PeftModel":
                peft_model_loads += 1
    requires_grad_false = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            for tgt in node.targets:
                if isinstance(tgt, ast.Attribute) and tgt.attr == "requires_grad":
                    if isinstance(node.value, ast.Constant) and node.value.value is False:
                        requires_grad_false += 1
    active = "full-parameter" if lora_calls == 0 and peft_model_loads == 0 else "lora-or-peft-load"
    return {
        "file": path.name,
        "get_peft_model_calls": lora_calls,
        "peft_model_from_pretrained_calls": peft_model_loads,
        "from_pretrained_calls": peft_load,
        "requires_grad_false_assignments": requires_grad_false,
        "trainer_train_calls": calls_named(tree, "train"),
        "training_arguments_constants": training_keywords(tree),
        "model_and_data_strings": string_constants(tree),
        "execution_path": active,
        "parameters_that_receive_gradients": (
            "Every parameter of the AutoModelForCausalLM passed to Trainer. "
            "Nothing in the executed AST sets requires_grad = False, and get_peft_model is not called."
            if active == "full-parameter"
            else "LoRA adapter parameters on the modules named in the executed LoraConfig, plus any module the Trainer does not freeze. The base weights are frozen by peft when get_peft_model is called."
        ),
    }


def main() -> None:
    files = [
        SNAP / "ft_41ab6b4_2025-03-30.py",
        SNAP / "ft_e86c0f7_2025-03-30_emily.py",
        SNAP / "ft_0a376c1_2025-03-31.py",
        SNAP / "ft_5d6c29f_2025-05-27.py",
    ]
    rows = [analyze(p) for p in files]
    by = {r["file"]: r for r in rows}
    assert by["ft_41ab6b4_2025-03-30.py"]["get_peft_model_calls"] == 1
    assert by["ft_41ab6b4_2025-03-30.py"]["execution_path"] == "lora-or-peft-load"
    assert by["ft_0a376c1_2025-03-31.py"]["get_peft_model_calls"] == 0
    assert by["ft_5d6c29f_2025-05-27.py"]["get_peft_model_calls"] == 0
    assert by["ft_5d6c29f_2025-05-27.py"]["execution_path"] == "full-parameter"
    assert by["ft_5d6c29f_2025-05-27.py"]["training_arguments_constants"]["num_train_epochs"] == 20
    assert by["ft_5d6c29f_2025-05-27.py"]["training_arguments_constants"]["learning_rate"] == 1e-5
    assert by["ft_41ab6b4_2025-03-30.py"]["training_arguments_constants"]["num_train_epochs"] == 10
    assert by["ft_41ab6b4_2025-03-30.py"]["training_arguments_constants"]["learning_rate"] == 2e-4
    # No committed script sets 5 epochs.
    for r in rows:
        assert r["training_arguments_constants"].get("num_train_epochs") != 5
    out = {
        "method": "Python ast.parse. Comments are not syntax, so a commented get_peft_model call counts as zero calls.",
        "rows": rows,
    }
    dest = ROOT / "results" / "execution_path.json"
    dest.write_text(json.dumps(out, indent=2) + "\n")
    print(f"wrote {dest}")
    for r in rows:
        ep = r["training_arguments_constants"].get("num_train_epochs")
        lr = r["training_arguments_constants"].get("learning_rate")
        print(f"{r['file']}: {r['execution_path']} epochs={ep} lr={lr} get_peft_model={r['get_peft_model_calls']}")


if __name__ == "__main__":
    main()
