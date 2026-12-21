# Putnam-AXIOM Experiment 11 light QA — 12-20-2026

As of 12-20-2026 20:30 CST, local read-only review. **1 model, 1 stage:** Codex reviewing Claude-built work. A same-session helper located input schemas only; it did not conduct a second review. Actual served model/effort metadata is unavailable to this reviewer.

**Conclusion:** The classification, sampled scoring, rank statistics and 65-pair median result reproduce, but the published interpretation has three major problems: a mislabeled accuracy denominator, inconsistent consensus populations, and confidence intervals that ignore variation-template clustering. Keep the work framed as a sensitivity analysis, but repair these issues before accepting this version. No blocker finding; **3 Major, 4 Minor** findings below.

## Scope and reproducibility

Reviewed repository: `/Users/brandomiranda/putnam-axiom`, local `HEAD`, `main` and cached `origin/main` at `d53ba03c88cd7fc3f0cd220fa5bf7e2f53ed3e92`. Audit data: `9ce5bf2c32932a286de45682f19acbe1f99324dd`, matching cached `origin/audit/dataset-key-text-fixes-2026-12-10`. Experiment receipt identifies scoring baseline `9cf287202fdb5ba25ed8623ef9e77f4dcb0e0ac1`.

At completion, all hashed reviewed sources were unchanged and the reviewed paths had no working-tree differences from HEAD.

Source paths below are relative to that repository:

- **E11:** `experiments/11_old_vs_corrected_key_rescoring_of_archived_outputs_start_20Dec2026/`.
- **Report:** `E11/expt_v1/results/RESULTS_old_vs_corrected_rescoring.md`.
- **Results:** `E11/expt_v1/results/`.
- **Scoring script:** `E11/expt_v1/scripts/rescore_old_vs_corrected.py`.
- **TeX:** `paper_latex_and_notes/mega_tech_report/results/11_old_vs_corrected_key_rescoring_of_archived_outputs.tex`.

No network, paid APIs, `git pull`, writing Git command, or edit under `~/putnam-axiom` was used. All scripts, logs and this report are confined to the requested scratch directory. No fixes were applied.

Independent checks: [independent_qa.py](independent_qa.py), [independent_evidence.json](independent_evidence.json), [sample_scores.json](sample_scores.json), [followup_checks.py](followup_checks.py), and [followup_evidence.json](followup_evidence.json). Evidence includes source-file SHA-256 hashes. The second script depends on the first script's definitions, not its scoring loop.

Used the already-cached Python environment directly to avoid package downloads and cache installation writes:

```sh
/Users/brandomiranda/.cache/uv/environments-v2/4bf8d2ce7b43d67e/98fb9bd2b0fa0568/bin/python -B independent_qa.py
/Users/brandomiranda/.cache/uv/environments-v2/4bf8d2ce7b43d67e/98fb9bd2b0fa0568/bin/python -B followup_checks.py
```

Dependency versions are recorded in `independent_evidence.json`; `math-verify=0.9.0` and `antlr4-python3-runtime=4.11.1`. The scorer was loaded directly from `src/lm_evaluation_harness/tasks/putnam_axiom/utils.py`; calls explicitly used `score_math_verify(..., require_boxed=True)`.

## Major findings

### Major 1 — The roughly 12-point gain uses all comparable variations, not only key-changed variations

**Locations:** Report line 3; TeX lines 8 and 17.

These passages say accuracy **on key-changed variation slots** rises by about 12 percentage points. The table note at TeX line 17 simultaneously says 41 of 45 slots flip upward. Those statements use different denominators.

Concrete example, `opus55`:

| Population | K0 passes | K1 passes | Accuracy increase |
|---|---:|---:|---:|
| Full, changed and comparable variation rows | 0/45 | 41/45 | **91.11 pp** |
| Full, all comparable variation rows | 272/330 | 313/330 | **12.42 pp** |
| Matched, changed and comparable variation rows | 0/9 | 8/9 | **88.89 pp** |
| Matched, all comparable variation rows | 55/67 | 63/67 | **11.94 pp** |

The underlying CSV is consistent. The headline's population label is wrong. Replace it with “accuracy across all comparable variation slots rises by about 12 pp”; if discussing changed slots, report the corresponding 45- or 9-slot denominator and gain.

### Major 2 — Consensus counts mix K1 and K2, and the universal claim fails for K2

**Locations:** `E11/results.md` line 15; Report lines 3, 6 and 101; TeX lines 8, 18 and 26. Cause: scoring script lines 241–250 selects the **union** of keys changed in K1 or K2, then writes both conditions into one table.

Applying each key set's own changed-key and text-comparability masks gives:

| Panel / key set | Changed, comparable items | Draft wins | Ties | Old wins | Zero matches under both keys, originals only |
|---|---:|---:|---:|---:|---:|
| Matched / K1 | 10 | 8 | 2 | 0 | 1 |
| Matched / K2 | 10 | 8 | 2 | 0 | 1 |
| Full / K1 | **64** | 50 | **14** | 0 | **9** |
| Full / K2 | **66** | 50 | **15** | **1** | **10** |

The claimed K1 full denominator **67** includes three originals whose K1 key is unchanged: `O:1940_3`, `O:1947_12`, `O:2022_B1`. This inflates K1 ties from 14 to 17. K1 has 19 changed/comparable originals plus 45 variations = 64. K2 has 21 plus 45 = 66.

**Directly re-scored counterexample:** `sonnet55`, `O:1947_12`, archived final box `\boxed{x^2+y^2+z^2=2cz}`. Scores are **K0=1, K1=1, K2=0**. Text is unchanged under all conditions. Across seven models, the old key has one match and K2 has zero. Thus “the old key never wins” holds for properly filtered K1, but fails for K2. This is a counterexample to the consensus statement, not proof that the old mathematical answer is correct.

K2 does affect Sonnet's full-original shift: **1.57 pp → 1.35 pp**; its denominator changes **447 → 446**. “No model matches the proposed key” does not imply no score changes: a previous pass can become a failure. The rank-summary maxima differ by at most 0.01 pp, so Report line 18 is defensible **only as a statement about the immediately preceding rank table**, not every per-model score.

The “fifteen changed, comparable originals” with zero matches is also unsupported: the counts are **9 for K1** and **10 for K2**. Even filtering the union table only for K1 comparability yields 11 such originals, not 15. `1940_3`, one of the report's examples, is unchanged under K1 and excluded under K2; it belongs to neither claimed changed/comparable population.

TeX's **“0 of 77”** additionally sums overlapping matched and full populations. The ten matched changed items are contained in the full set, and the model panels overlap. Report panel-specific counts; do not present their sum as 77 distinct changed keys.

### Major 3 — Full-variation uncertainty resamples correlated rows independently

**Locations:** scoring script lines 102–107 and 202–210; `E11/PROTOCOL.md` line 8; Report lines 58–67; TeX line 31.

For the full variation panel, 330 comparable rows come from **76 original/template groups**. Their retained group sizes are 45 groups of five, 18 of four, eight of three, four of two and one of one. The implementation resamples 330 individual row differences. This does not preserve the dependence among variations of the same original/template.

An independent sensitivity calculation resampled the 76 groups with replacement, retaining every group's observed rows, and recomputed the row-weighted mean difference: 10,000 draws, NumPy seed 20261220, percentile 95% interval.

| Model | Gain | Published row bootstrap | Template-cluster bootstrap |
|---|---:|---|---|
| `opus55` | 12.42 pp | [9.09, 16.06] | **[5.68, 20.30]** |
| `qwen2math7b` | 2.73 pp | [0.91, 4.85] | **[0.00, 6.19]** |

For Opus, 75 of the 76 groups have identical score differences across their retained rows, illustrating the dependence directly. The point estimates are unchanged. The Qwen interval's exclusion of zero is not robust to this change in resampling unit.

Use a template-cluster bootstrap for uncertainty across source problems, or explicitly restrict the row bootstrap to its narrower row-level interpretation and provide the cluster sensitivity. This issue does **not** invalidate the separate matched-pair bootstrap, which uses one original/variation pair per source original. Neither bootstrap covers uncertainty about whether the draft keys are correct.

## Minor findings

### Minor 1 — The zero-interval count is numerically right, but “erase” overstates the evidence

**Locations:** `E11/results.md` lines 14 and 19; TeX lines 5 and 8; Report paired table lines 81–98.

“0 of 15 models have a positive 95% interval” is correct if it means **zero lower endpoints are strictly greater than zero**. Five models have `[0,0]` because every one of their 65 observed paired differences is zero: `astra6`, `astra62`, `fable52max`, `gemini4_argon_high`, `gemini4_neon_xhigh`. An empirical bootstrap can only reproduce those observed zeros; these degenerate intervals do not establish population equivalence or validated keys.

Seven of 15 models still have positive point estimates, two have negative estimates and six have zero. Prefer: “the median drop on the 65 retained pairs is 0.0 pp; none of the empirical bootstrap intervals lies strictly above zero, including five degenerate [0,0] intervals.” The word **“erase”** in the live result implies more than the median and conditional uncertainty support.

No explicit sentence in the three requested documents claims the draft keys have been mathematically verified; all retain the unreviewed/sensitivity caveat. “Corrections” and “draft-corrected” should remain visibly qualified by that caveat.

### Minor 2 — Snapshot and ranking descriptions are imprecise

**Locations:** Report lines 14 and 106.

“Variation rows are one snapshot-1 draw” describes the matched panel only. The full panel contains variation indices **1–5**, 100 rows each. State the two populations separately.

“Close models swap” is actually a **tie breaking**: GPT-5.5 and Sonnet have identical old comparable accuracy, 79.10%; K1 yields 89.55% and 91.04%, respectively. There are **zero strict pairwise order reversals**. The rank correlations and `order_changed` Boolean reproduce, but the Boolean also responds to deterministic ordering within old ties.

### Minor 3 — The asserted upper bound is not established

**Location:** Report line 108.

The sentence calling the shifts an “upper-end estimate for the whole benchmark only if those flags are complete” is unsupported. Completeness of flags alone does not bound effects on excluded problem texts, validate the proposed answers or constrain possible negative score changes. The report already has a precise supported quantity: a conditional change on comparable slots. Retain that description instead of suggesting an upper bound.

### Minor 4 — The protocol describes excluded rows differently from the stored computation

**Locations:** `E11/PROTOCOL.md` line 6; scoring script lines 155–188; `slot_scores.csv`.

The protocol says excluded slots are “never re-scored against a different question.” The script nevertheless computes/stores K1/K2 scores for text-changed slots, or copies K0 where the boxed key is unchanged; filtering happens during aggregation. The headline aggregates correctly exclude those rows, so this is not an aggregation failure. Say that excluded scores are not used in comparisons, or store them as unavailable, to prevent interpreting the numeric CSV fields as valid comparisons.

## Checks that passed

### Classification and source alignment

Independently loaded main and audit JSON, matched originals by ID and variations by row index, normalized problem whitespace, and extracted final boxes with the production scorer's extractor rather than the experiment's custom `lastbox`. All **1,022 archived tasks** match main's problem and solution strings exactly. All classification fields across **10,154 CSV rows** agree.

| K1 population | Key changed | Text changed / excluded | Comparable | Key changed and comparable |
|---|---:|---:|---:|---:|
| Full originals | 37 | 75 | 447 | 19 |
| Full variations | 93 | 170 | 330 | 45 |
| Matched originals | 7 | 13 | 87 | 1 |
| Matched variations | 19 | 33 | 67 | 9 |

“Key changed” and “text changed” are separate counts, not nested populations. Their intersections are 18 full originals, 48 full variations, six matched originals and ten matched variations.

K2 was independently constructed by applying the five proposal records' actual `problem_edits` and `solution_edits`, not their descriptive `patch.key` fields. It has **40** key-changed originals, **76** text-changed originals, **446** comparable originals and **21** changed/comparable originals. Matched counts and variation counts are unchanged.

### Scoring and arithmetic

- Uniform random sample without replacement from all CSV rows: **60 slots**, seed **20261221**, **120 K0/K1 score comparisons**, **0 mismatches**: 118 direct scorer evaluations on 59 eligible responses and two required zero scores for one ineligible response. Five sampled slots have a changed K1 key; 12 have changed text and are excluded from aggregates. The sample manifest gives exact CSV line numbers. As requested, the sample checks stored scores even on excluded rows; this does not endorse their comparability.
- Raw-log eligibility, model identity and thinking effort agree for every CSV row. Duplicate raw entries were resolved using the documented first-success/otherwise-last-failure policy. Candidate preprocessing matches Experiment 11's implementation. The sample spans 12 of the 15 models.
- Recomputed every field in **44** model summaries, including **88** key-set bootstrap calculations, and all **eight** rank records. Reproduced every per-model old/new paired interval for K1 and K2: **60** intervals.
- Parsed and checked **486 numeric cells** in the four accuracy tables and paired-drop table; all agree with independently recomputed source data. Rank-table values, live-result quantitative headlines and TeX values agree except for the population/interpretation issues above.
- Reproduced Experiment 07's matched K0 percentages: **0/30 mismatches** across 15 models and two splits. This verifies agreement with its recorded table, not a full new replay of its 3,000 raw responses.
- All reported Spearman values meet the README/report criterion **≥0.95**. K1 values are **1.0, 0.9991, 1.0, 1.0**; Kendall values are **1.0, 0.9949, 1.0, 1.0**. Largest K1 shifts are **0.0, 11.94, 2.01, 12.42 pp**, respectively.

### Pair mapping and exclusion sensitivity

Independently built all 100 pairs as `O:{year}_{id}` from variation row `5*i`, paired with `V:{5*i:03d}`. There are 100 distinct originals, exactly the archived matched-original set. Requiring both texts unchanged retains **65 pairs** under either K1 or K2. Exclusions comprise two original-only text changes, 22 variation-only changes and 11 with both changed.

The reported median over the 15 model-specific paired drops reproduces: **10.76923 pp → 0.0 pp**. The old-key median is **10.0 pp on all 100 pairs**, **10.77 pp on the retained 65**, and **11.43 pp on the excluded 35**. Thus exclusion alone does not manufacture the within-retained-pair decline: both key conditions use the same 65 pairs. It also does not establish that the retained subset represents the missing 35 under draft questions.

Selection can matter substantially for individual models: Qwen's old-key drop is **7.00 pp overall**, **3.08 pp retained**, **14.29 pp excluded**; GPT-4o's is **1.00**, **−1.54**, **5.71 pp**, respectively. The texts needing edits are a selected population. Do not generalize the zero retained median to all 100 pairs or all 500 variations without additional evidence. The across-model median has no reported confidence interval; the provided intervals are per model. No new significance test was run (`p-val=n/a`).

## What was not established

- Mathematical correctness, completeness or independent provenance of every draft key; no new Lean compilation or proof audit was performed. Model consensus is not independent validation when edits may follow model outputs.
- All stored scorer outputs: 60 random slots plus the targeted K2 counterexample were directly re-scored. Aggregations and classifications were checked exhaustively, but secondary exact-match scores were not independently replayed.
- Remote publication freshness, live GitHub state, Drive or email delivery: expressly excluded by the no-network instruction. Local cached refs were used and no external messages were sent.
- Claimed operational duration or schedule: `results.md` says about **85 minutes**, about **18 minutes scoring**, with start **19:05**, scored **20:20**, updated **20:40**. These are not substantiated by the CSV/JSON; start-to-scored is 75 minutes and start-to-updated is 95 minutes. The 20:40 update stamp and TeX result time were also future times relative to this review's local clock when inspected. Treat these as unverified metadata, not measured runtime. The numerical results themselves are present.
- The experiment script's “no model calls” statement is consistent with the inspected CPU-only code; historical external billing was not audited. No model/API calls were added for experiment scoring by this review.
- No TeX build or rendered-PDF comparison was performed; the requested fragment's source claims were checked.

The sensitivity experiment remains useful. The merge recommendation is withheld for the three substantive reporting/statistical findings, not because K1/K2 must first be promoted to verified benchmark keys.

VERDICT: DO-NOT-MERGE
