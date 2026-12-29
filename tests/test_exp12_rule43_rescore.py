"""Deterministic unit tests for Experiment 12: Rule 43 cross-family verification manifest, blindness, and verified-key re-scoring."""
from __future__ import annotations

import csv
import importlib.util
import json
from pathlib import Path

import numpy as np
import pytest

REPO = Path(__file__).resolve().parents[1]
EXP12 = REPO / "experiments/12_rule43_cross_family_verification_of_exp11_draft_keys_start_28Dec2026"
EXP11_RES = REPO / "experiments/11_old_vs_corrected_key_rescoring_of_archived_outputs_start_20Dec2026/expt_v1/results"
DATA_DIR = EXP12 / "expt_v1/data"
RESULTS_DIR = EXP12 / "expt_v1/results"

FORBIDDEN_MODEL_SLUGS = (
    "fable52max",
    "gemini4_neon_xhigh",
    "gemini4_argon_high",
    "gemini4_carbon_high",
    "astra62",
    "gem38flash",
    "qwen2math7b",
    "deepseekv41flash",
    "n_match_old",
    "n_match_K1",
)


def _load_rescore_mod():
    pytest.importorskip("scipy", reason="rescore_verified_keys.py needs scipy; CI workflow installs it only if tests.yml lists it")
    p = EXP12 / "expt_v1/scripts/rescore_verified_keys.py"
    spec = importlib.util.spec_from_file_location("exp12_rescore", p)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def test_exp12_frozen_manifest_counts_and_packets():
    manifest = json.loads((DATA_DIR / "manifest_130_draft_key_edits.json").read_text(encoding="utf-8"))
    assert manifest["k1_originals_total"] == 37
    assert manifest["k1_originals_text_same"] == 19
    assert manifest["k1_originals_matched100"] == 7
    assert manifest["k1_originals_matched100_text_same"] == 1
    assert manifest["k1_variations_total"] == 93
    assert manifest["k1_variations_template_groups"] == 24
    assert manifest["k1_variations_text_same"] == 45
    assert manifest["k1_variations_matched100"] == 19
    assert manifest["k1_variations_matched100_text_same"] == 9
    assert manifest["k2_overlay_originals_total"] == 5
    assert manifest["total_audit_items"] == 135

    all_ids = [it["audit_id"] for it in manifest["items"]]
    assert len(all_ids) == len(set(all_ids)) == 135

    pkt_ids = []
    for pname in ("orig_b1", "orig_b2", "orig_b3", "orig_b4", "var_b1", "var_b2", "var_b3", "var_b4"):
        pfile = DATA_DIR / "packets" / f"{pname}.json"
        raw = pfile.read_text(encoding="utf-8")
        for slug in FORBIDDEN_MODEL_SLUGS:
            assert slug not in raw, f"Blindness violation: {slug} found in {pname}.json"
        pkt = json.loads(raw)
        assert pkt["n_items"] == len(pkt["items"]) == len(pkt["audit_ids"])
        pkt_ids.extend(pkt["audit_ids"])
    assert set(pkt_ids) == set(all_ids)
    assert len(pkt_ids) == 135


def test_exp12_statistical_helpers():
    mod = _load_rescore_mod()
    assert mod.cp95(0, 10)[0] == 0.0
    assert mod.cp95(10, 10)[1] == 100.0
    lo, hi = mod.cp95(45, 93)
    assert 35.0 < lo < 48.39 < hi < 62.0

    rng = np.random.default_rng(20261220)
    pt, clo, chi = mod.cluster_boot_ci([np.array([1.0, 1.0]), np.array([0.0, 0.0])], rng)
    assert pt == 50.0
    assert clo == 0.0 and chi == 100.0


def test_exp12_post_run_ledger_and_exp11_parity():
    ledger_path = RESULTS_DIR / "rule43_item_ledger.csv"
    summary_path = RESULTS_DIR / "verified_rescore_model_summary.csv"
    paired_path = RESULTS_DIR / "verified_paired_drop_matched100.json"
    if not ledger_path.exists():
        return

    rows = list(csv.DictReader(open(ledger_path, encoding="utf-8")))
    assert len(rows) == 135
    k1 = [r for r in rows if r["key_set"] == "K1"]
    k2 = [r for r in rows if r["key_set"] == "K2"]
    assert len(k1) == 130 and len(k2) == 5
    for r in rows:
        assert r["seat_a_checker_model_id"] == "gpt-6-astra"
        assert r["seat_a_effort"] == "ultra"
        assert r["active_verdict"] in {
            "ACCEPT",
            "ACCEPT_WITH_CONVENTION_CAVEAT",
            "REJECT_K0_ALREADY_CORRECT",
            "REJECT_K1_WRONG_OR_INCOMPLETE",
        }

    exp11_sum = {
        (r["panel"], r["model"], r["split"]): r
        for r in csv.DictReader(open(EXP11_RES / "model_summary.csv", encoding="utf-8"))
    }
    exp12_sum = list(csv.DictReader(open(summary_path, encoding="utf-8")))
    assert len(exp12_sum) == 44
    for r in exp12_sum:
        ref = exp11_sum[(r["panel"], r["model"], r["split"])]
        assert float(r["acc_K0_pct"]) == float(ref["K1_acc_old_on_comparable_pct"])
        assert float(r["K1_draft_acc_new_pct"]) == float(ref["K1_acc_new_on_comparable_pct"])
        assert float(r["K1_draft_delta_pp"]) == float(ref["K1_delta_pp"])

    exp11_p = json.loads((EXP11_RES / "paired_drop_matched100.json").read_text(encoding="utf-8"))
    exp12_p = json.loads(paired_path.read_text(encoding="utf-8"))
    assert exp12_p["K1_draft"]["n_pairs_retained"] == exp11_p["K1_pairs_both_comparable"] == 65
    assert exp12_p["K1_draft"]["median_drop_old_pp"] == exp11_p["K1_median_drop_old_pp"] == 10.77
    assert exp12_p["K1_draft"]["median_drop_new_pp"] == exp11_p["K1_median_drop_new_pp"] == 0.0
