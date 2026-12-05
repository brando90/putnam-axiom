# PREREG: rescore on Putnam-AXIOM Variations v5, three-way split (12-05-2026, written before any v5 score exists)

Grok Bot for Brando. Scope decisions, verbatim: 11:25 PT "I think if there are 30 same ones, we should make them genuine variations ..."; 11:44 PT
"Go with PA: fix the 85, report renamed items as their own split."; 11:45 PT "fix it oproperly of course, I never want to see that bug again".
Numbering: kept outside the AMENDMENT_NN series on purpose (AMENDMENT 15 is being drafted in parallel); the PR #8 owner may renumber it.
Commit time of this file is the preregistration time. No v5 evaluation has been run when it is committed.

## Data
- `data/Putnam-AXIOM_Variations_v5/` (branch `v5-release-05dec`): v4 with 88 rows rewritten (82 core near-copy + same-answer rows incl. the 3
  identical ones, 1952_1 sets 2-5, 2 stale-text defect fixes). Every row carries `split`:
  - **rewritten** (88; set 1: 17): genuine functional variations, answer verified by code, model QA in CHANGELOG.md;
  - **renamed** (112; set 1: 22): still >= 0.95 similar to the original, listed in `renamed_allowlist.json` (92 rename_only + 20
    small_constant_change with a different answer). Not genuine variations; never pooled with the others;
  - **rest** (300; set 1: 61): unchanged from v4 and passing the guard.
- Splits come from text only (variation_guard + generator type), fixed before scoring.

## Cells (R1, queued now on the skampere1 dispatcher, GPUs 2-7 only, after the A12 queue)
- Models: base 7B, 7B L (`runs/train_LC/final`), base 14B, 14B L (`runs/train_LC_14B/final`), ck800 (Eric's 14B LoRA checkpoint-800).
- Prompts: `eric_train`, `p_raw`, `harness_exact`. Variation snapshot 1. Eval seeds 0-4, per-request seeding (AMENDMENT 14). Sampling as A12.
- v5: 5 models x 3 prompts = 15 jobs. v4 counterparts: eric_train and p_raw come from the A12 cells (same models, seeds, snapshot);
  `harness_exact` v4 is not in A12, so 5 v4 harness_exact jobs are added. Total 20 jobs (same per-job cost as an A12 cell).
- The evaluation script in the PR #8 checkout still has the pre-allowlist guard, so v5 jobs pass `--allow-near-copies` (logged to
  `v5_build/rescore/variation_guard_overrides.log`); the renamed rows are separated at analysis time by `split`, never pooled.
- R2 (approved by the parent agent at 12:06 PT, relaying Brando's standing launch-by-default rule; preregistered here before any v5 score exists):
  snapshots 2-5 for base 7B, 7B L, base 14B, ck800 with `eric_train`, v5 (4 models x 4 snapshots = 16 jobs), to raise n for the rewritten split
  (set 1 alone has 17 rewritten rows; sets 1-5 have 88). Cell names `V5-<model>-eric_train-s<k>`. R1 + R2 = 36 jobs, within the existing budget.
  Priority: R1 (v5 set-1 jobs) is queued first; R2 is appended behind it and behind A12. If the A13 GPU-hour ledger gets tight, R1 keeps
  priority and R2 is the first thing deferred (decided by the budget, never by results).
- Pooled reading (fixed now): "all snapshots" = snapshots 1-5 of the four R2 models (eric_train); snapshot 1 only for models/prompts not in R2.

## Reported numbers (fixed now)
- For every cell: accuracy on originals; on v5 variations overall, and on each split (rewritten / renamed / rest) with n; the
  always-`\boxed{0}` baseline per split; two-level paired bootstrap 95% CIs (problems x seeds, 10,000 draws; AMENDMENT 14).
- Contrasts: FT minus base (7B L - base 7B; 14B L - base 14B; ck800 - base 14B) on originals and on each split; v5 vs v4 on the same
  rows (rest and renamed rows are text-identical in v4 and v5, so they double as a replicate; rewritten rows are the change).
- Headline wording rule (slides 56-57): the variation number quoted is v5 **rewritten + rest** (genuine variations), with **renamed**
  shown separately. The v4 number is shown next to it until replaced. If a contrast changes sign or its CI stops/starts excluding 0
  between v4 and v5, that is stated, not hidden.
- Predictions (written now): the FT-minus-base gain on originals is unchanged (same data); on variations the renamed split shows the
  largest FT gain (near-copies of trained items), rewritten the smallest; v5 genuine-variation FT gain <= v4 FT gain.
