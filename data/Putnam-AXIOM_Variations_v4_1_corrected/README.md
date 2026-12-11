# Putnam-AXIOM Variations v4.1 (corrected, DRAFT for review)

Date: 12-10-2026. Status: proposal on branch `audit/dataset-key-text-fixes-2026-12-10`. Not merged to `main`, not published to the public dataset.

An outside auditor reported key and text defects in v4 (at least 57 of 500 variations in 15 of 100 base problems, 63 findings). Every reported item was reproduced, then the whole benchmark (522 originals, 500 variations) was audited and fixed. Full write-up: `experiments/02_frontier_models_original_vs_variations_nov2026/audit_2026-12-10/` and `results.md` in that experiment folder.

## Files
- `variations_full.json`, `variations-00000-of-00001.parquet`: the 500 corrected variations (same schema as `data/Putnam-AXIOM_Variations_v4/test.json`).
- `../Putnam-AXIOM_Variations_v4/test.json`, `original.json` and `../Putnam_AXIOM_Original_v3.json` on this branch hold the corrected variations, the 100 matched originals and the 522 originals. The v4 files on `main` are the old data.
- Row-level changelogs: `experiments/02_.../audit_2026-12-10/changelogs/` (`changelog_variations.csv` 724 entries, `changelog_originals.csv` 155 entries, `flagged_not_changed.csv`).

## What changed
- Variations: 285 of 500 rows changed (65 of 100 groups): 166 problem texts, 93 answer keys (24 groups), 74 solution-text-only edits.
- Originals: 97 of 522 edited (74 problem texts, 37 answer keys). A change to an original was made only when verified by sympy or by hand (policy: no change on style nitpicks).
- Group 48 pairing: variation rows 240-244 are variations of 1976 A3, not 1976 A4; the matched original is now 1976_A3.
- Duplicate-letter and partial-rename fixes (letter used in two roles), original-letter keys, normaliser-changed keys, the 2001 A4 constants (key now `k(7-3\sqrt{5})/4`), duplicated rows 132/134, 206/208, 397/398 (distinct variables), typos and `{{enumerate}}` formatting.
- Grader v2 (`src/lm_evaluation_harness/tasks/putnam_axiom/utils.py`): depth-aware `=` cut, whole-token word removals, tuple-aware compare, no lossy parse; `tests/test_grader_v2.py`.

## Known limits
- Model outputs in experiment 02 were generated on the old texts. Only rows whose text did not change can be re-scored validly (key-only or untouched rows); see `results.md`.
- Items reviewers flagged but the adjudication left unchanged: `changelogs/flagged_not_changed.csv`, plus 19 originals with wording or answer-shape notes (1938_10, 1938_12, 1938_13, 1938_8_ii, 1939_4, 1942_4, 1961_13, 1958_3, 1962_11, 1963_4, 1964_1, 1967_A4, 1974_A3, 1974_A6, 1974_B6, 1975_A4, 1985_A6, 2005_B2, 2023_A6) and rows 50-54 (a 0^0 convention nitpick).
- Where two reviewers patched the same original differently, the first adjudicator's patch won (2021_B6 key 1/4 over 2/3; 2023_A6 n(n+1)/2 over N(N+1)/2); worth a second look by a maintainer.
- The unmerged `v5-release-05dec` branch rewrites 88 variation rows; 52 of them overlap rows changed here, so the two will need a manual merge.
- Final verification pass by Gemini 4 Carbon (high) and Gemini 4 Neon (xhigh) on the patched data was still running at commit time; results will be added in a follow-up commit.
