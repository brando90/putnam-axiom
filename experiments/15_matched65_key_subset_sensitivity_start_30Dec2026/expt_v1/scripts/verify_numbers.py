"""Independent check via signed score differences and bootstrap multiplicities."""
import csv
import hashlib
import json
import random
from itertools import product
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "expt_v1/results"


def check():
    if not __debug__:
        raise RuntimeError("Run without -O")
    paths = []
    for line in (ROOT / "inputs.sha256").read_text().splitlines():
        digest, path = line.split()
        src = ROOT.parents[1] / path
        assert hashlib.sha256(src.read_bytes()).hexdigest() == digest
        paths.append(src)
    ids, archive, ledger, ref = paths
    result = json.loads((OUT / "sensitivity.json").read_text())
    with archive.open() as f:
        records = [r for r in csv.DictReader(f) if r["panel"] == "A_matched100"]
    slots = {(r["model"], r["key"]): r for r in records}
    models = sorted({m for m, _ in slots})
    assert len(slots) == len(records) == 3000 and len(models) == 15
    pairs = [(r["orig_key"], r["var_snap1_key"]) for r in json.loads(ids.read_text())]
    pairs = [(o, v) for o, v in pairs if all(slots[m, k]["text_same_K1"] == "1"
                                               for m in models for k in (o, v))]
    assert len(pairs) == result["pairs"] == 65
    keys = {k for pair in pairs for k in pair}
    assert "V:385" not in keys and "O:1976_A4" not in keys
    with ledger.open() as f:
        edits = {r["task_key"]: r["seat_a_verdict"] for r in csv.DictReader(f)
                 if r["key_set"] == "K1" and r["task_key"] in keys}
    assert edits == result["keys"]
    strict = {k for k, v in edits.items() if v == "ACCEPT"}
    caveats = {k for k, v in edits.items() if "CAVEAT" in v}
    assert len(strict) == 6 and caveats == {"V:195"}
    control = [not set(pair).intersection(edits) for pair in pairs]
    assert sum(control) == result["control_pairs"] == 57
    for m in models:
        meta = result["models"][m]
        assert meta["ineligible_slots"] == sum(slots[m, k]["eligible"] == "0" for k in keys)
        for k in keys:
            r = slots[m, k]
            assert (meta["thinking_effort"], meta["id"]) == (r["thinking_effort"], r["model_id"])
            assert (k in edits) == (r["key_changed_K1"] == "1")
    assert sum(m["ineligible_slots"] for m in result["models"].values()) == 136
    with (OUT / "switches.csv").open() as f:
        switches = list(csv.DictReader(f))
    assert len(switches) == len(edits) * len(models) == 135
    assert {(r["model"], r["key"]) for r in switches} == set(product(models, edits))
    templates = {k: o[2:] for o, v in pairs for k in (o, v)}
    for grader in ("mv", "em"):
        a = result[grader]
        old, new = grader + "_K0", grader + "_K1"
        baseline = np.array([[int(slots[m, o][old]) - int(slots[m, v][old])
                              for m in models] for o, v in pairs])
        deltas = {}
        for r in switches:
            k, m = r["key"], r["model"]
            src = slots[m, k]
            change = (1 if k.startswith("O:") else -1) * (int(src[new]) - int(src[old]))
            assert change == int(r[grader + "_gap_change"])
            assert (templates[k], edits[k], src["thinking_effort"]) == (
                r["template"], r["verdict"], r["thinking_effort"])
            deltas[m, k] = change

        def adjusted(on):
            return baseline + np.array([[sum(deltas[m, k] for k in pair if k in on)
                                         for m in models] for pair in pairs])

        mats = {"released": baseline, "control": baseline[control], "strict": adjusted(strict),
                "lenient": adjusted(strict | caveats), "draft": adjusted(edits)}
        for pol, mat in mats.items():
            assert mat.sum(axis=0).tolist() == [a["by_model"][m][pol] for m in models]
            assert np.median(mat.sum(axis=0)) == a["median_counts"][pol]
        assert a["median_counts"] == dict(released=7, strict=1, lenient=0, draft=0, control=0)
        grid = {(r["mode"], frozenset(r["keys"])): r for r in a["grid"]}
        assert len(grid) == len(a["grid"]) == 66
        for mode, changes in (("withdraw", strict), ("add", caveats)):
            for mask in product((False, True), repeat=len(changes)):
                toggled = frozenset(k for k, bit in zip(sorted(changes), mask) if bit)
                score = np.median(adjusted(strict ^ toggled).sum(axis=0))
                row = grid[mode, toggled]
                assert row["median_count"] == score and row["passes"] == (score <= 3.5)
                assert score == (1 + len(toggled) if mode == "withdraw" else 1 - len(toggled))
        assert a["robust_to_one"] and a["all_caveat_combinations_pass"]
        assert not a["control_exceeds_half"]
        assert {frozenset(x) for x in a["minimum_breaks"]} == {
            ks for mode, ks in grid if mode == "withdraw" and len(ks) == 3}
        for i, n in enumerate([1, 6, 15, 20, 15, 6, 1]):
            assert a["range_min_max_pass_total"][str(i)] == [i+1, i+1, n if i < 3 else 0, n]
        if grader == "mv":
            for pol in ("strict", "lenient", "draft"):
                for r in json.loads(ref.read_text())["K1_" + pol]["per_model"]:
                    for field, p in (("old", "released"), ("new", pol)):
                        assert r[f"drop_{field}_pp"] == round(100*a["by_model"][r["model"]][p]/65, 2)
            rng = random.Random(20261230)
            draws = {}
            for n, policies in [(65, ["released", "strict", "lenient"]), (57, ["control"])]:
                weights = np.array([np.bincount(rng.choices(range(n), k=n), minlength=n)
                                    for _ in range(10000)])
                for p in policies:
                    draws[p] = np.median(weights @ mats[p], axis=1) * 100 / n
            draws["reduction"] = draws["released"] - draws["strict"]
            for p, values in draws.items():
                assert np.allclose(np.percentile(values, [2.5, 97.5]), a["bootstrap_95_pp"][p],
                                   atol=0.00005, rtol=0)
            assert np.allclose(a["bootstrap_95_pp"]["reduction"], [3.0769, 16.9231])
    print("PASS: 4 inputs, 3000 slots, 135 switches, 132 policy rows, 5 intervals")


if __name__ == "__main__":
    check()
