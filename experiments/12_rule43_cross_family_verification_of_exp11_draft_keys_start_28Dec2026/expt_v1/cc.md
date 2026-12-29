# Experiment 12 Execution Prompt: Rule 43 Cross-Family Verification of Experiment 11 Draft Keys

**TLDR:** Independently audit all `130` draft answer-key edits (`37` Originals + `93` Functional Variations across `24` template groups) from `origin/audit/dataset-key-text-fixes-2026-12-10` (`9ce5bf2`) plus the `5` Experiment 09 `K2` Original patches behind Experiment 11 under Trigger Rule 43 (`gpt-6-astra` at `ultra` effort and `claude-fable-5-1` at `max` effort). Success requires `130/130` `K1` and `5/5` `K2` blind mathematical verdicts with Python/SymPy verification evidence, verified runtime model/effort receipts, and deterministic CPU re-scoring of Experiment 11's `10,154` archived model-slot rows across `K0`, `K1_strict`, `K1_lenient`, `K1_clean_excl`, and `K1_draft`. Deliverables are `rule43_item_ledger.csv`, `verified_rescore_model_summary.csv`, `verified_paired_drop_matched100.json`, and `RESULTS_rule43_draft_key_verification.md` under `expt_v1/results/`, mirrored to `results.md`, `mega_tech_report.pdf`, and a dated Google Doc. Never touch `data/` gold files, never invoke `clauded` personal on hold, never expose archived model responses to the key checkers, and spend `$0.00` in paid API calls.

Read `~/agents-config/INDEX_RULES.md` and [`../PROTOCOL.md`](../PROTOCOL.md) before executing any step.

## Solver / Auditor Completion Reminder

> Solve the entire assigned task, including every required file, question and subtask. Produce the complete required deliverable in the specified output location or response format; an outline, partial draft, progress report or claim of completion is not a substitute. Write/save the output, inspect the actual saved artifact or final response, and run the allowed checks, tests or compilation required by the task. Within the declared time, token, call and tool limits, continue working and fixing errors until the requirements are met or a declared terminal condition is reached. Follow the fixed continuation procedure without resetting budgets. If anything remains unresolved, preserve the best current deliverable and report the exact remaining failures and checks that did not pass; never claim success or invent verification.

## Steps

1. Run `expt_v1/scripts/build_manifest_and_packets.py` to freeze `expt_v1/data/manifest_130_draft_key_edits.json`, `expt_v1/data/review_schema.json`, and the `8` blind packets under `expt_v1/data/packets/`.
2. Commit the pre-measurement freeze (`WIP: Exp 12 freeze ...`) before invoking any model calls.
3. Run `expt_v1/scripts/run_rule43_batches.py --seat astra_ultra` to audit all `8` packets (`130` `K1` + `5` `K2` items) with `codex exec -m gpt-6-astra -c 'model_reasoning_effort="ultra"'` (`OPENAI_API_KEY` unset) and verify rollout `turn_context` model/effort for every packet.
4. At `>= 18:40 CST`, run `expt_v1/scripts/run_rule43_batches.py --seat fable51_max --preflight-only` on `clauded-vals` (`~/.claude-vals`, `ANTHROPIC_API_KEY` unset), and if subscription-entitled, run all `8` packets; otherwise record the exact blocking receipt and keep Seat B `PENDING`.
5. Run `expt_v1/scripts/rescore_verified_keys.py` to produce `rule43_item_ledger.csv`, `rule43_summary.json`, `verified_rescore_model_summary.csv`, `verified_paired_drop_matched100.json`, and `RESULTS_rule43_draft_key_verification.md`.
6. Update `../results.md`, `../../README.md`, and `../../../paper_latex_and_notes/mega_tech_report/`, run deterministic checks (`pytest`, `build_mega_report.py --check`, `git diff --check`) and independent QA, and push to `origin/main`.

TL;DR: Build the frozen `130+5`-item blind packets, audit every draft key edit with `gpt-6-astra` (`ultra`) and (if subscription-entitled after reset) `claude-fable-5-1` (`max`) using Python/SymPy, and deterministically re-score Experiment 11's `10,154` archived rows under strictly verified keys with `$0.00` API spend and `0` edits to `data/`.
