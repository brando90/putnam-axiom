# Experiment 11 Live Results: old vs draft-corrected keys

**Status:** COMPLETE (scoring run 12-20-2026 20:01 to 20:20 CST; report written 20:20 to 20:40; revised after light QA 12-20-2026 21:05 CST).
**Predicted vs actual time:** no estimate was given; scoring took about 19 minutes of wall clock.
**Thinking effort:** n/a (code); per-model efforts of the archived runs are in the tables.

| Result | Value |
|---|---|
| Reproduction of Experiment 07 `mv_v2` (matched-100, 15 models, 2 splits) | 0 mismatches of 30 |
| Rank stability, Spearman (4 panel-splits) | 1.0, 0.9991, 1.0, 1.0 |
| Accuracy shift across all comparable full-set variation slots (strong models) | about 12 pp (template-cluster 95% interval about 5.6 to 20.2) |
| Key-changed comparable variation slots, strong models (Opus 5.5 example) | 0 of 45 pass under old keys, 41 of 45 under draft keys |
| Matched pairs with both texts unchanged | 65 of 100 |
| Median original-minus-variation drop, old keys | 10.77 pp |
| Median drop, draft keys | 0.0 pp; 5 of 15 models have a degenerate [0, 0] interval, none has a positive lower bound |
| Changed, comparable items where more models match the old key than the draft key | K1: 0 of 10 matched, 0 of 64 full; K2: 0 of 10 matched, 1 of 66 full (`1947_12`) |

Full report: [RESULTS_old_vs_corrected_rescoring.md](expt_v1/results/RESULTS_old_vs_corrected_rescoring.md). The draft keys are unreviewed; this is a sensitivity analysis.

**Companion Google Doc (12-20-2026):** <https://docs.google.com/document/d/1onAZYcZ7YtDqGWdkUdKO_vCCfW8EzIeQ7cc9o7LsjM4/edit>

**TLDR-end:** [putnam-axiom: old-vs-corrected-rescoring] Draft key corrections leave rankings intact and bring the matched-pair variation drop from a median of 10.77 pp to 0.0 pp; the draft keys are unreviewed and a light QA is recorded in `expt_v1/qa/`.
