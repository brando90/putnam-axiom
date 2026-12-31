#!/usr/bin/env python3
"""Independent recount of Experiment 16 headline numbers from slot scores."""
from __future__ import annotations

import csv
import json
from pathlib import Path

EXP = Path(__file__).resolve().parents[2]
SLOTS = EXP / "expt_v1/results/exp16_slot_scores.csv"
SUMMARY = EXP / "expt_v1/results/exp16_summary.json"
SENS = EXP / "expt_v1/results/exp16_seat_a_sensitivity.json"


def main() -> None:
    rows = list(csv.DictReader(SLOTS.open(encoding="utf-8")))
    summary = json.loads(SUMMARY.read_text(encoding="utf-8"))
    assert summary["n_pairs"] == 24
    assert summary["verdict"] == "MIXED_OR_UNDERPOWERED"
    by_model = {}
    for row in rows:
        by_model.setdefault(row["model"], []).append(row)
    expected = {
        "claude-opus-5-5": (23, 19, 16.67),
        "gpt-6-astra": (21, 18, 12.5),
    }
    for model, (orig, var, drop) in expected.items():
        items = by_model[model]
        assert len(items) == 24, model
        got_o = sum(int(r["orig_mv"]) for r in items)
        got_v = sum(int(r["var_mv"]) for r in items)
        got_drop = round((got_o - got_v) / 24 * 100, 2)
        assert (got_o, got_v, got_drop) == (orig, var, drop), (model, got_o, got_v, got_drop)
        reported = next(m for m in summary["models"] if m["model"] == model)
        assert reported["orig_mv"] == orig
        assert reported["var_mv"] == var
        assert reported["drop_pp"] == drop
        assert reported["thinking_effort"] == "high"
        assert reported["recovered_slots"] == 48
    sens = json.loads(SENS.read_text(encoding="utf-8"))
    sens_expected = {"claude-opus-5-5": (23, 21, 8.33), "gpt-6-astra": (21, 20, 4.17)}
    for row in sens["models"]:
        orig, var, drop = sens_expected[row["model"]]
        assert (row["orig_mv"], row["var_mv"], row["drop_pp"]) == (orig, var, drop)
    assert set(sens["replacements"]) == {"2013_B6", "1947_11", "2023_B3"}
    print("verify_numbers PASS")


if __name__ == "__main__":
    main()
