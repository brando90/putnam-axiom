# Lean 4 + Mathlib Gold Reference and Functional Variation Template Audit

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/08_lean4_gold_reference_and_variation_template_audit_start_17Dec2026/README.md>

**TLDR:** Formalizes and verifies Putnam-AXIOM Original gold reference answers (`522` problems in `data/Putnam_AXIOM_Original_v3.json`) and parameterized functional variation generator templates (`105` registered templates in `src/variations/putnam*.py`, `100` active in `data/Putnam-AXIOM_Variations_v4/test.json`) in Lean 4 (`leanprover/lean4:v4.22.0` + Mathlib `v4.22.0`) with negative controls, non-vacuity witnesses, dual-formalization faithfulness checks, and independent `SymPy` / numerical checks. Released files in `data/` remain untouched; every `DISAGREES` finding is recorded in `expt_v1/corrections.json`.

**Pilot stopped, 12-17-2026.** The [corrected report](pilot_repair/REPORT.md) and [32-row ledger](pilot_repair/results.csv) supersede the old full-pass claim. Ten records have proofs under the documented readings, 18 disagree, one remains unproved and three could not be formalized as written. Check 4 failed. Experiment 08 stopped without expanding the pilot or editing the dataset.

## Goal, hypothesis, and decision criterion

Following Yuval Gerber's December 2026 external benchmark audit and the draft patches on `origin/audit/dataset-key-text-fixes-2026-12-10` and `origin/v5-release-05dec`, we test whether Putnam-AXIOM's Original gold keys and parameterized functional variation generators produce mathematically valid answers for their stated problems. Because a Lean proof of an unfaithful or overly weak formalization certifies nothing, every `PROVED` status requires:
1. A faithful Lean 4 theorem statement and non-vacuity witness compiled under `lean_check.py` (`0 sorry`, `0 admit`, core axioms `{propext, Classical.choice, Quot.sound}` only),
2. A machine-checked negative control rejecting wrong answers (including the pre-fix buggy answer key where `main` and `audit_2026-12-10` differ),
3. Independent symbolic (`SymPy`) or exact numerical (`numeric_check.py`) agreement, and
4. For a random one-third of the pilot (`>= 10` problems), a second independent formalization (`*_alt.lean`) verifying acceptance of the gold answer and rejection of the wrong control.

Detailed thresholds, status definitions (`PROVED`, `FORMALIZED_UNPROVED`, `DISAGREES`, `UNFORMALIZABLE`), and autonomous stop bounds are locked in [`PROTOCOL.md`](PROTOCOL.md).

## Structure

```text
experiments/08_lean4_gold_reference_and_variation_template_audit_start_17Dec2026/
├── README.md
├── PROTOCOL.md
├── results.md
├── CKPT_putnam-axiom-lean4-gold-audit.md
├── writing.tex
└── expt_v1/
    ├── cc.md
    ├── REPORT.md
    ├── corrections.json
    ├── lean/
    │   ├── lean-toolchain
    │   ├── lakefile.toml
    │   ├── lake-manifest.json
    │   └── PutnamAxiom/
    ├── scripts/
    │   ├── step0_inventory_and_template_audit.py
    │   ├── build_and_verify_pilot32.py
    │   ├── generate_corrections_and_report.py
    │   ├── send_run_notice.py
    │   └── test_exp08_audit.py
    ├── data/
    │   ├── inventory_manifest.json
    │   ├── template_audit_2100.json
    │   └── full_work_queue.json
    ├── logs/
    │   └── lean_gold_check/
    └── results/
        └── results.csv
```

## Method

1. **Step 0 (Setup & Inventory):** Pin `leanprover/lean4:v4.22.0` + Mathlib `v4.22.0`; inventory `main` (`Original_v3` `522`, `Variations_v4` `100`/`500`), `origin/audit/dataset-key-text-fixes-2026-12-10`, `origin/v5-release-05dec`, `src/variations/putnam*.py` (`105` templates), and `PutnamBench` (`672` files).
2. **Step 1 (Stratified 30-item Lean 4 Pilot + Dual Formalization):** Formalize and prove `>= 30` items spanning Yuval/audit-flagged key discrepancies and stratified years, topics, and variation types, with machine-checked negative controls, `SymPy`/`numeric_check.py` checks, and `>= 10` independent second formalizations.
3. **Step 2 (Parameterized Functional Variation Templates):** Prove template answer functions once per generator template as functions of template parameters and compare against `src/variations/putnam*.py` across multi-seed draws and edge cases (`variable` switching, collisions, boundary parameters).
4. **Step 3 (Autonomous Full-Corpus Background Waves):** Dispatch a registered, bounded background worker (`tmux` session `putnam-axiom-lean4-gold-audit`, registered in `~/agents-config/automation/manifest.md`, `round-robin` Tier-0 subscription routing, `80%` weekly ceiling) to work through remaining Waves `1`–`4` across all `105` templates and `522` originals, updating `results.md`, `expt_v1/results/results.csv`, `expt_v1/corrections.json`, and `expt_v1/REPORT.md`.

## Dependencies

- Shared dataset home: [`../../data/`](../../data/) (read-only).
- Shared generator modules: [`../../src/variations/`](../../src/variations/) and [`../../src/generate_variations.py`](../../src/generate_variations.py) (read-only).
- Axiom and numeric verifiers: `/Users/brandomiranda/.agents/skills/proof-lean-numeric/scripts/lean_check.py` and `numeric_check.py`.

## Pilot status, 12-17-2026

The earlier build and draft are historical. Use the [current report](pilot_repair/REPORT.md) for the evidence by record.

| Step | Thinking effort | Status | Notes |
|---|---|---|---|
| Step 0 setup, inventory & 105-template multi-seed audit | `high` (`Gemini 4 Carbon High`) | Done | `522` Originals, `105` templates (`2,000` draws), `74` unpatched PR #9 keys & `24` unpatched Python generators logged |
| 32 pilot records and 11 fresh statements | high (Claude Opus 5.5 for the second statements), n/a (deterministic replay) | Stopped | [Six of seven checks passed](pilot_repair/REPORT.md#decision-at-the-pilot-boundary). Complete template verification is blocked. |
| Full-corpus worker | n/a (inactive) | Stopped | No expansion beyond the pilot. The [checkpoint](pilot_repair/CKPT_pilot.md) preserves the restart instructions. |
| Writing draft (`writing.tex`) & Mega Tech Report (`08_*.tex`) | `high` (`Gemini 4 Carbon High`) | Done | `% Status: DRAFT` in `writing.tex`; `mega_tech_report.pdf` rebuilt |
