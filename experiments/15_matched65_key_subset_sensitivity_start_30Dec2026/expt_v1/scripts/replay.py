"""Reconstruct the archived panel and exhaustively withdraw proposed edits."""
import csv
import hashlib
import json
import random
from itertools import combinations
from pathlib import Path
from statistics import median, quantiles

HOME = Path(__file__).resolve().parents[2]
OUT = HOME / "expt_v1/results"
ACCEPT = "ACCEPT"
CAVEAT = "ACCEPT_WITH_CONVENTION_CAVEAT"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def inputs():
    paths = []
    for line in (HOME / "inputs.sha256").read_text().splitlines():
        digest, name = line.split("  ", 1)
        path = HOME.parents[1] / name
        require(hashlib.sha256(path.read_bytes()).hexdigest() == digest, name)
        paths.append(path)
    return paths


def read_panel():
    mapping, scores, verdicts, previous = inputs()
    pairs = [(r["orig_key"], r["var_snap1_key"]) for r in json.loads(mapping.read_text())]
    keys = {k for pair in pairs for k in pair}
    require(len(pairs) == 100 and len(keys) == 200, "pair map")
    slots, models, flags = {}, {}, {}
    with scores.open() as f:
        for row in csv.DictReader(f):
            if row["panel"] != "A_matched100":
                continue
            model, key = row["model"], row["key"]
            require(key in keys and (model, key) not in slots, "unknown or duplicate slot")
            meta = row["model_id"], row["thinking_effort"]
            require(models.setdefault(model, meta) == meta, "model metadata")
            flag = row["text_same_K1"], row["key_changed_K1"]
            require(set(flag) <= {"0", "1"} and flags.setdefault(key, flag) == flag, "key flags")
            for grader in ("mv", "em"):
                old, new = row[grader + "_K0"], row[grader + "_K1"]
                require({old, new, row["eligible"]} <= {"0", "1"}, "binary scores")
                require(row["eligible"] == "1" or old == new == "0", "failure score")
                require(flag[1] == "1" or old == new, "unchanged key")
            slots[model, key] = row
    require(len(models) == 15 and len(slots) == 3000, "incomplete panel")
    paired = [p for p in pairs if all(flags[k][0] == "1" for k in p)]
    require(len(paired) == 65, "paired denominator")
    changed = {k for p in paired for k in p if flags[k][1] == "1"}
    decisions = {}
    with verdicts.open() as f:
        for r in csv.DictReader(f):
            k = r["task_key"]
            if r["key_set"] == "K1" and k in changed:
                v = r["seat_a_verdict"]
                require(k not in decisions and r["text_same"] == r["matched100"] == "1", k)
                require(v in {ACCEPT, CAVEAT, "REJECT_K0_ALREADY_CORRECT",
                              "REJECT_K1_WRONG_OR_INCOMPLETE"}, k)
                require(v == r["active_verdict"] and r["seat_b_verdict"] == "PENDING", k)
                decisions[k] = v
    require(changed == decisions.keys(), "missing review")
    return slots, dict(sorted(models.items())), paired, decisions, json.loads(previous.read_text())


def matrix(slots, models, pairs, enabled, grader):
    def score(m, k):
        return int(slots[m, k][grader + ("_K1" if k in enabled else "_K0")])
    return [[score(m, o) - score(m, v) for o, v in pairs] for m in models]


def drop(rows, indices=None):
    if indices is None:
        return median(map(sum, rows))
    return 100 * median(sum(row[i] for i in indices) for row in rows) / len(indices)


def interval(values):
    cuts = quantiles(values, n=1000, method="inclusive")
    return [round(cuts[i], 4) for i in (24, 974)]


def bootstrap(matrices):
    rng = random.Random(20261230)
    samples = {p: [] for p in ("released", "strict", "lenient", "reduction", "control")}
    for _ in range(10_000):
        idx = rng.choices(range(65), k=65)
        for policy in ("released", "strict", "lenient"):
            samples[policy].append(drop(matrices[policy], idx))
        samples["reduction"].append(samples["released"][-1] - samples["strict"][-1])
    n = len(matrices["control"][0])
    for _ in range(10_000):
        samples["control"].append(drop(matrices["control"], rng.choices(range(n), k=n)))
    return {p: interval(v) for p, v in samples.items()}


def subsets(keys):
    for n in range(len(keys) + 1):
        yield from combinations(sorted(keys), n)


def analyze(slots, models, pairs, decisions, previous, grader):
    strict = {k for k, v in decisions.items() if v == ACCEPT}
    caveats = {k for k, v in decisions.items() if v == CAVEAT}
    control = [p for p in pairs if not set(p).intersection(decisions)]
    policies = {"released": set(), "strict": strict, "lenient": strict | caveats,
                "draft": set(decisions), "control": set()}
    matrices = {p: matrix(slots, models, control if p == "control" else pairs, on, grader)
                for p, on in policies.items()}
    n = len(pairs)
    counts = {p: drop(rows) for p, rows in matrices.items()}
    by_model = {m: {p: sum(rows[i]) for p, rows in matrices.items()}
                for i, m in enumerate(models)}
    if grader == "mv":
        for p in ("strict", "lenient", "draft"):
            ref = previous["K1_" + p]
            require(ref["n_pairs_retained"] == n and len(ref["per_model"]) == 15, p)
            require({r["model"] for r in ref["per_model"]} == models.keys(), p)
            for r in ref["per_model"]:
                m = r["model"]
                for key, pol in (("old", "released"), ("new", p)):
                    require(round(100 * by_model[m][pol] / n, 2) == r[f"drop_{key}_pp"], m)
    base = counts["released"]
    grid = []
    for mode, keys in (("withdraw", strict), ("add", caveats)):
        for choice in subsets(keys):
            on = strict.difference(choice) if mode == "withdraw" else strict.union(choice)
            count = drop(matrix(slots, models, pairs, on, grader))
            grid.append({"mode": mode, "keys": list(choice), "median_count": count,
                         "passes": base > 0 and 2 * count <= base})
    withdrawals = [r for r in grid if r["mode"] == "withdraw"]
    failures = [r["keys"] for r in withdrawals if not r["passes"]]
    ranges = {}
    for num in range(len(strict) + 1):
        group = [r for r in withdrawals if len(r["keys"]) == num]
        values = [r["median_count"] for r in group]
        ranges[num] = [min(values), max(values), sum(r["passes"] for r in group), len(group)]
    additions = [r for r in grid if r["mode"] == "add"]
    out = {
        "median_counts": counts, "by_model": by_model, "grid": grid,
        "range_min_max_pass_total": ranges,
        "robust_to_one": all(r["passes"] for r in withdrawals if len(r["keys"]) <= 1),
        "minimum_breaks": [s for s in failures if len(s) == len(failures[0])],
        "all_caveat_combinations_pass": all(r["passes"] for r in additions),
        "control_exceeds_half": 2 * counts["control"] * n > base * len(control),
    }
    if grader == "mv":
        out["bootstrap_95_pp"] = bootstrap(matrices)
    return out


def run():
    slots, models, pairs, decisions, previous = read_panel()
    result = {
        "pairs": len(pairs), "control_pairs": sum(not decisions.keys() & set(p) for p in pairs),
        "models": {m: {"id": mid, "thinking_effort": effort,
                       "ineligible_slots": sum(slots[m, k]["eligible"] == "0" for p in pairs for k in p)}
                   for m, (mid, effort) in models.items()},
        "keys": decisions,
    }
    for grader in ("mv", "em"):
        result[grader] = analyze(slots, models, pairs, decisions, previous, grader)
    OUT.mkdir(exist_ok=True)
    with (OUT / "switches.csv").open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["template", "key", "verdict", "model", "thinking_effort",
                         "mv_gap_change", "em_gap_change"])
        for o, v in pairs:
            for k, sign in ((o, 1), (v, -1)):
                if k not in decisions:
                    continue
                for m, (_, effort) in models.items():
                    r = slots[m, k]
                    changes = [sign * (int(r[g + "_K1"]) - int(r[g + "_K0"])) for g in ("mv", "em")]
                    writer.writerow([o[2:], k, decisions[k], m, effort, *changes])
    (OUT / "sensitivity.json").write_text(json.dumps(result, indent=2) + "\n")
    for g in ("mv", "em"):
        print(g, {k: v for k, v in result[g].items() if k not in {"by_model", "grid"}})


if __name__ == "__main__":
    run()
