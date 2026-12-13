"""Paired resampling for frozen-model sensitivity to the grader and keys."""
import argparse
from collections import defaultdict
import csv
import json
from pathlib import Path

import numpy as np

import replay as r


def read_rows(path):
    with path.open() as stream:
        return list(csv.DictReader(stream))


def load_scores(directory):
    by_model = defaultdict(dict)
    for row in read_rows(directory / "scores.csv"):
        model, key = row.pop("slug"), row.pop("key")
        assert key not in by_model[model]
        by_model[model][key] = {col: int(val) for col, val in row.items()}
    count = 0
    for row in read_rows(directory / "parser_scores.csv"):
        model, key = row.pop("slug"), row.pop("key")
        data = by_model[model][key]
        assert int(row.pop("eligible")) == data["eligible"]
        assert "patched" not in data
        data.update({col: int(val) for col, val in row.items()})
        count += 1
    assert count == 3000 and len(by_model) == 15
    return by_model


def interval(values):
    """Use the same draw indices across models for the same family set."""
    values = np.asarray(values, dtype=float)
    rng = np.random.default_rng(0)
    resamples = rng.integers(0, values.size, size=(10000, values.size))
    low, high = np.percentile(values[resamples].mean(axis=1), [2.5, 97.5])
    return [round(float(x * 100), 4) for x in (values.mean(), low, high)]


def paired(scores, pairs, col):
    return np.array([scores[o][col] - scores[v][col] for o, v in pairs])


def result(scores, pairs, col):
    gap = paired(scores, pairs, col)
    original = sum(scores[o][col] for o, _ in pairs)
    variation = sum(scores[v][col] for _, v in pairs)
    return dict(pairs=len(pairs), original=original, variation=variation,
                gap_and_ci=interval(gap), change_and_ci=interval(gap - paired(scores, pairs, "frozen")))


def key_only_sensitivity(scores, pairs, stable):
    guard = r.module("guard", "src/variation_guard.py", r.FROZEN)
    flagged = guard.check(json.loads(r.source(r.VAR + "/test.json")),
                          json.loads(r.source(r.VAR + "/original.json")))
    exclude = {"O:" + f["item"] for f in flagged if f["set"] == "1"}
    subsets = {"historical": pairs, "unchanged": stable,
               "unchanged_guard_pass": [(o, v) for o, v in stable if o not in exclude]}
    results = {}
    for name, subset in subsets.items():
        effects = [paired(d, subset, "patched_fixed_prompt") - paired(d, subset, "patched")
                   for d in scores.values()]
        changes = np.mean(effects, axis=0)
        results[name] = dict(pairs=len(subset), change_and_ci=interval(changes),
                             affected=[v for (_, v), diff in zip(subset, changes) if diff])
    return results


def main(directory):
    rows = read_rows(directory / "item_audit.csv")
    info = {r["key"]: r for r in rows}
    matched = json.loads((directory / "alignment.json").read_text())["matched"]
    pairs = [(key, f"V:{5 * i:03d}") for i, key in enumerate(matched)]
    stable = [(o, v) for o, v in pairs if info[o]["text_changed"] == info[v]["text_changed"] == "0"
              and info[v]["draft_family"] == o]
    relabeled = [(info[v]["draft_family"], v) for _, v in pairs]
    assert len(stable) == 66
    scores = load_scores(directory)
    key_effects = []
    for pair in pairs:
        for key in pair:
            record = info[key]
            if record["text_changed"] == "0" and record["key_changed"] == "1":
                key_effects.append(dict(
                    key=key, total_models=len(scores),
                    eligible=sum(model[key]["eligible"] for model in scores.values()),
                    frozen=sum(model[key]["patched"] for model in scores.values()),
                    proposed=sum(model[key]["patched_fixed_prompt"] for model in scores.values()),
                ))
    assert len(key_effects) == 10
    r.write_table(directory / "matched_key_effects.csv", key_effects)
    reference = json.loads(r.source(r.AUDIT + "/final_stats.json", r.DRAFT))
    summary = {}
    panel = defaultdict(list)
    parser_flips = []
    comparisons = {}
    for name, data in sorted(scores.items()):
        assert all(row["frozen"] == row["archived"] for row in data.values())
        replay = {}
        for col in ("frozen", "candidate", "frozen_draft", "candidate_draft", "frozen_fixed_prompt",
                    "candidate_fixed_prompt", "patched", "patched_fixed_prompt"):
            replay[col] = result(data, pairs, col)
            replay[col]["same_text_correct_family"] = result(data, stable, col)
            panel[col].append(paired(data, pairs, col))
        if name in reference:
            comparisons[name] = {}
            for label, col in [("legacy", "frozen"), ("v2_oldkeys", "candidate"),
                               ("v2_newkeys", "candidate_draft")]:
                current = replay[col]
                delta = [current["original"] - reference[name][label]["orig100"],
                         current["variation"] - reference[name][label]["var1"]]
                comparisons[name][label] = delta
        available = [(o, v) for o, v in relabeled if o in data]
        replay["repaired_pair_draft_keys"] = result(data, available, "candidate_draft")
        replay["missing_repaired_originals"] = [o for o, _ in relabeled if o not in data]
        replay["eligible"] = sum(data[k]["eligible"] for pair in pairs for k in pair)
        replay["total_archived"] = len(data)
        for pair in pairs:
            for key in pair:
                a = data[key]
                if a["patched"] != a["candidate"] or a["patched_fixed_prompt"] != a["candidate_fixed_prompt"]:
                    parser_flips.append(dict(model=name, key=key, **a))
        summary[name] = replay
    totals = {col: np.mean(matrix, axis=0) for col, matrix in panel.items()}
    stable_totals = {
        col: np.mean([paired(data, stable, col) for data in scores.values()], axis=0)
        for col in panel
    }
    changes = {}
    for col, values in totals.items():
        changes[col] = dict(gap_and_ci=interval(values),
                            change_and_ci=interval(values - totals["frozen"]),
                            original=sum(v[col]["original"] for v in summary.values()),
                            variation=sum(v[col]["variation"] for v in summary.values()),
                            smaller=sum(v[col]["gap_and_ci"][0] < v["frozen"]["gap_and_ci"][0]
                                        for v in summary.values()))
        unchanged = [v[col]["same_text_correct_family"] for v in summary.values()]
        changes[col]["same_text_correct_family"] = dict(
            pairs=len(stable),
            original=sum(v["original"] for v in unchanged),
            variation=sum(v["variation"] for v in unchanged),
            gap_and_ci=interval(stable_totals[col]),
            change_and_ci=interval(stable_totals[col] - stable_totals["frozen"]),
        )
    r.save(directory / "paired.json", dict(panel=changes, models=summary,
                                           key_only=key_only_sensitivity(scores, pairs, stable),
                                           draft_difference_counts=comparisons, parser_flips=parser_flips,
                                           numpy=np.__version__, n_boot=10000, seed=0,
                                           source_hashes=r.HASHES))
    print("Comparisons relative to the published grader on the same 100 row pairs")
    print(json.dumps(changes, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=r.ROOT / "results")
    main(parser.parse_args().output)
