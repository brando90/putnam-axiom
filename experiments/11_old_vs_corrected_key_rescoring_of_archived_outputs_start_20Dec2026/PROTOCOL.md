# PROTOCOL (recorded 12-20-2026, after the scoring design and a one-model smoke test; no outputs had been analyzed)

**Inputs.** Archived outputs of 15 models on the 200 matched slots (100 originals, 100 snapshot-1 variations), and of 7 models (`astra6`, `astra62`, `gpt4o`, `gpt55`, `opus55`, `qwen2math7b`, `sonnet55`) on all 522 originals and 500 variations. Pinned: `main` at 9cf2872, audit branch `9ce5bf2`.
**Models and spend.** None; pure CPU, Python 3.12, math-verify, sympy, scipy, antlr4 4.11.1. Thinking effort is read from each raw log (`max`, `xhigh`, `high`, `default (unset)`, `n/a (non-reasoning)`).
**Key sets.** K0 released keys; K1 audit-branch draft; K2 = K1 plus the five Experiment 09 proposed original fixes.
**Comparable slot.** A slot is scored under K1 or K2 only if that key set's problem text equals the text the model answered (whitespace-normalized). Other slots are excluded from every comparison and counted; `slot_scores.csv` still stores a K1/K2 number for them, which must not be read as a valid comparison.
**Grader.** `mv_v2` (boxed-required math_verify) primary; `em_v2` is computed per slot but not used for headlines. The K0 scores must reproduce Experiment 07's `mv_v2` percentages exactly (they do, 0 of 30 mismatches).
**Statistics.** Paired bootstrap, 10,000 draws, seed 20261220, over comparable slots; Spearman and Kendall across models; paired drop over matched pairs whose original and variation are both comparable.
**Pass/fail.** Rank-stability criterion above. Everything else is descriptive.
**Not claimed.** That the draft keys are right. Their provenance is mixed and unreviewed.

**Update 12-20-2026 20:40 CST (commit `0c30147`, after light QA; timestamp reconciled 12-28-2026).** Added: consensus counts per key set (each with its own changed-and-comparable items), a template-cluster bootstrap for the full panel (the five variations of one original resampled together), and wording that the shifts are conditional on comparable slots, not bounds. The row bootstrap in `model_summary.csv` is kept as a secondary, narrower interval.
