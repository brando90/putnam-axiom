# PREREG addendum: statistics for the v5 rescore (written 2026-12-05, 3:20 PM PT, at Codex's request)

Status: written after the v5 scores had landed (the last of 31 v5 cells finished at 3:12 PM PT). The estimator below was fixed from the structure of the data (families, snapshots, seeds), not tuned on any result. The first run of the estimator was inspected for errors only, and one reporting change followed (the table 7 comparison uses the row-weighted family-clustered interval so that it compares like with like). No decision rule or headline wording in PREREG_V5_RESCORE_05Dec2026.md changes.

Clarification of the interval wording in that file ("two-level paired bootstrap, problems x seeds"):

1. The resampling unit for variation splits is the original problem family, keyed by (year, id). A drawn family brings all its variants across all snapshots in the split. The v5 splits have these structures across the five snapshots: rewritten 88 rows from 24 families (15 with 5 rows, 2 with 3, 7 with 1); rewritten + rest 388 rows from 83 families; renamed 112 rows from 26 families, kept as its own split and never merged.
2. Eval seeds are resampled within each draw. The family draw and the seed draw are shared by every arm (base and fine-tuned, 7B, 14B, ck800), every prompt and every dataset version, and gains are computed within each draw.
3. The difference in gains is the variations gain minus the originals gain of the same drawn families and seeds.
4. Weighting: family-equal is primary (mean within family, then across families); row-weighted is reported as a sensitivity check. Both are always reported.
5. 10,000 draws, RNG seed 20261205, 95% percentile intervals. Implementation: src/family_bootstrap.py and src/family_bootstrap_report.py; tests: tests/test_family_bootstrap.py.
6. Counts of rows, families and seeds are reported with every table (table 6 of FAMILY_BOOTSTRAP_TABLES.md).
