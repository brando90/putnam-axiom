# Experiment 11 Live Results: old vs draft-corrected keys

**Status:** COMPLETE (started 12-20-2026 19:05 CST, scored 20:20 CST, last updated 12-20-2026 20:40 CST).
**Predicted vs actual time:** no estimate given; about 85 minutes wall clock including the full 15-model run (about 18 minutes of scoring).
**Thinking effort:** n/a (code); per-model efforts of the archived runs are in the tables.

| Result | Value |
|---|---|
| Reproduction of Experiment 07 `mv_v2` (matched-100, 15 models, 2 splits) | 0 mismatches of 30 |
| Rank stability, Spearman (4 panel-splits) | 1.0, 0.9991, 1.0, 1.0 |
| Largest per-model accuracy shift | 12.42 pp on full variations |
| Matched pairs with both texts unchanged | 65 of 100 |
| Median original-minus-variation drop, old keys | 10.77 pp |
| Median drop, draft keys | 0.0 pp (0 of 15 models have a positive 95% interval) |
| Changed, comparable keys where more models match the old key than the draft key | 0 of 10 (matched set), 0 of 67 (full set) |

Full report: [RESULTS_old_vs_corrected_rescoring.md](expt_v1/results/RESULTS_old_vs_corrected_rescoring.md). The draft keys are unreviewed; this is a sensitivity analysis.

**TLDR-end:** [putnam-axiom: old-vs-corrected-rescoring] Draft key corrections leave rankings intact but erase the matched-pair variation drop (median 10.77 pp to 0.0 pp); the draft keys are still unreviewed.
