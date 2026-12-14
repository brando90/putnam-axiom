# Experiment 07: `lm-evaluation-harness` Rylan Schaeffer & Brando Miranda `math_verify` and Reasoning Replay

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/07_lm_harness_rylan_math_verify_and_reasoning_replay_start_12Dec2026/README.md>

**TLDR:** Pure-CPU verification of `src/lm_evaluation_harness/tasks/putnam_axiom/` `v2.0` (Rylan Schaeffer & Brando Miranda's `math_verify` + reasoning fixes and official upstream normalizer fixes `#4034`, `#4037`, `#4039`) across `522` Originals, `500` Variations v4, and `3,000` archived model×task slots (`15` models).

## Hypothesis and decision criterion

- **Hypothesis:** Applying Rylan Schaeffer & Brando Miranda's `lm-evaluation-harness` fixes (`#3210`, `#3259`, `max_gen_toks: 2048`, `<think>...</think>` handling, `\fbox{...}` unwrapping, boxed-required `math_verify` per `db75c5f2`) and official upstream normalizer fixes (`#4034`, `#4037`, `#4039`) eliminates gold self-check parse failures and unboxed bare-number false positives while shifting absolute model scores more than cross-model rankings (Perlitz et al., `arXiv:2404.02112`).
- **Decision criterion:** (1) `100%` gold self-check on `Putnam_AXIOM_Original_v3.json` (`522/522`) and `Putnam-AXIOM_Variations_v4/test.json` (`500/500`); (2) `0` disagreements between historical `em_v1` and archived Experiment 02/03 scores; (3) `0` unboxed bare-number false positives under `mv_v2`; (4) Spearman $\rho \ge 0.95$ across the 15-model Original and Variation rankings.

## Live dependencies

- This experiment directly tests and validates the active production harness code in `src/lm_evaluation_harness/tasks/putnam_axiom/` (`v2.0`) and `tests/test_lm_harness_rylan_reasoning_fix.py`, so it remains active (not archived) as the canonical verification record for the `v2.0` harness release.

## Structure and status

- **Status:** `COMPLETE` (12-14-2026, pure CPU, `$0` API spend). 4-reviewer Mega QA status: `INCOMPLETE` (`2/4` seats `ok` in Round 2 [`agy`, `codex`]; `claude` CLI 5h limit until `1:30pm PST`, `cursor-grok` timed out at `900s`; all `agy` + `codex` findings fixed and deterministically re-verified in [`qa/RECONCILIATION_14Dec2026.md`](qa/RECONCILIATION_14Dec2026.md)).
- **Companion dated Google Doc:** [Putnam-AXIOM Exp 07: lm-evaluation-harness Rylan math_verify and Reasoning Replay (12-14-2026, Post-Mega-QA)](https://docs.google.com/document/d/122LXs1VnnY7K9ytWIyKrH7npFsNH3MmnAwn_q5LkEx4/edit)
- [`PROTOCOL.md`](PROTOCOL.md) — frozen inputs, hashes, package versions, and statistical specification.
- [`results.md`](results.md) — live result ledger and authoritative summary table.
- [`CKPT_rylan_lm_harness_replay.md`](CKPT_rylan_lm_harness_replay.md) — dated checkpoint receipt.
- [`qa/RECONCILIATION_14Dec2026.md`](qa/RECONCILIATION_14Dec2026.md) — 2-round Mega QA receipts and finding-by-finding reconciliation.
- [`expt_v1/scripts/run_rylan_harness_replay.py`](expt_v1/scripts/run_rylan_harness_replay.py) — deterministic replay driver.
- [`expt_v1/results/RESULTS_rylan_lm_harness_replay.md`](expt_v1/results/RESULTS_rylan_lm_harness_replay.md) — detailed report, alongside `gold_self_check.json`, `reasoning_truncation_and_fp_audit.json`, `model_panel_replay.csv`, `model_panel_summary.json`, and `guard.txt`.
