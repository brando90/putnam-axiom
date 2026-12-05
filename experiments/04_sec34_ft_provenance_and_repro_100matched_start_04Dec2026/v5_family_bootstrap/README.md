# v5 family-clustered bootstrap (Codex request, Dec 5 2026)

Files
- FAMILY_BOOTSTRAP_TABLES.md: the interval tables (TL;DR, definitions, tables 1 to 7). Generated.
- family_bootstrap_results.json: every number, draw fingerprints, coverage.
- STATS_AUDIT_05Dec2026.md: audit of earlier intervals.
- SLIDE57_RECOMPUTED_FAMILY_CIS.md: slide-57 cells recomputed (old interval shown beside the new). SLIDE57_OLD_TABLE_COPY_from_PR8_25f2cc4.md is the table as sent.
- PYTEST_OUTPUT_family_bootstrap.txt: test run at 94653b2 plus these files.
- outcomes_compact.json, a10_compact.json: per-cell exact-match bits by eval seed, extracted read-only from the raw eval outputs by extract_outcomes.py and extract_a10.py (run on skampere1).

Rerun (CPU, about 10 seconds):
`python3 src/family_bootstrap_report.py --test-json data/Putnam-AXIOM_Variations_v5/test.json --outcomes experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/v5_family_bootstrap/outcomes_compact.json --out-dir experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/v5_family_bootstrap`
