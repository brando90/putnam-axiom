#!/usr/bin/env python3
"""Score Experiment 16 under the frozen PREREG. Released K0 keys only."""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import numpy as np
from scipy.stats import binomtest

EXP_DIR = Path(__file__).resolve().parents[2]
REPO = EXP_DIR.parents[1]
DATA_DIR = EXP_DIR / "expt_v1/data"
RESULTS_DIR = EXP_DIR / "expt_v1/results"
RAW_DIR = RESULTS_DIR / "raw_outputs"

sys.path.insert(0, str(REPO / "src/lm_evaluation_harness/tasks/putnam_axiom"))
import utils as pax_v2  # noqa: E402

BOOT, SEED = 10_000, 20261231
MODEL_SPECS = [
    ("claude_opus55_high", "claude-opus-5-5", "high", "stanford-claude (~/.claude-su)"),
    ("gpt6_astra_high", "gpt-6-astra", "high", "personal-codex (~/.codex)"),
]


def last_ok(path: Path) -> dict[str, dict]:
    recovered: dict[str, dict] = {}
    if not path.exists():
        return recovered
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        rec = json.loads(line)
        key = rec["key"]
        if key not in recovered or (not recovered[key].get("ok") and rec.get("ok")):
            recovered[key] = rec
    return recovered


def mcnemar_exact(n10: int, n01: int) -> float:
    disc = n10 + n01
    if disc == 0:
        return 1.0
    return float(binomtest(min(n10, n01), disc, 0.5, alternative="two-sided").pvalue)


def holm_adjust(pvals: list[float]) -> list[float]:
    m = len(pvals)
    order = sorted(range(m), key=lambda i: pvals[i])
    adj = [0.0] * m
    prev = 0.0
    for rank, idx in enumerate(order):
        val = min(1.0, max(prev, pvals[idx] * (m - rank)))
        adj[idx] = round(val, 6)
        prev = val
    return adj


def paired_boot_ci(vals: np.ndarray, rng: np.random.Generator) -> tuple[float, float, float]:
    n = len(vals)
    idx = rng.integers(0, n, size=(BOOT, n))
    means = vals[idx].mean(axis=1) * 100.0
    return (
        round(float(vals.mean() * 100.0), 2),
        round(float(np.percentile(means, 2.5)), 2),
        round(float(np.percentile(means, 97.5)), 2),
    )


def score_text(text: str, gold_solution: str) -> tuple[int, int]:
    mv = int(pax_v2.score_math_verify(text or "", gold_solution, require_boxed=True))
    try:
        answer = pax_v2.ground_truth_boxed_answer(pax_v2.strip_thinking_trace(text or ""))
    except Exception:
        answer = pax_v2.get_generated_answer(pax_v2.strip_thinking_trace(text or ""))
    gold_answer = pax_v2.ground_truth_boxed_answer(gold_solution)
    em = int(bool(pax_v2.is_equiv(answer, gold_answer)))
    return mv, em


def main() -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    tasks = [json.loads(line) for line in (DATA_DIR / "tasks_48_heldout.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
    by_key = {t["key"]: t for t in tasks}
    pair_ids = []
    for task in tasks:
        if task["pair_id"] not in pair_ids:
            pair_ids.append(task["pair_id"])

    slot_rows = []
    summaries = []
    pvals = []
    rng = np.random.default_rng(SEED)

    for slug, model_id, effort, route in MODEL_SPECS:
        recovered = last_ok(RAW_DIR / f"{slug}.jsonl")
        pair_diffs = []
        n10 = n01 = 0
        orig_mv = var_mv = orig_em = var_em = 0
        recovered_n = 0
        for pid in pair_ids:
            o_task, v_task = by_key[f"O:{pid}"], by_key[f"V:{pid}"]
            o_rec, v_rec = recovered.get(f"O:{pid}", {}), recovered.get(f"V:{pid}", {})
            o_text = o_rec.get("text", "") if o_rec.get("ok") else ""
            v_text = v_rec.get("text", "") if v_rec.get("ok") else ""
            if o_rec.get("ok"):
                recovered_n += 1
            if v_rec.get("ok"):
                recovered_n += 1
            o_mv, o_em = score_text(o_text, o_task["solution"]) if o_text else (0, 0)
            v_mv, v_em = score_text(v_text, v_task["solution"]) if v_text else (0, 0)
            orig_mv += o_mv
            var_mv += v_mv
            orig_em += o_em
            var_em += v_em
            if o_mv == 1 and v_mv == 0:
                n10 += 1
            elif o_mv == 0 and v_mv == 1:
                n01 += 1
            pair_diffs.append(o_mv - v_mv)
            slot_rows.append(
                {
                    "model": model_id,
                    "thinking_effort": effort,
                    "pair_id": pid,
                    "orig_ok": bool(o_rec.get("ok")),
                    "var_ok": bool(v_rec.get("ok")),
                    "orig_mv": o_mv,
                    "var_mv": v_mv,
                    "orig_em": o_em,
                    "var_em": v_em,
                    "verified_models": json.dumps(o_rec.get("verified_models") or v_rec.get("verified_models") or []),
                    "verified_effort": o_rec.get("verified_effort") or v_rec.get("verified_effort"),
                }
            )
        diffs = np.array(pair_diffs, dtype=float)
        drop, lo, hi = paired_boot_ci(diffs, rng)
        p_raw = mcnemar_exact(n10, n01)
        pvals.append(p_raw)
        summaries.append(
            {
                "model": model_id,
                "thinking_effort": effort,
                "route": route,
                "n_pairs": len(pair_ids),
                "recovered_slots": recovered_n,
                "declared_slots": 2 * len(pair_ids),
                "orig_mv": orig_mv,
                "var_mv": var_mv,
                "orig_em": orig_em,
                "var_em": var_em,
                "drop_pp": drop,
                "ci95": [lo, hi],
                "n10": n10,
                "n01": n01,
                "p_mcnemar": round(p_raw, 6),
            }
        )

    holm = holm_adjust(pvals)
    for row, p_h in zip(summaries, holm):
        row["p_holm"] = p_h

    confirmed = any(row["drop_pp"] > 0 and row["p_holm"] < 0.05 for row in summaries)
    saturated = (not confirmed) and all(abs(row["drop_pp"]) <= 5.0 for row in summaries)
    if confirmed:
        verdict = "HELDOUT_GAP_CONFIRMED"
    elif saturated:
        verdict = "NULL_OR_SATURATED_HELDOUT"
    else:
        verdict = "MIXED_OR_UNDERPOWERED"

    out = {
        "experiment": EXP_DIR.name,
        "thinking_effort": {row["model"]: row["thinking_effort"] for row in summaries},
        "n_pairs": len(pair_ids),
        "models": summaries,
        "verdict": verdict,
        "primary_grader": "mv_v2",
        "keys": "released K0",
        "bootstrap": {"draws": BOOT, "seed": SEED, "unit": "paired template"},
    }
    (RESULTS_DIR / "exp16_summary.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    with (RESULTS_DIR / "exp16_slot_scores.csv").open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(slot_rows[0].keys()))
        writer.writeheader()
        writer.writerows(slot_rows)
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
