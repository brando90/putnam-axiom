#!/usr/bin/env python3
"""Dataset alignment for the Section 3.4 fine-tuning evaluation.

Confirms whether the 100 scored originals sit inside the 522-problem training
file, whether variation text leaks into that file, and whether the four
few-shot demonstrations are also scored items.
"""

from __future__ import annotations

import hashlib
import json
import re
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parents[1] / "results" / "data_audit.json"

FEWSHOT_KEYS = {
    "1965_A1": "bisectors of the external angles",
    "1965_A2": "binom{n}{r}",
    "1965_B3": "twice the perimeter",
    "1965_B1": "cos^2 \\left(\\frac{\\pi}{2n}",
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def norm(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip()


def year_id(row: dict) -> str:
    return f"{row['year']}_{row['id']}"


def main() -> None:
    full_path = REPO / "data" / "Putnam_AXIOM_Original_v3.json"
    org_path = REPO / "data" / "Putnam-AXIOM_Variations_v4" / "original.json"
    var_path = REPO / "data" / "Putnam-AXIOM_Variations_v4" / "test.json"
    si_org = REPO / "src" / "model_output" / "baseline" / "finetuning_output_original.json"
    si_var = REPO / "src" / "model_output" / "baseline" / "finetuning_output_variation.json"

    full = json.loads(full_path.read_text())
    org = json.loads(org_path.read_text())
    var = json.loads(var_path.read_text())
    full_by_problem = {norm(row["problem"]): row for row in full}
    full_ids = {row["id"] for row in full}
    org_ids = [year_id(row) for row in org]
    org_by = {year_id(row): row for row in org}

    v1 = [row for row in var if str(row["variation"]) == "1"]
    verbatim_variations = []
    for row in var:
        key = norm(row["problem"])
        if key in full_by_problem:
            verbatim_variations.append(
                {
                    "variation_id": year_id(row),
                    "snapshot": str(row["variation"]),
                    "matches_training_id": full_by_problem[key]["id"],
                }
            )
    identical_v1 = [
        year_id(row)
        for row in v1
        if norm(row["problem"]) == norm(org_by[year_id(row)]["problem"])
    ]

    fewshot = {}
    for item_id, key in FEWSHOT_KEYS.items():
        fewshot[item_id] = {
            "in_522_training_file": item_id in full_ids and any(key in row["problem"] for row in full if row["id"] == item_id),
            "in_100_scored_originals": item_id in set(org_ids),
            "variation_snapshots_containing_key": sorted(
                {str(row["variation"]) for row in var if year_id(row) == item_id and key in row["problem"]}
            ),
        }

    si_o = json.loads(si_org.read_text())
    si_v = json.loads(si_var.read_text())
    si_ids = [row["id"] for row in si_o]

    report = {
        "training_file": str(full_path.relative_to(REPO)),
        "training_sha256": sha256(full_path),
        "training_n": len(full),
        "matched_originals_file": str(org_path.relative_to(REPO)),
        "matched_originals_sha256": sha256(org_path),
        "matched_originals_n": len(org),
        "variations_file": str(var_path.relative_to(REPO)),
        "variations_sha256": sha256(var_path),
        "variations_n": len(var),
        "snapshot_counts": dict(Counter(str(row["variation"]) for row in var)),
        "matched_originals_verbatim_in_training": sum(norm(row["problem"]) in full_by_problem for row in org),
        "matched_solutions_verbatim_in_training": sum(
            norm(row["solution"]) == norm(full_by_problem[norm(row["problem"])]["solution"])
            for row in org
            if norm(row["problem"]) in full_by_problem
        ),
        "matched_ids_in_training_ids": sum(item_id in full_ids for item_id in org_ids),
        "v1_ids_equal_matched_original_ids": set(year_id(row) for row in v1) == set(org_ids),
        "v1_problems_identical_to_matched_original": identical_v1,
        "variation_problems_verbatim_in_training": verbatim_variations,
        "fewshot_overlap": fewshot,
        "holdout": {
            "historical_training_includes_every_scored_original": True,
            "statement": "All 100 scored originals are inside the 522-problem training file, problem text and solution text. The historical design does not hold those 100 out.",
        },
        "source_i": {
            "commit": "b3d3e52755a5b3958f15bb878369e3c2562a918c",
            "author": "emxia18",
            "message": "qwen 14b outputs for comparison",
            "date": "2025-03-31",
            "original_correct": sum(row["accuracy"]["exact_match"] == 1 for row in si_o),
            "variation_correct": sum(row["accuracy"]["exact_match"] == 1 for row in si_v),
            "n": len(si_o),
            "ids_equal_matched_100": set(si_ids) == set(org_ids),
            "order_equals_v4_original_order": si_ids == org_ids,
            "is_the_published_7b_run": False,
        },
    }
    assert report["training_n"] == 522
    assert report["matched_originals_n"] == 100
    assert report["matched_originals_verbatim_in_training"] == 100
    assert report["matched_solutions_verbatim_in_training"] == 100
    assert report["snapshot_counts"] == {"1": 100, "2": 100, "3": 100, "4": 100, "5": 100}
    assert fewshot["1965_A1"]["in_100_scored_originals"]
    assert fewshot["1965_A2"]["in_100_scored_originals"]
    assert fewshot["1965_B1"]["in_100_scored_originals"]
    assert not fewshot["1965_B3"]["in_100_scored_originals"]
    assert fewshot["1965_B3"]["in_522_training_file"]
    assert report["source_i"]["original_correct"] == 34
    assert report["source_i"]["variation_correct"] == 17
    assert len(verbatim_variations) == 3
    OUT.write_text(json.dumps(report, indent=2) + "\n")
    print(f"wrote {OUT}")
    print(
        f"100/100 originals are in the 522. verbatim variation leaks: {len(verbatim_variations)}. "
        f"source I: {report['source_i']['original_correct']}/100 and {report['source_i']['variation_correct']}/100."
    )


if __name__ == "__main__":
    main()
