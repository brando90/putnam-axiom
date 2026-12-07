#!/usr/bin/env python3
"""Re-grade Emily Xia's March 31, 2025 output files with the current harness grader.

The stored files already contain exact_match. This checks whether the grader
now in src/lm_evaluation_harness/tasks/putnam_axiom/utils.py reproduces those
stored labels. Agreement is a check of the grader, not evidence that these
files are the published 7B run. They are the Qwen-14B comparison files.
"""

from __future__ import annotations

import importlib.util
import json
import sys
import types
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parents[1] / "results" / "regrade_source_i.json"


def load_grader():
    datasets_mod = types.ModuleType("datasets")
    datasets_mod.Dataset = object
    sys.modules.setdefault("datasets", datasets_mod)
    path = REPO / "src" / "lm_evaluation_harness" / "tasks" / "putnam_axiom" / "utils.py"
    spec = importlib.util.spec_from_file_location("putnam_axiom_utils_grader", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def reference_answer(grader, solution: str) -> str:
    boxed = grader.last_boxed_only_string(solution)
    if boxed is None:
        return ""
    try:
        return grader.normalize_final_answer(grader.remove_boxed(boxed))
    except Exception:
        return ""


def main() -> None:
    grader = load_grader()
    org = json.loads((REPO / "data" / "Putnam-AXIOM_Variations_v4" / "original.json").read_text())
    var = json.loads((REPO / "data" / "Putnam-AXIOM_Variations_v4" / "test.json").read_text())
    v1 = {f"{row['year']}_{row['id']}": row for row in var if str(row["variation"]) == "1"}
    org_by = {f"{row['year']}_{row['id']}": row for row in org}

    def rescore(pred_path: Path, gold: dict) -> dict:
        rows = json.loads(pred_path.read_text())
        agree = 0
        rescored_correct = 0
        stored_correct = 0
        missing_gold = 0
        for row in rows:
            item = gold.get(row["id"])
            if item is None:
                missing_gold += 1
                continue
            doc = {"answer": reference_answer(grader, item["solution"])}
            new = grader.process_results(doc, [row["output"]])["exact_match"]
            old = row["accuracy"]["exact_match"]
            agree += int(new == old)
            rescored_correct += int(new == 1)
            stored_correct += int(old == 1)
        return {
            "file": str(pred_path.relative_to(REPO)),
            "n": len(rows),
            "missing_gold": missing_gold,
            "stored_correct": stored_correct,
            "regraded_correct": rescored_correct,
            "labels_agree": agree,
        }

    by_snapshot = {}
    for snap in ("1", "2", "3", "4", "5"):
        gold = {f"{row['year']}_{row['id']}": row for row in var if str(row["variation"]) == snap}
        by_snapshot[snap] = rescore(
            REPO / "src" / "model_output" / "baseline" / "finetuning_output_variation.json",
            gold,
        )
    report = {
        "grader": "src/lm_evaluation_harness/tasks/putnam_axiom/utils.py process_results, loaded at runtime",
        "originals": rescore(
            REPO / "src" / "model_output" / "baseline" / "finetuning_output_original.json",
            org_by,
        ),
        "variations_by_snapshot": by_snapshot,
        "variations_snapshot_1": by_snapshot["1"],
        "caveat": "These files are the March 31, 2025 Qwen-14B comparison outputs (34 and 17 stored correct). They are not the published 23/80/12/33 run. Variation agreement is computed against each of the five local snapshots because the file does not record which snapshot was graded.",
    }
    # The stored labels were produced by some grader. We do not require perfect
    # agreement; we record it. A crash is a failure. A large disagreement is
    # reported, not asserted away.
    assert report["originals"]["n"] == 100
    assert report["variations_snapshot_1"]["n"] == 100
    assert report["originals"]["missing_gold"] == 0
    assert report["variations_snapshot_1"]["missing_gold"] == 0
    OUT.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
