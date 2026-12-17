#!/usr/bin/env python3
"""Deterministic integrity & axiom tests for Experiment 08 (Lean 4 gold-reference & template audit)."""
from __future__ import annotations

import csv
import json
import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[4]
EXP_ROOT = Path(__file__).resolve().parents[2]
V1_ROOT = Path(__file__).resolve().parents[1]
CORE_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def test_released_datasets_unmodified():
    r = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "diff", "--name-only", "--", "data/"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert r.stdout.strip() == "", f"Released data/ files must remain untouched, got: {r.stdout}"


def test_pilot32_lean_receipts_and_axioms():
    rec_path = V1_ROOT / "logs" / "lean_gold_check" / "pilot32_lean_check_receipts.json"
    assert rec_path.exists()
    receipts = json.loads(rec_path.read_text(encoding="utf-8"))
    assert len(receipts) == 43, f"Expected 32 pilot + 11 dual = 43 receipts, got {len(receipts)}"
    for mod, rep in receipts.items():
        assert rep["outcome"] == "passed", f"{mod} did not pass lean_check.py: {rep}"
        assert rep["problems"] == [], f"{mod} had problems: {rep['problems']}"
        for decl, axs in rep["axioms"].items():
            extra = set(axs) - CORE_AXIOMS
            assert not extra, f"{mod}::{decl} used non-core axioms: {extra}"


def test_results_csv_and_dual_coverage():
    csv_path = V1_ROOT / "results" / "results.csv"
    assert csv_path.exists()
    rows = list(csv.DictReader(csv_path.open(encoding="utf-8")))
    assert len(rows) >= 33
    dual_count = 0
    for r in rows:
        assert r["lean_proof_status"] == "PROVED"
        assert r["negative_control_result"] == "REJECTED_PROVED_IN_LEAN"
        assert r["independent_check_result"].startswith("AGREES")
        assert r["thinking_effort"]
        assert r["faithfulness_gate"]
        if r["dual_formalization_result"].startswith("PASSED"):
            dual_count += 1
    assert dual_count >= 11, f"Expected >= 11 dual formalizations (>= 1/3 of 32), got {dual_count}"


def test_required_experiment_docs_and_corrections():
    for rel in [
        "README.md",
        "PROTOCOL.md",
        "results.md",
        "CKPT_putnam-axiom-lean4-gold-audit.md",
        "writing.tex",
        "expt_v1/cc.md",
        "expt_v1/REPORT.md",
        "expt_v1/corrections.json",
    ]:
        p = EXP_ROOT / rel
        assert p.exists(), f"Missing required artifact: {p}"
    proto = (EXP_ROOT / "PROTOCOL.md").read_text(encoding="utf-8")
    assert "## Scientific question (locked)" in proto
    cc = (EXP_ROOT / "expt_v1" / "cc.md").read_text(encoding="utf-8")
    assert "**TLDR:**" in cc and "TL;DR:" in cc
    res = (EXP_ROOT / "results.md").read_text(encoding="utf-8")
    assert "**TLDR-end:**" in res
    corr = json.loads((EXP_ROOT / "expt_v1" / "corrections.json").read_text(encoding="utf-8"))
    assert corr["summary_counts"]["pilot_lean4_proved_count"] == 32
    assert corr["summary_counts"]["unpatched_audit_key_bug_rows_still_present_in_v5_pr9"] == 74
