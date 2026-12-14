#!/usr/bin/env python3
"""Paired analysis of the original-versus-variation fine-tuning gap.

Gap = (original_after - original_before) - (variation_after - variation_before),
in fraction correct, averaged over problem ids. The interval is a paired
bootstrap over problem ids (10,000 resamples). It does not cover training-seed
noise or a change of checkpoint.

The self-test uses a 4-problem fixture with a known gap. It does not invent an
interval for the published 36-point gap: the historical per-item predictions
were not recovered.

Optional --source-i reports a McNemar test on Emily Xia's Qwen-14B comparison
files only, labeled as that file.
"""

from __future__ import annotations

import argparse
import json
import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "results" / "gap_self_test.json"


def mcnemar(a: list[int], b: list[int]) -> dict:
    """Exact McNemar (binomial on discordant pairs) of a versus b. Null: P(a>b)=P(b>a)."""
    b01 = sum(1 for x, y in zip(a, b) if x == 1 and y == 0)
    b10 = sum(1 for x, y in zip(a, b) if x == 0 and y == 1)
    n = b01 + b10
    if n == 0:
        return {"b_10": b01, "b_01": b10, "n_discordant": 0, "p_value_two_sided": 1.0}
    # Two-sided exact test: probability of |2K-n| as large as observed under Bin(n, 0.5).
    k = min(b01, b10)
    # P(K<=k) + P(K>=n-k) with K~Bin(n,0.5), and if the two tails meet, do not double-count.
    tail = sum(math.comb(n, i) for i in range(0, k + 1)) / (2**n)
    p = min(1.0, 2 * tail)
    return {"b_10": b01, "b_01": b10, "n_discordant": n, "p_value_two_sided": p, "null": "equal marginal correctness on the paired items"}


def gap_from_items(before_o, before_v, after_o, after_v) -> float:
    n = len(before_o)
    deltas = [
        (after_o[i] - before_o[i]) - (after_v[i] - before_v[i])
        for i in range(n)
    ]
    return sum(deltas) / n


def bootstrap_gap(before_o, before_v, after_o, after_v, draws: int = 10000, seed: int = 0) -> dict:
    n = len(before_o)
    rng = random.Random(seed)
    point = gap_from_items(before_o, before_v, after_o, after_v)
    samples = []
    for _ in range(draws):
        idx = [rng.randrange(n) for _ in range(n)]
        samples.append(
            gap_from_items(
                [before_o[i] for i in idx],
                [before_v[i] for i in idx],
                [after_o[i] for i in idx],
                [after_v[i] for i in idx],
            )
        )
    samples.sort()
    lo = samples[int(0.025 * draws)]
    hi = samples[min(draws - 1, int(0.975 * draws))]
    # One-sided permutation-style p against gap==0, from the bootstrap mass on the other side of 0.
    # This is a bootstrap p-value, not a permutation p-value. Named as such.
    if point >= 0:
        p = sum(1 for s in samples if s <= 0) / draws
    else:
        p = sum(1 for s in samples if s >= 0) / draws
    p = min(1.0, 2 * p)
    return {
        "n_problems": n,
        "gap": point,
        "ci95": [lo, hi],
        "bootstrap_draws": draws,
        "bootstrap_seed": seed,
        "resampling_unit": "problem id",
        "p_value_two_sided_bootstrap_gap_eq_0": p,
        "does_not_cover": "training seed, decoding seed, or checkpoint choice",
    }


def self_test() -> dict:
    # Four problems. Originals go from 0,0,0,1 to 1,1,1,1 (gain 0.75).
    # Variations go from 0,0,0,0 to 1,0,0,0 (gain 0.25). Gap = 0.50.
    before_o = [0, 0, 0, 1]
    after_o = [1, 1, 1, 1]
    before_v = [0, 0, 0, 0]
    after_v = [1, 0, 0, 0]
    result = bootstrap_gap(before_o, before_v, after_o, after_v, draws=2000, seed=1)
    assert abs(result["gap"] - 0.5) < 1e-9
    assert result["ci95"][0] <= 0.5 <= result["ci95"][1]
    paired = mcnemar(after_o, after_v)
    # after_o is all correct; after_v is correct only on item 0, so three discordant pairs.
    assert paired["n_discordant"] == 3
    assert paired["b_10"] == 3
    return {"fixture_gap": result, "fixture_mcnemar_after": paired}


def source_i_mcnemar() -> dict:
    repo = Path(__file__).resolve().parents[4]
    org = json.loads((repo / "src/model_output/baseline/finetuning_output_original.json").read_text())
    var = json.loads((repo / "src/model_output/baseline/finetuning_output_variation.json").read_text())
    assert [r["id"] for r in org] == [r["id"] for r in var]
    a = [r["accuracy"]["exact_match"] for r in org]
    b = [r["accuracy"]["exact_match"] for r in var]
    out = mcnemar(a, b)
    out["label"] = "Qwen-14B comparison file, commit b3d3e52, not the published 7B run"
    out["original_correct"] = sum(a)
    out["variation_correct"] = sum(b)
    out["n"] = len(a)
    return out


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-i", action="store_true")
    args = parser.parse_args()
    report = {"self_test": self_test()}
    if args.source_i:
        report["source_i_mcnemar"] = source_i_mcnemar()
    report["published_36pp_interval"] = "not estimated: per-item predictions for the published 7B run were not recovered"
    OUT.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
