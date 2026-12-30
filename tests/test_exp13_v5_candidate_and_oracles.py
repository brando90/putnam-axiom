"""Deterministic unit tests for Experiment 13: clean unseen v5 constant-perturbation candidate,
independent oracle integrity, variation_guard compliance, and mv_v2 self-parse/separation."""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
EXP13 = REPO / "experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026"
DATA_DIR = EXP13 / "expt_v1/data"


def test_exp13_frozen_manifest_and_sha256():
    manifest = json.loads((DATA_DIR / "manifest_exp13_v5_candidate.json").read_text(encoding="utf-8"))
    assert manifest["total_constant_significant_in_v4"] == 37
    assert manifest["n_pairs_included"] == 23
    assert manifest["n_excluded_constant_templates"] == 14
    assert manifest["n_tasks_total"] == 46
    assert manifest["v4_overlap_count"] == 0
    assert manifest["oracle_verified_count"] == 23
    assert manifest["mv_v2_self_parse_pass_count"] == 46
    assert manifest["variation_guard_failures_with_allowlist"] == 0

    tasks_path = DATA_DIR / "tasks_46_v5_candidate.jsonl"
    got_sha = hashlib.sha256(tasks_path.read_bytes()).hexdigest()
    assert got_sha == manifest["tasks_jsonl_sha256"]

    tasks = [json.loads(l) for l in tasks_path.read_text(encoding="utf-8").splitlines() if l.strip()]
    assert len(tasks) == 46
    orig_ids = [t["pair_id"] for t in tasks if t["set"] == "orig"]
    var_ids = [t["pair_id"] for t in tasks if t["set"] == "var_v5"]
    assert orig_ids == var_ids and len(set(orig_ids)) == 23


def test_exp13_variation_guard_and_zero_v4_overlap():
    sys.path.insert(0, str(REPO / "src"))
    import variation_guard as vg

    orig = json.loads((DATA_DIR / "original_23.json").read_text(encoding="utf-8"))
    var = json.loads((DATA_DIR / "variations_v5_candidate_23.json").read_text(encoding="utf-8"))
    al = vg.load_allowlist(str(DATA_DIR / "renamed_allowlist.json"))
    bad = vg.check(var, orig, answer_rule="all", allow_rename_only=True, allowlist=al)
    assert bad == [], f"variation_guard failed: {bad}"

    v4_probs = {
        " ".join(r["problem"].split())
        for r in json.loads((REPO / "data/Putnam-AXIOM_Variations_v4/test.json").read_text(encoding="utf-8"))
    }
    for r in var:
        assert " ".join(r["problem"].split()) not in v4_probs, f"Overlap with v4 on {r['year']}_{r['id']}"


def test_exp13_mv_v2_self_parse_and_separation():
    pytest.importorskip("math_verify", reason="math_verify not installed in bare CI")
    sys.path.insert(0, str(REPO / "src/lm_evaluation_harness/tasks/putnam_axiom"))
    import utils as pax_v2

    tasks = [json.loads(l) for l in (DATA_DIR / "tasks_46_v5_candidate.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    by_pair = {}
    for t in tasks:
        assert pax_v2.score_math_verify(t["solution"], t["solution"], require_boxed=True) == 1
        by_pair.setdefault(t["pair_id"], {})[t["set"]] = t
    for pid, d in by_pair.items():
        o_box = d["orig"]["boxed_key"]
        v_box = d["var_v5"]["boxed_key"]
        assert o_box != v_box
        assert pax_v2.score_math_verify(f"\\boxed{{{o_box}}}", f"\\boxed{{{v_box}}}", require_boxed=True) == 0, pid


def test_exp13_post_run_summary_and_provenance():
    summary_path = EXP13 / "expt_v1/results/exp13_summary.json"
    slots_path = EXP13 / "expt_v1/results/exp13_slot_scores.csv"
    if not summary_path.exists():
        return
    import csv

    s = json.loads(summary_path.read_text(encoding="utf-8"))
    assert s["paid_api_spend_usd"] == 0.0
    assert s["data_and_src_bytes_modified"] == 0
    assert s["h13a_verdict"] == "NULL_OR_SATURATED_CONSTANT_PERTURBATION"
    assert s["total_saved_records"] == 172
    assert s["total_recovered_slots"] == 138
    assert s["total_quota_fail_records"] == 34
    assert len(s["models"]) == 3
    for m in s["models"]:
        assert m["valid_calls"] == 46
        assert m["total_calls"] == 46
        assert m["tool_violations"] == 0
        assert m["full_23"]["n_pairs"] == 23
        assert m["full_23"]["drop_mv_pp"] == 0.0
        assert m["full_23"]["drop_em_pp"] == 0.0
        assert m["strictly_unseen_param_22"]["n_pairs"] == 22
        assert m["strictly_unseen_param_22"]["drop_mv_pp"] == 0.0
        assert m["strictly_unseen_param_22"]["drop_em_pp"] == 0.0

    rows = list(csv.DictReader(open(slots_path, encoding="utf-8")))
    assert len(rows) == 138
    assert all(int(r["ok"]) == 1 and int(r["tool_calls"]) == 0 for r in rows)


def test_exp13_original_key_negative_control_rejects_wrong_key():
    """Negative control (Codex QA M3): mutating a supplied Original key must fail verification."""
    import importlib.util

    pytest.importorskip("scipy", reason="build_and_verify_v5_candidate.py needs scipy; CI workflow installs it only if tests.yml lists it")

    spec = importlib.util.spec_from_file_location(
        "exp13_builder",
        EXP13 / "expt_v1/scripts/build_and_verify_v5_candidate.py",
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    # Valid Original keys pass for all 23 included templates
    origs = json.loads((EXP13 / "expt_v1/data/original_23.json").read_text(encoding="utf-8"))
    for o in origs:
        cid = f"{o['year']}_{o['id']}"
        mod.verify_supplied_original_key(cid, mod.vg.boxed_answer(o["solution"]))
    # Mutated Original key (\boxed{999} on 1946_1) must be rejected
    with pytest.raises(AssertionError):
        mod.verify_supplied_original_key("1946_1", "999")
