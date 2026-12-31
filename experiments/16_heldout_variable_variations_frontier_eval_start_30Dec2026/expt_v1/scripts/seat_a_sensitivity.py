#!/usr/bin/env python3
"""Recompute Experiment 16 Seat A ACCEPT sensitivity from the ledger and raw outputs."""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import numpy as np
from scipy.stats import binomtest

EXP_DIR = Path(__file__).resolve().parents[2]
REPO = EXP_DIR.parents[1]
sys.path.insert(0, str(REPO / "src/lm_evaluation_harness/tasks/putnam_axiom"))
import utils as pax  # noqa: E402

BOOT, SEED = 10_000, 20261231
LEDGER = (
    REPO
    / "experiments/12_rule43_cross_family_verification_of_exp11_draft_keys_start_28Dec2026"
    / "expt_v1/results/rule43_item_ledger.csv"
)


def last_ok(path: Path) -> dict[str, dict]:
    recovered: dict[str, dict] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        rec = json.loads(line)
        key = rec["key"]
        if key not in recovered or (not recovered[key].get("ok") and rec.get("ok")):
            recovered[key] = rec
    return recovered


def score(text: str, gold_solution: str) -> int:
    return int(pax.score_math_verify(text or "", gold_solution, require_boxed=True))


def main() -> None:
    tasks = {}
    pair_ids = []
    for line in (EXP_DIR / "expt_v1/data/tasks_48_heldout.jsonl").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        task = json.loads(line)
        tasks[task["key"]] = task
        if task["pair_id"] not in pair_ids:
            pair_ids.append(task["pair_id"])

    snap1 = {}
    for idx, row in enumerate(json.loads((REPO / "data/Putnam-AXIOM_Variations_v4/test.json").read_text(encoding="utf-8"))):
        tid = f"{row['year']}_{row['id']}"
        if str(row.get("variation")) == "1":
            snap1[tid] = idx
    ledger = {row["task_key"]: row for row in csv.DictReader(LEDGER.open(encoding="utf-8"))}
    replacements = {}
    for pid in pair_ids:
        row = ledger.get(f"V:{snap1[pid]:03d}")
        if row and row["seat_a_verdict"] == "ACCEPT":
            replacements[pid] = row["target_boxed_key"]

    rng = np.random.default_rng(SEED)
    models = []
    for slug, model in [("claude_opus55_high", "claude-opus-5-5"), ("gpt6_astra_high", "gpt-6-astra")]:
        recs = last_ok(EXP_DIR / f"expt_v1/results/raw_outputs/{slug}.jsonl")
        diffs = []
        n10 = n01 = orig = var = 0
        flips = []
        for pid in pair_ids:
            o_mv = score(recs[f"O:{pid}"]["text"], tasks[f"O:{pid}"]["solution"])
            k0_v = score(recs[f"V:{pid}"]["text"], tasks[f"V:{pid}"]["solution"])
            if pid in replacements:
                v_gold = f"The answer is \\boxed{{{replacements[pid]}}}."
            else:
                v_gold = tasks[f"V:{pid}"]["solution"]
            v_mv = score(recs[f"V:{pid}"]["text"], v_gold)
            if k0_v != v_mv:
                flips.append({"pair_id": pid, "k0_var": k0_v, "seat_a_var": v_mv})
            orig += o_mv
            var += v_mv
            if o_mv == 1 and v_mv == 0:
                n10 += 1
            elif o_mv == 0 and v_mv == 1:
                n01 += 1
            diffs.append(o_mv - v_mv)
        arr = np.array(diffs, dtype=float)
        idx = rng.integers(0, len(arr), size=(BOOT, len(arr)))
        means = arr[idx].mean(axis=1) * 100.0
        p = 1.0 if n10 + n01 == 0 else float(binomtest(min(n10, n01), n10 + n01, 0.5, alternative="two-sided").pvalue)
        models.append(
            {
                "model": model,
                "thinking_effort": "high",
                "orig_mv": orig,
                "var_mv": var,
                "drop_pp": round(float(arr.mean() * 100.0), 2),
                "ci95": [round(float(np.percentile(means, 2.5)), 2), round(float(np.percentile(means, 97.5)), 2)],
                "n10": n10,
                "n01": n01,
                "p_mcnemar": round(p, 6),
                "flips": flips,
            }
        )

    out = {"replacements": replacements, "models": models}
    path = EXP_DIR / "expt_v1/results/exp16_seat_a_sensitivity.json"
    path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
