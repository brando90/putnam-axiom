# Checkpoint: Experiment 07 `lm-evaluation-harness` Rylan `math_verify` and Reasoning Replay

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/07_lm_harness_rylan_math_verify_and_reasoning_replay_start_12Dec2026/CKPT_rylan_lm_harness_replay.md>

- **Created:** 12-14-2026 11:28 PST
- **Last updated:** 12-14-2026 11:45 PST
- **Companion dated Google Doc:** <https://docs.google.com/document/d/1jc4fw29N-jw9xtSmCgo6swMzK2IF4wFONF5KlcDltXU/edit>

## Execution identity

- **Runner:** Antigravity (`Gemini 4 Carbon High`) on personal Mac (`~/putnam-axiom`, base `bd15a79`).
- **Command:** `uv run --python 3.12 --with "math-verify[antlr4_11_0]" --with sympy --with pyyaml --with numpy --with scipy python3 experiments/07_lm_harness_rylan_math_verify_and_reasoning_replay_start_12Dec2026/expt_v1/scripts/run_rylan_harness_replay.py --historical-replay`

## State

- `COMPLETE` — pure CPU (`$0` API spend), `0/3,000` `em_v1` archived disagreements, `522/522` + `500/500` gold self-check pass, `0/41` unboxed `mv_v2` false positives.

## Completed steps

1. Applied `v2.0` Rylan Schaeffer & Brando Miranda `math_verify`/reasoning fixes and upstream `#4034`/`#4037`/`#4039` fixes across all 5 utility modules and both task YAMLs.
2. Scrubbed pre-existing hardcoded API keys from `src/deepseek_eval.py`, `src/api_eval.py`, `src/claude_eval.py`, and `src/hf_eval.py` (`0` credential literals remaining across tracked source files).
3. Ran 1-stage opposite-family QA (`codex exec`, `gpt-6-astra`, `ultra` effort; `1 model, 1 stage`), resolved all 7 findings (including unclosed `<think>` tail, `\boxed{2=3}` guard with `not obj.free_symbols`, later `\fbox{...}`, fail-fast `ImportError`, explicit `--historical-replay`, and accurate 256-token truncation wording), and passed full `pytest tests` (`46 passed, 1 pre-existing skip, 0 failed`).
4. Re-ran `run_rylan_harness_replay.py --historical-replay` (`3,000` slots, `0` disagreements, `100%` gold self-check), compiled `paper_latex_and_notes/mega_tech_report/mega_tech_report.pdf`, and created the companion dated Google Doc.

## Remaining steps

- None (ready for commit and push to `origin/main`).

## Blockers

- None.

## Next resume action

- Re-run `run_rylan_harness_replay.py --historical-replay` only if `utils.py` or benchmark keys change.

## Log

- `12-14-2026 11:28 PST`: Completed initial Experiment 07 replay (`3,000` slots, `0` disagreements, `100%` gold self-check) and wrote reports.
- `12-14-2026 11:45 PST`: Reconciled all 7 Codex QA (`gpt-6-astra`, `ultra`; `1 model, 1 stage`) findings, re-verified `46 passed`, re-ran replay, created companion Google Doc `1jc4fw29N-jw9xtSmCgo6swMzK2IF4wFONF5KlcDltXU`, and rebuilt `mega_tech_report.pdf`.
