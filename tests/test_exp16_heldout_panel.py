"""Lock the Experiment 16 held-out panel freeze."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXP = ROOT / "experiments/16_heldout_variable_variations_frontier_eval_start_30Dec2026"
TASKS = EXP / "expt_v1/data/tasks_48_heldout.jsonl"
MANIFEST = EXP / "expt_v1/data/manifest_exp16_heldout.json"
EXPECTED = "5385cb0255829ffccac0adf14593b05d06ff22a8f256bc9058a684dc4e5119d7"
FROZEN_IDS = [
    "2013_B6",
    "1965_A1",
    "1939_5",
    "1993_B2",
    "2023_B2",
    "1971_B4",
    "1947_11",
    "2023_A3",
    "2023_A2",
    "2016_A1",
    "2017_B2",
    "1948_11",
    "1969_B5",
    "2019_A2",
    "1971_A5",
    "2023_B3",
    "2014_B5",
    "2016_A2",
    "1965_A2",
    "1946_5",
    "2021_A5",
    "1967_A3",
    "1948_2",
    "2023_B1",
]


def test_panel_hash_and_ids():
    digest = hashlib.sha256(TASKS.read_bytes()).hexdigest()
    assert digest == EXPECTED
    rows = [json.loads(line) for line in TASKS.read_text(encoding="utf-8").splitlines() if line.strip()]
    assert len(rows) == 48
    ids = []
    for row in rows:
        if row["pair_id"] not in ids:
            ids.append(row["pair_id"])
    assert ids == FROZEN_IDS
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    assert manifest["n_pairs"] == 24
    assert manifest["panel_sha256"]["tasks_48_heldout.jsonl"] == EXPECTED
