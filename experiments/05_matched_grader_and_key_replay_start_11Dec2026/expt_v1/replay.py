"""Re-score stored outputs only. Run from a clone containing both pinned Git objects."""
import argparse
import csv
import gzip
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import tempfile
import types

ROOT = Path(__file__).resolve().parent
FROZEN = "6fba777002c1fbe6c73cfb90025a235b539fe649"
GRADER = "71862a1c8bfc6e8678da60946f84d6d408c2919d"
DRAFT = "89dacaf89da1a234b508ab2ffa5ba519979d6598"
FRONTIER = "experiments/02_frontier_models_original_vs_variations_nov2026"
EXTENDED = "experiments/03_stair_open_and_gemini4_models_original_vs_variations_start_24Nov2026/expt_v1"
AUDIT = FRONTIER + "/audit_2026-12-10"
VAR = "data/Putnam-AXIOM_Variations_v4"
ORIG = "data/Putnam_AXIOM_Original_v3.json"
UTILS = "src/lm_evaluation_harness/tasks/putnam_axiom/utils.py"
HASHES = {}


def source(path, revision=FROZEN):
    key = revision + ":" + path
    data = subprocess.check_output(["git", "show", key])
    HASHES[key] = hashlib.sha256(data).hexdigest()
    return data


def records(path):
    return [json.loads(line) for line in gzip.decompress(source(path)).splitlines()]


def module(name, path, rev):
    mod = types.ModuleType(name)
    exec(compile(source(path, rev), rev + ":" + path, "exec"), vars(mod))
    return mod


def write_table(path, rows):
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def save(path, data):
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


class Rows(list):
    """Minimal list adapter for the harness's filter and map methods."""
    def filter(self, fn):
        return Rows(r for r in self if fn(r))

    def map(self, fn, **kwargs):
        return [dict(row, **fn(row)) for row in self]


def family(row):
    return f"O:{row['year']}_{row['id']}"


def prepare(tasks, graders, output, allow_historical):
    original = json.loads(source(ORIG))
    variants = json.loads(source(VAR + "/test.json"))
    revised = json.loads(source(ORIG, DRAFT))
    changed = json.loads(source(VAR + "/test.json", DRAFT))
    full = json.loads(source(VAR + "_1_corrected/variations_full.json", DRAFT))
    assert len(variants) == len(changed) == len(full) == 500
    assert len(original) == len(revised) == 522
    assert [r["id"] for r in original] == [r["id"] for r in revised]
    assert all(all(full[i][k] == v for k, v in r.items()) for i, r in enumerate(changed))
    guard = module("guard", "src/variation_guard.py", FROZEN)
    with tempfile.TemporaryDirectory() as tmp:
        test_path = Path(tmp) / "test.json"
        orig_path = Path(tmp) / "original.json"
        test_path.write_bytes(source(VAR + "/test.json"))
        orig_path.write_bytes(source(VAR + "/original.json"))
        receipt = Path(tmp) / "guard.log"
        os.environ["VARIATION_GUARD_LOG"] = str(receipt)
        bad = guard.require_clean(test_path, orig_path, override=allow_historical)
        if bad:
            (output / "guard.txt").write_text(receipt.read_text().replace(str(test_path), VAR + "/test.json"))
        assert len(guard.check(variants, json.loads(orig_path.read_bytes()), answer_rule="off")) == 152
    assert len({(family(r), str(r["variation"])) for r in variants}) == 500
    overrides = [i for i in range(500) if family(variants[i]) != family(changed[i])]
    assert overrides == list(range(240, 245))
    assert all(family(variants[i]) == "O:1976_A4" and family(changed[i]) == "O:1976_A3"
               for i in overrides)
    # Proposed test.json writes integer 1 on every row. Restore the archived labels.
    restored = [dict(c, variation=v["variation"]) for c, v in zip(changed, variants)]
    assert all(int(v["variation"]) == i % 5 + 1 for i, v in enumerate(variants))
    selection = {}
    for label, util in graders.items():
        selection[label] = {}
        for name, data in [("old", variants), ("draft", changed), ("aligned", restored)]:
            selected = util.process_variations(Rows(dict(r, index=i) for i, r in enumerate(data)))
            indices = [r["index"] for r in selected]
            assert indices == list(range(0, 500, 1 if name == "draft" else 5))
            selection[label][name] = len(indices)
    matched = [k for k, t in tasks.items() if t["set"] == "orig" and t["matched100"]]
    assert matched == [family(r) for r in variants[::5]]
    external = json.loads(source(EXTENDED + "/data/matched100_problem_ids.json"))
    assert [(e["orig_key"], e["var_snap1_key"]) for e in external] == [
        (key, f"V:{i * 5:03d}") for i, key in enumerate(matched)]
    entries = [(f"O:{a['id']}", a, b) for a, b in zip(original, revised)]
    entries += [(f"V:{i:03d}", a, b) for i, (a, b) in enumerate(zip(variants, changed))]
    assert len(entries) == len(tasks) == len({k for k, _, _ in entries}) == 1022
    audit = []
    proposed = {}
    norm = graders["candidate"].ground_truth_boxed_answer
    for key, old, new in entries:
        task = tasks[key]
        assert all(task[f] == old[f] for f in ("problem", "solution"))
        assert task["snapshot"] == (int(old["variation"]) if key.startswith("V:") else None)
        text = old["problem"] != new["problem"]
        solution = old["solution"] != new["solution"]
        answer = norm(old["solution"]) != norm(new["solution"])
        proposed[key] = new
        audit.append(dict(key=key, text_changed=int(text), solution_changed=int(solution),
                          key_changed=int(answer), source_family=family(old) if key.startswith("V:") else key,
                          draft_family=family(new) if key.startswith("V:") else key))
    flagged = list(csv.DictReader(source(AUDIT + "/changelogs/flagged_not_changed.csv", DRAFT)
                                  .decode().splitlines()))
    changed_rows = [i for i, r in enumerate(audit[522:]) if r["text_changed"] or r["solution_changed"]]
    assert changed_rows == json.loads(source(AUDIT + "/changelogs/changed_rows.json", DRAFT))
    write_table(output / "item_audit.csv", audit)
    save(output / "alignment.json", dict(selected=selection, matched=matched, relabeled=overrides,
                                         guard_flagged=len(bad), flagged_unchanged=[r["row"] for r in flagged]))
    return matched, proposed


def runs():
    meta = json.loads(source(FRONTIER + "/data/models.json"))
    for row in meta:
        yield row["id"], FRONTIER, row["harness"]
    for name in ["gemini4_neon_xhigh", "gemini4_argon_high", "gemini4_carbon_high",
                 "glm53", "kimik3", "deepseekv41flash"]:
        yield name, EXTENDED, "agy 1.5.15" if name.startswith("gemini") else "STAIR chat"


def load_model(name, base):
    raw = records(f"{base}/data/raw_outputs/{name}.jsonl.gz")
    sub = "data/scored" if base == FRONTIER else "results"
    scored = json.loads(gzip.decompress(source(f"{base}/{sub}/scored_{name}.json.gz")))
    historic = {r["key"]: int(r["strict"]) for r in scored["rows"]}
    assert len(historic) == len(scored["rows"])
    logs = {}
    for record in raw:
        key = record["key"]
        if key in logs and logs[key]["ok"]:
            assert not record["ok"], "duplicate successful record"
            continue
        logs[key] = record
    assert set(logs) == set(historic)
    return logs, historic, len(raw)


def replay(task, draft, row, graders):
    eligible = row["ok"] and not row.get("tool_violation") and bool((row.get("output") or "").strip())
    text = row.get("output") or ""
    # Both original drivers truncate a new problem that follows a boxed answer.
    index = text.find("Problem:")
    if index >= 0 and "\\boxed" in text[:index]:
        text = text[:index]
    scores = {"eligible": int(eligible)}
    for label, grader in graders.items():
        old = grader.ground_truth_boxed_answer(task["solution"])
        revised = grader.ground_truth_boxed_answer(draft["solution"])
        scores[label] = grader.process_results({"answer": old}, [text])["exact_match"] if eligible else 0
        scores[label + "_draft"] = scores[label]
        if eligible and old != revised:
            scores[label + "_draft"] = grader.process_results({"answer": revised}, [text])["exact_match"]
        scores[label + "_fixed_prompt"] = (scores[label + "_draft"]
                                            if task["problem"] == draft["problem"] else scores[label])
    return scores


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--historical-replay", action="store_true",
                        help="Log the explicit near-copy override for this archived replay only.")
    parser.add_argument("--output", type=Path, default=ROOT / "results")
    args = parser.parse_args()
    output = args.output
    output.mkdir(exist_ok=True, parents=True)
    sys.modules.setdefault("datasets", types.SimpleNamespace(Dataset=object))
    graders = {}
    for label, rev in [("frozen", FROZEN), ("candidate", GRADER)]:
        graders[label] = module(label, UTILS, rev)
        assert source(UTILS, rev) == source(FRONTIER + "/code/pax_utils.py", rev)
    assert source(UTILS, GRADER) == source(UTILS, DRAFT)
    tasks = {t["key"]: t for t in records(FRONTIER + "/data/tasks.jsonl.gz")}
    matched, proposed = prepare(tasks, graders, output, args.historical_replay)
    selected = set(matched) | {f"V:{i:03d}" for i in range(0, 500, 5)}
    provenance = dict(python=platform.python_version(), inputs=HASHES, models={},
                      packages={k: importlib.metadata.version(k) for k in ["sympy", "antlr4-python3-runtime"]})
    scores = []
    for name, base, harness in runs():
        logs, historic, count = load_model(name, base)
        assert set(logs) == (set(tasks) if len(logs) == 1022 else selected)
        assert all(logs[k]["set"] == tasks[k]["set"] for k in logs)
        models = {(r["model"], r.get("effort")) for r in logs.values()}
        assert len(models) == 1
        model, effort = models.pop()
        if effort is None:
            effort = "n/a" if name in ("qwen2math7b", "gpt4o") else "default"
        provenance["models"][name] = dict(model=model, harness=harness, thinking_effort=effort,
                                           calls=count, slots=len(logs), ok=sum(r["ok"] for r in logs.values()))
        for key in sorted(logs):
            result = replay(tasks[key], proposed[key], logs[key], graders)
            scores.append(dict(slug=name, key=key, archived=historic[key], **result))
        write_table(output / "scores.csv", scores)
        save(output / "manifest.json", provenance)
        print(name, len(logs), "archived disagreements",
              sum(r["frozen"] != r["archived"] for r in scores if r["slug"] == name), flush=True)


if __name__ == "__main__":
    main()
