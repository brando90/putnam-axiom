# Experiment 07 Protocol: `lm-evaluation-harness` Rylan Schaeffer & Brando Miranda `math_verify` and Reasoning Replay

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/07_lm_harness_rylan_math_verify_and_reasoning_replay_start_12Dec2026/PROTOCOL.md>

**TLDR:** Pure-CPU (`$0` API spend) archived replay protocol verifying `src/lm_evaluation_harness/tasks/putnam_axiom/` `v2.0` on canonical `main` benchmark keys and 15 archived models (`3,000` matched-100 slots).

## Frozen inputs and provenance

- **Code under test:** `src/lm_evaluation_harness/tasks/putnam_axiom/utils.py` (`v2.0`, SHA-256 `194c1662386d13c99eb535413e3f405ff75c252d38da53194a1bbcf4910c9b3a`).
- **Datasets (released `main`, no unmerged gold-key edits):**
  - `data/Putnam_AXIOM_Original_v3.json` (`N=522`, SHA-256 `b763cba941864a53557d603634dd519f2f9edb9eda342fe9cf4826b67da3d00b`).
  - `data/Putnam-AXIOM_Variations_v4/test.json` (`N=500`, SHA-256 `76c46b3626a8e8c4f09ad3431dc3add7a1e4a4a467064226ebfc0fe957dae96f`); historical near-copy override explicitly logged via `src/variation_guard.py` (`expt_v1/results/guard.txt`, `198` flagged rows).
- **Archived model responses:** `15` models (`9` from Experiment 02, `6` from Experiment 03), `200` matched-100 tasks (`100` Originals + `100` Snapshot-1 Variations) per model = `3,000` slots. Incomplete/error slots (`238/3,000`) are retained as `0` in the full denominator (`N=100` per split).
- **Environment:** Python `3.12.3`, `math-verify 0.9.0`, `sympy 1.14.0`, `antlr4-python3-runtime 4.11.0`, `numpy 2.5.5`, `scipy 1.18.1`.
- **Statistics:** 10,000-draw paired bootstrap 95% confidence intervals (seed `20261214`, common random indices across models/graders), exact two-sided McNemar sign test, and Spearman $\rho$, Kendall $\tau$, and Pearson $r$ rank correlations across all 15 models.
- **Budget & continuation:** Pure CPU, `$0` API spend, single deterministic run via `expt_v1/scripts/run_rylan_harness_replay.py --historical-replay`.
