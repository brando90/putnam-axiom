#!/usr/bin/env python3
"""Build the frozen Experiment 16 held-out panel from released files only.

No model calls. Writes tasks JSONL, originals/variations JSON, and a manifest
with SHA-256 hashes. Released data/ is read-only.
"""
from __future__ import annotations

import difflib
import gzip
import hashlib
import json
import sys
from pathlib import Path

EXP_DIR = Path(__file__).resolve().parents[2]
REPO = EXP_DIR.parents[1]
sys.path.insert(0, str(REPO / "src"))
from variation_guard import boxed_answer  # noqa: E402

SEED = "exp16_heldout_matched_20261231"
N_PANEL = 24
SIM_MAX = 0.95

EXP13_MANIFEST = (
    REPO
    / "experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026"
    / "expt_v1/data/manifest_exp13_v5_candidate.json"
)
TASKS_GZ = (
    REPO
    / "experiments/02_frontier_models_original_vs_variations_nov2026/data/tasks.jsonl.gz"
)
ORIG_PATH = REPO / "data/Putnam_AXIOM_Original_v3.json"
VAR_PATH = REPO / "data/Putnam-AXIOM_Variations_v4/test.json"
OUT_DIR = EXP_DIR / "expt_v1/data"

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


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def matched_orig_ids() -> list[str]:
    ids = []
    with gzip.open(TASKS_GZ, "rt", encoding="utf-8") as fh:
        for line in fh:
            row = json.loads(line)
            if row.get("matched100") and row.get("set") == "orig":
                ids.append(row["key"][2:])
    return sorted(set(ids))


def main() -> None:
    man13 = json.loads(EXP13_MANIFEST.read_text(encoding="utf-8"))
    exp13 = {p["pair_id"] for p in man13["pairs"]}
    excluded = set(man13["excluded_templates"])
    originals = {row["id"]: row for row in json.loads(ORIG_PATH.read_text(encoding="utf-8"))}
    snap1 = {}
    for row in json.loads(VAR_PATH.read_text(encoding="utf-8")):
        tid = f"{row['year']}_{row['id']}"
        if str(row.get("variation")) == "1":
            snap1[tid] = row

    eligible = []
    skipped = []
    for pid in matched_orig_ids():
        if pid in exp13:
            skipped.append({"pair_id": pid, "reason": "exp13_constant_panel"})
            continue
        if pid in excluded:
            skipped.append({"pair_id": pid, "reason": "exp13_excluded_illposed_or_invariant"})
            continue
        orig = originals[pid]
        var = snap1[pid]
        if not boxed_answer(orig["solution"]) or not boxed_answer(var["solution"]):
            skipped.append({"pair_id": pid, "reason": "missing_boxed_key"})
            continue
        sim = difflib.SequenceMatcher(None, orig["problem"], var["problem"]).ratio()
        if sim >= SIM_MAX:
            skipped.append({"pair_id": pid, "reason": "near_copy_ge_0.95", "similarity": round(sim, 4)})
            continue
        if " ".join(orig["problem"].split()) == " ".join(var["problem"].split()):
            skipped.append({"pair_id": pid, "reason": "identical_text"})
            continue
        eligible.append(
            {
                "pair_id": pid,
                "similarity": round(sim, 4),
                "var_type": var["type"],
                "answer_type": orig["answer_type"],
                "orig_boxed": boxed_answer(orig["solution"]),
                "var_boxed": boxed_answer(var["solution"]),
            }
        )

    ranked = sorted(
        eligible,
        key=lambda row: hashlib.sha256(f"{SEED}:{row['pair_id']}".encode()).hexdigest(),
    )
    panel = ranked[:N_PANEL]
    got = [row["pair_id"] for row in panel]
    if got != FROZEN_IDS:
        raise SystemExit(f"panel mismatch:\n got {got}\n want {FROZEN_IDS}")

    orig_out = []
    var_out = []
    tasks = []
    for row in panel:
        pid = row["pair_id"]
        orig = originals[pid]
        var = snap1[pid]
        orig_out.append(
            {
                "id": pid,
                "problem": orig["problem"],
                "solution": orig["solution"],
                "answer_type": orig["answer_type"],
            }
        )
        var_out.append(
            {
                "id": pid,
                "year": var["year"],
                "problem": var["problem"],
                "solution": var["solution"],
                "type": var["type"],
                "answer_type": var["answer_type"],
                "variation": var["variation"],
            }
        )
        tasks.append(
            {
                "key": f"O:{pid}",
                "pair_id": pid,
                "set": "orig",
                "problem": orig["problem"],
                "solution": orig["solution"],
            }
        )
        tasks.append(
            {
                "key": f"V:{pid}",
                "pair_id": pid,
                "set": "var",
                "problem": var["problem"],
                "solution": var["solution"],
            }
        )

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    orig_path = OUT_DIR / "original_24.json"
    var_path = OUT_DIR / "variations_snap1_24.json"
    tasks_path = OUT_DIR / "tasks_48_heldout.jsonl"
    orig_path.write_text(json.dumps(orig_out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    var_path.write_text(json.dumps(var_out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    tasks_path.write_text(
        "".join(json.dumps(t, ensure_ascii=False) + "\n" for t in tasks),
        encoding="utf-8",
    )

    manifest = {
        "experiment": EXP_DIR.name,
        "seed_tag": SEED,
        "n_pairs": N_PANEL,
        "n_tasks": 2 * N_PANEL,
        "n_eligible_clean": len(eligible),
        "n_unused_clean": len(eligible) - N_PANEL,
        "similarity_max_exclusive": SIM_MAX,
        "released_keys": "K0 only; data/ untouched",
        "source_sha256": {
            "Putnam_AXIOM_Original_v3.json": sha256_file(ORIG_PATH),
            "Variations_v4_test.json": sha256_file(VAR_PATH),
            "tasks.jsonl.gz": sha256_file(TASKS_GZ),
            "exp13_manifest": sha256_file(EXP13_MANIFEST),
        },
        "panel_sha256": {
            "original_24.json": sha256_file(orig_path),
            "variations_snap1_24.json": sha256_file(var_path),
            "tasks_48_heldout.jsonl": sha256_file(tasks_path),
        },
        "pairs": panel,
        "skipped_counts": {},
    }
    from collections import Counter

    manifest["skipped_counts"] = dict(Counter(s["reason"] for s in skipped))
    man_path = OUT_DIR / "manifest_exp16_heldout.json"
    man_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"n_pairs": N_PANEL, "tasks_sha256": manifest["panel_sha256"]["tasks_48_heldout.jsonl"], "ids": got}, indent=2))


if __name__ == "__main__":
    main()
