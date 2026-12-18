# Experiment 09: Lean 4 statement and reference-key verification of all 522 originals and all 100 variation templates

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/audit/dataset-key-text-fixes-2026-12-10/experiments/09_lean4_statement_and_key_verification_522_originals_100_templates_start_17Dec2026/README.md>

**TLDR:** For every Putnam-AXIOM item (522 originals, 100 functional-variation templates covering the 500 released variations plus sampled and edge parameter draws) a model writes a faithful Lean 4 statement, Lean 4.22 with Mathlib checks that it compiles, a reader from another model family judges the statement and the stored reference key, and a verdict is recorded: `correct`, `wrong_key`, `vacuous`, `over_constrained`, `problem_defect` or `unresolved`. No pilot stop-gate: the run covers all 622 items. Lives on the audit branch only; `main` is not touched (Brando, Dec 10: "Don't push to main" for Putnam-AXIOM fixes).

**Builds on:** Experiment 08 (Mac assistant, on main): its pilot rows (main's corrected `pilot_repair/results.csv` at 7d8c0a3: 10 PROVED, 18 DISAGREES, 1 FORMALIZED_UNPROVED, 3 UNFORMALIZABLE; the earlier 33-row acc2bbc ledger was withdrawn) cover 34 of this experiment's items, which were skipped and not re-run here, the 1947_2 defect is fixed in the prompts; see PROTOCOL.md.

**Follow-up (12-18-2026):** a second-reader review of the 19 flagged items, proposed fixes (no `data/` edit), the key comparison against main and the corrected Experiment 08 rows are in `expt_v1/results/summary.md` (section "Follow-up review") and `expt_v1/proposals/PROPOSAL_LIST.md`.

## Hypothesis and decision criterion
- Question: after the Dec 10 audit and fixes (branch tip `61cba2f`), how many stored keys are wrong, and how many items cannot be stated faithfully (vacuous, over-constrained or ill-posed)?
- What it proves: a `correct` verdict means a Lean-compiling statement that a second model family judged faithful AND whose independently derived answer equals the stored key. It is NOT a Lean proof of the statement (the statement is `sorry`ed; proving every key is a different experiment). A `wrong_key` verdict needs two of three model families to agree.
- Decision: items with `wrong_key`, `vacuous`, `over_constrained` or flagged template instances go to the audit branch changelog for a human maintainer; `unresolved` stays in the denominator.

## Method
See `PROTOCOL.md` (frozen before the run) and `expt_v1/`. Status and counts: `results.md`.
