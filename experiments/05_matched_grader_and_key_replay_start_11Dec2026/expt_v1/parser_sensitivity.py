"""Exercise a narrower parser on the original 100 paired tasks, without changing the release."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import types

import replay as r


def apply_patch(root):
    files = [r.UTILS, r.FRONTIER + "/code/pax_utils.py",
             "src/lm_evaluation_harness/tasks/putnam_axiom_zipfit/utils.py",
             "src/lm_eval_utils.py", "src/util.py", "tests/test_grader_v2.py"]
    for name in files:
        file = root / name
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_bytes(r.source(name, r.DRAFT))
    patch = r.ROOT / "parser.patch"
    subprocess.run(["git", "apply", "--check", str(patch)], cwd=root, check=True)
    subprocess.run(["git", "apply", str(patch)], cwd=root, check=True)
    assert (root / r.UTILS).read_bytes() == (root / files[1]).read_bytes()
    subprocess.run([sys.executable, "-m", "pytest", "-q", files[-1]], cwd=root, check=True)
    mod = types.ModuleType("patched")
    exec(compile((root / r.UTILS).read_bytes(), r.UTILS, "exec"), vars(mod))
    return mod


def controls(graders, tasks):
    examples = [
        ("1+", "1", 0), ("2^2+", "4", 0), ("2=3", "3", 0), ("1+1=3", "3", 0),
        ("x^2=0", "y^2=0", 0), ("1,2", "12", 0), ("h_0/r_0=5", "5", 1),
        ("12,345", "12345", 1), ("x+x", "2x", 1), (r"\frac{1}{4}", "0.25", 1),
        ("(1,2)", "(1,2)", 1), ("(1,2)", "(1,3)", 0),
    ]
    results = {}
    for label, grader in graders.items():
        def score(answer, key):
            ref = grader.normalize_final_answer(key)
            return grader.process_results({"answer": ref}, [r"\boxed{" + answer + "}"])["exact_match"]

        failed = []
        for ans, key, expected in examples:
            observed = score(ans, key)
            if observed != expected:
                failed.append([ans, key, expected, observed])
        probes = {"self_rejected": [], "suffix_accepted": []}
        for key, task in tasks.items():
            if key.startswith("V:"):
                raw = grader.remove_boxed(grader.last_boxed_only_string(task["solution"]))
                if not score(raw, raw):
                    probes["self_rejected"].append(key)
                if score(raw + "+1", raw):
                    probes["suffix_accepted"].append(key)
        results[label] = dict(total=len(examples), failures=failed, probes=probes)
    assert not results["patched"]["failures"]
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--historical-replay", action="store_true")
    parser.add_argument("--output", type=Path, default=r.ROOT / "results")
    args = parser.parse_args()
    args.output.mkdir(exist_ok=True, parents=True)
    sys.modules.setdefault("datasets", types.SimpleNamespace(Dataset=object))
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        graders = {"frozen": r.module("original", r.UTILS, r.FROZEN),
                   "candidate": r.module("v2", r.UTILS, r.GRADER), "patched": apply_patch(root)}
        tasks = {t["key"]: t for t in r.records(r.FRONTIER + "/data/tasks.jsonl.gz")}
        matched, proposed = r.prepare(tasks, graders, root, args.historical_replay)
        result = controls(graders, tasks)
        result["patch_sha256"] = hashlib.sha256((r.ROOT / "parser.patch").read_bytes()).hexdigest()
        result["alignment"] = json.loads((root / "alignment.json").read_text())["selected"]["patched"]
        r.save(args.output / "parser_checks.json", result)
    selected = sorted(matched + [f"V:{i:03d}" for i in range(0, 500, 5)])
    scores = []
    for name, base, _ in r.runs():
        logs, _, _ = r.load_model(name, base)
        for key in selected:
            score = r.replay(tasks[key], proposed[key], logs[key], {"patched": graders["patched"]})
            scores.append(dict(slug=name, key=key, **score))
        print(name, len(selected), flush=True)
        r.write_table(args.output / "parser_scores.csv", scores)


if __name__ == "__main__":
    main()
