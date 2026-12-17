# Autonomous Full-Corpus Lean 4 + Mathlib Gold Reference and Functional Variation Template Verification (`Experiment 08`, `expt_v1`)

**TLDR:** Autonomously formalize and verify all remaining Putnam-AXIOM functional variation generator templates (`105` registered in `src/variations/putnam*.py`, `100` active in `data/Putnam-AXIOM_Variations_v4/test.json`) and Original benchmark problems (`522` in `data/Putnam_AXIOM_Original_v3.json`) in Lean 4 (`leanprover/lean4:v4.22.0` + Mathlib `v4.22.0`) inside `~/putnam-axiom/experiments/08_lean4_gold_reference_and_variation_template_audit_start_17Dec2026/`. A problem or parameterized variation template earns `PROVED` only when its Lean 4 file compiles with zero `sorry`/`admit` and core axioms only under `lean_check.py` (including a non-vacuity `witness` theorem and a `neg_control` refutation theorem) and agrees with an independent `SymPy` or `numeric_check.py` computation. Update `results.md`, `CKPT_putnam-axiom-lean4-gold-audit.md`, `expt_v1/results/results.csv`, `expt_v1/corrections.json`, and `expt_v1/REPORT.md` after every wave batch, commit and push verified milestones directly to `origin/main`, and email `[RUN DONE]` to `brando.science@gmail.com` upon completion, stop sentinel, or reaching the `80%` weekly usage ceiling. Never modify released files in `~/putnam-axiom/data/` or author paid API calls.

Read `~/agents-config/INDEX_RULES.md`, `~/putnam-axiom/AGENTS.md`, and `PROTOCOL.md` before each wave.

## Solver Completion Reminder (Mandatory)

> Solve the entire assigned task, including every required file, question and subtask. Produce the complete required deliverable in the specified output location or response format; an outline, partial draft, progress report or claim of completion is not a substitute. Write/save the output, inspect the actual saved artifact or final response, and run the allowed checks, tests or compilation required by the task. Within the declared time, token, call and tool limits, continue working and fixing errors until the requirements are met or a declared terminal condition is reached. Follow the fixed continuation procedure without resetting budgets. If anything remains unresolved, preserve the best current deliverable and report the exact remaining failures and checks that did not pass; never claim success or invent verification.

## Ground Rules and Hard Constraints

1. **Dataset immutability:** Do **not** modify `data/Putnam_AXIOM_Original_v3.json` or `data/Putnam-AXIOM_Variations_v4/*.json`. Stage all newly discovered answer-key, problem-wording, and `src/variations/putnam*.py` generator fixes in `expt_v1/corrections.json` (changes to benchmark reference data require Trigger Rule 43 strongest two-family acceptance before touching `data/`).
2. **Specification faithfulness over proof search:** Lean 4 certifies only the written theorem statement. Every Lean module `expt_v1/lean/PutnamAxiom/<Mod>.lean` must:
   - State the gold answer (or parameterized template function `template_ans`) as an explicit definition.
   - Prove a named `witness` theorem establishing non-vacuous satisfiability of the hypotheses.
   - Prove `gold_solves` (and uniqueness where uniqueness matters).
   - Prove `neg_control` refuting a perturbed, variable-swapped, or pre-fix buggy answer key so under-constrained specifications cannot pass vacuously.
   - Pass `/Users/brandomiranda/.agents/skills/proof-lean-numeric/scripts/lean_check.py` (`exit_code == 0`, zero occurrences of forbidden keywords or unnamed `example`, core axioms `{propext, Classical.choice, Quot.sound}` only).
3. **Per-item budget & honest status:** Cap proof search at `600` seconds / `5` compile-repair cycles per problem. Assign exactly one status (`PROVED`, `FORMALIZED_UNPROVED`, `DISAGREES`, `UNFORMALIZABLE`). Never call an item verified unless its Lean proof status is `PROVED`.
4. **Stop & budget guards:** Before starting each batch of `10` items:
   - Check `expt_v1/logs/lean_gold_check/STOP`: if present, stop cleanly.
   - Check live weekly usage via `python3 ~/agents-config/tools/plan-router/codex-usage.py --home "$CODEX_HOME"` (or current account meter): if `usedPercent >= 80`, stop launching new batches immediately.
   - Pull/rebase and push verified milestones to `origin/main` every 15–30 minutes (`git diff --check` + `python3 scripts/check_secrets.py` if present; inspect `git diff --staged`).
5. **Completion / stop email:** On exit (completion, `80%` weekly limit, `STOP` file, or error), run `expt_v1/scripts/send_run_notice.py --mode done --status <status>` to notify `brando.science@gmail.com` once per Trigger Rule 70.

## Ordered Wave Queue (`expt_v1/data/full_work_queue.json`)

Skip items already recorded in `expt_v1/results/results.csv` (the `32`-item foreground pilot + `11` dual formalizations are already completed and verified). Process remaining items in batches of `10`:

1. **Wave 1 (Remaining `audit_2026-12-10` key-changed templates & originals):**
   - Remaining key-changed variation templates from `audit_key_changed_templates_24` (`1948_2`, `1972_B2`, `1975_A4`, `2013_B6`, `2014_B2`, `2021_B6`, `2023_A6`, `2023_B3` — skip those already in `results.csv`).
   - Remaining key-changed originals from `audit_key_changed_originals_37` (`27` remaining items).
2. **Wave 2 (All remaining parameterized functional variation templates in `queue_templates_105`):**
   - Formalize the answer once as a function of template parameters in Lean 4, test `src/variations/putnam<YYYY>.py` across `20` random draws + boundary parameters via `/Users/brandomiranda/.local/bin/uv run --python /Users/brandomiranda/.local/bin/python3.12 --with numpy --with sympy`, and record any generator discrepancy or variable collision in `expt_v1/corrections.json`.
3. **Wave 3 (Remaining matched-100 Originals in `queue_originals_522`):**
   - Complete formalization, negative controls, and `SymPy`/`numeric_check.py` checks across the matched-100 evaluation slice.
4. **Wave 4 (Remaining `422` Originals in `queue_originals_522`):**
   - Process in chronological batches of `10`, cross-checking `PutnamBench` statements only after verifying fidelity against `data/Putnam_AXIOM_Original_v3.json`.

After each batch:
- Re-run `expt_v1/lean/build_all.sh` and log timestamped output to `expt_v1/logs/lean_gold_check/`.
- Append new rows to `expt_v1/results/results.csv`, update `expt_v1/corrections.json`, `expt_v1/REPORT.md` (companion dated Google Doc: <https://docs.google.com/document/d/17GCMGbj1tHNf34gOgPM-VgZf6vw6lKOTCYIA3T2Cbs4/edit>), `results.md`, and `CKPT_putnam-axiom-lean4-gold-audit.md`, and push verified commits to `origin/main`.

TL;DR: Autonomously processes Waves 1–4 of Putnam-AXIOM (`105` parameterized variation templates and `522` Originals) using Lean 4 (`v4.22.0` + Mathlib), `lean_check.py`, `SymPy`/`numeric_check.py`, and negative controls, updating `results.csv`, `corrections.json`, `REPORT.md`, `results.md`, and `CKPT_putnam-axiom-lean4-gold-audit.md` and sending a `[RUN DONE]` notice upon completion or budget stop.
