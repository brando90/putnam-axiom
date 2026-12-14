# Checkpoint: Experiment 07 `lm-evaluation-harness` Rylan `math_verify` and Reasoning Replay

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/07_lm_harness_rylan_math_verify_and_reasoning_replay_start_12Dec2026/CKPT_rylan_lm_harness_replay.md>

- **Created:** 12-14-2026 11:28 PST
- **Last updated:** 12-14-2026 12:48 PST
- **Companion dated Google Doc:** <https://docs.google.com/document/d/122LXs1VnnY7K9ytWIyKrH7npFsNH3MmnAwn_q5LkEx4/edit>

## Execution identity

- **Runner:** Antigravity (`Gemini 4 Carbon High`) on personal Mac (`~/putnam-axiom`, base `bd15a79`).
- **Command:** `uv run --python 3.12 --with "math-verify[antlr4_11_0]" --with sympy --with pyyaml --with numpy --with scipy python3 experiments/07_lm_harness_rylan_math_verify_and_reasoning_replay_start_12Dec2026/expt_v1/scripts/run_rylan_harness_replay.py --historical-replay`

## State

- `COMPLETE` — pure CPU (`$0` API spend), `0/3,000` `em_v1` archived disagreements, `522/522` + `500/500` gold self-check pass, `0/41` unboxed `mv_v2` false positives.
- **4-Reviewer Mega QA status (Trigger Rule 97):** `INCOMPLETE` (`2/4` seats `ok` in Round 2: `agy` `gemini-4-carbon-high` + `codex` `gpt-6-astra` `ultra`; `claude` CLI hit 5-hour limit until `1:30pm PST`, `cursor-grok` `grok-4.7-xhigh` timed out at `900s`). All Round-1 and Round-2 findings from `agy` and `codex` are fixed and deterministically re-verified; see [`qa/RECONCILIATION_14Dec2026.md`](qa/RECONCILIATION_14Dec2026.md).

## Completed steps

1. Applied `v2.0` Rylan Schaeffer & Brando Miranda `math_verify`/reasoning fixes and upstream `#4034`/`#4037`/`#4039` fixes across the 4 canonical `src/` utility modules and both task YAMLs (preserving frozen Experiment 02 `code/pax_utils.py` byte-identical to `bd15a79`).
2. Scrubbed pre-existing hardcoded API keys from `src/deepseek_eval.py`, `src/api_eval.py`, `src/claude_eval.py`, and `src/hf_eval.py` (`0` credential literals remaining across tracked source files).
3. Ran 1-stage opposite-family QA (`codex exec`, `gpt-6-astra`, `ultra` effort; `1 model, 1 stage`), resolved all 7 findings, and pushed initial landing (`f8fe372`).
4. Ran 2 rounds of 4-reviewer Mega QA (`mega_qa_runner.py`), reconciled all Round-1 (`codex` + `agy` `gemini-4-neon-xhigh`) and Round-2 (`agy` `gemini-4-carbon-high` + `codex` `gpt-6-astra` `ultra`) findings (including `NormalizationConfig(units=False)` preserving `1947_11`, article-regex fix for `10/522` Orig & `5/500` Var gold answers, chained/conjunction contradictions, `<think>`/`\boxed` edge cases, `ITIMER_REAL` timer restoration, and `guard.txt` atomic validation), passed `pytest -p no:cacheprovider -v tests` (`50 passed, 1 pre-existing skip, 0 failed`), re-ran `run_rylan_harness_replay.py --historical-replay`, published updated Google Doc `122LXs1VnnY7K9ytWIyKrH7npFsNH3MmnAwn_q5LkEx4`, and rebuilt `paper_latex_and_notes/mega_tech_report/mega_tech_report.pdf`.

## Remaining steps

- Optional (Brando decision): re-run the missing `claude` (after `1:30pm PST` reset) and `cursor-grok` seats to upgrade Mega QA from `INCOMPLETE` (`2/4`) to `4/4`, or waive those seats.

## Blockers

- External provider quota/timeout on 2 of 4 Mega QA seats (`claude` CLI 5-hour limit until `1:30pm PST`; `cursor-grok` `900s` timeout).

## Next resume action

- After `1:30pm PST`, run `claude` and `cursor-grok` against the landed `main` commit if `4/4` sign-off is desired.

## Log

- `12-14-2026 11:28 PST`: Completed initial Experiment 07 replay (`3,000` slots, `0` disagreements, `100%` gold self-check) and wrote reports.
- `12-14-2026 11:45 PST`: Reconciled all 7 Codex QA (`gpt-6-astra`, `ultra`; `1 model, 1 stage`) findings, re-verified `46 passed`, re-ran replay, created companion Google Doc `1jc4fw29N-jw9xtSmCgo6swMzK2IF4wFONF5KlcDltXU`, and rebuilt `mega_tech_report.pdf`.
- `12-14-2026 12:48 PST`: Completed 2-round Mega QA reconciliation (`agy` + `codex` findings fixed; `50 passed, 1 skipped, 0 failed`; `11/15` significant under `mv_v2` McNemar; `em_v1` vs `mv_v2` Orig $\rho = 0.9865$, Var $\rho = 0.9649$), published post-Mega-QA Google Doc `122LXs1VnnY7K9ytWIyKrH7npFsNH3MmnAwn_q5LkEx4`, and rebuilt `mega_tech_report.pdf`. Mega QA status recorded honestly as `INCOMPLETE` (`2/4` seats `ok`).
