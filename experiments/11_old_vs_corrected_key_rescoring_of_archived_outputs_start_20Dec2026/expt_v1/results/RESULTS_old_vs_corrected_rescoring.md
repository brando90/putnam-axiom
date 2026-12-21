# Old vs draft-corrected keys: re-scoring archived outputs (12-20-2026)

**TLDR:** Under the audit branch's unreviewed draft keys, model rankings barely change (Spearman 0.9991 to 1.0). Accuracy across all comparable variation slots rises by about 12 pp for the strong models (on the 45 key-changed variation slots themselves they go from 0 to about 41 passes). On the 65 matched pairs whose original and variation are both unchanged, the median original-minus-variation drop falls from 10.77 pp to 0.0 pp. This is a sensitivity analysis of how much the headline depends on the draft keys, not a corrected benchmark.

## Setup
Primary grader `mv_v2`; thinking effort per model is in the tables (read from the raw logs). Draft keys change 37 originals and 93 variation rows. Of these, 18 originals and 48 variation rows also changed text, and in total 75 originals and 170 variation rows changed text; those slots are excluded because the archived answer belongs to an obsolete question. On the matched 100: 7 originals and 19 variations have a changed key; 13 and 33 have changed text; the changed-key and comparable counts are 1 original and 9 variations. K2 (K1 plus the five Experiment 09 proposals) has 40 key-changed originals and 21 changed-and-comparable ones; `1940_3` is unchanged under K1 and excluded under K2.

**Two populations.** Panel A: the 200 matched slots, 15 models, variation rows from one snapshot. Panel B: all 522 originals and 500 variation rows (snapshots 1 to 5, 100 rows each), 7 models.

**Reproduction check.** K0 `mv_v2` accuracies equal Experiment 07's for all 15 models on both splits (0 mismatches of 30). Scores for excluded slots are stored in `slot_scores.csv` for completeness but are not used in any comparison.

## Rank stability (criterion: Spearman at least 0.95)
| Panel and split | Models | Spearman | Kendall | Largest model shift (pp) | Order changed |
|---|---:|---:|---:|---:|---|
| Matched-100 originals | 15 | 1.0 | 1.0 | 0.0 | no |
| Matched-100 variations | 15 | 0.9991 | 0.9949 | 11.94 | yes: GPT-5.5 and Sonnet tie under old keys (79.10%) and separate under the draft keys; no strict reversal |
| Full originals | 7 | 1.0 | 1.0 | 2.01 | no |
| Full variations | 7 | 1.0 | 1.0 | 12.42 | no |

The criterion holds. K2 gives the same numbers within 0.01 pp for the rank table; per-model originals shifts can differ slightly (Sonnet full originals: 1.57 pp under K1, 1.35 pp under K2).

## Accuracy shifts (K1, comparable slots only)
For the full panel the template-cluster interval (the five variations of one original resampled together; 76 clusters on variations) is the one to read; the row bootstrap treats correlated rows as independent and is narrower.

### Matched-100 variation split, 15 models
| Model | Thinking effort | Comparable slots | Key-changed comparable slots | Old key, % | Draft key, % | Delta pp, row bootstrap [95% CI] | Fail to pass | Pass to fail |
|---|---|---:|---:|---:|---:|---|---:|---:|
| `gemini4_neon_xhigh` | xhigh | 67 | 9 | 85.07 | 97.01 | 11.94 [4.48, 20.9] | 8 | 0 |
| `fable52max` | max | 67 | 9 | 83.58 | 95.52 | 11.94 [4.48, 20.9] | 8 | 0 |
| `gemini4_argon_high` | high | 67 | 9 | 83.58 | 95.52 | 11.94 [4.48, 20.9] | 8 | 0 |
| `astra6` | max | 67 | 9 | 82.09 | 94.03 | 11.94 [4.48, 20.9] | 8 | 0 |
| `astra62` | max | 67 | 9 | 82.09 | 94.03 | 11.94 [4.48, 19.44] | 8 | 0 |
| `gemini4_carbon_high` | high | 67 | 9 | 82.09 | 94.03 | 11.94 [4.48, 20.9] | 8 | 0 |
| `opus55` | default (unset) | 67 | 9 | 82.09 | 94.03 | 11.94 [4.48, 19.4] | 8 | 0 |
| `gem38flash` | high | 67 | 9 | 80.6 | 92.54 | 11.94 [4.48, 19.4] | 8 | 0 |
| `gpt55` | high | 67 | 9 | 79.1 | 89.55 | 10.45 [4.48, 17.91] | 7 | 0 |
| `sonnet55` | default (unset) | 67 | 9 | 79.1 | 91.04 | 11.94 [4.48, 19.4] | 8 | 0 |
| `kimik3` | default (unset) | 67 | 9 | 62.69 | 73.13 | 10.45 [4.48, 17.91] | 7 | 0 |
| `deepseekv41flash` | default (unset) | 67 | 9 | 55.22 | 64.18 | 8.96 [2.99, 16.42] | 6 | 0 |
| `gpt4o` | n/a (non-reasoning) | 67 | 9 | 28.36 | 31.34 | 2.99 [0.0, 7.46] | 2 | 0 |
| `glm53` | default (unset) | 67 | 9 | 25.37 | 29.85 | 4.48 [0.0, 10.45] | 3 | 0 |
| `qwen2math7b` | n/a (non-reasoning) | 67 | 9 | 11.94 | 14.93 | 2.99 [-2.99, 8.96] | 3 | 1 |

### Matched-100 original split, 15 models
| Model | Thinking effort | Comparable slots | Key-changed comparable slots | Old key, % | Draft key, % | Delta pp, row bootstrap [95% CI] | Fail to pass | Pass to fail |
|---|---|---:|---:|---:|---:|---|---:|---:|
| `gemini4_neon_xhigh` | xhigh | 87 | 1 | 96.55 | 96.55 | 0.0 [0.0, 0.0] | 0 | 0 |
| `fable52max` | max | 87 | 1 | 95.4 | 95.4 | 0.0 [0.0, 0.0] | 0 | 0 |
| `gem38flash` | high | 87 | 1 | 94.25 | 94.25 | 0.0 [0.0, 0.0] | 0 | 0 |
| `gemini4_argon_high` | high | 87 | 1 | 94.25 | 94.25 | 0.0 [0.0, 0.0] | 0 | 0 |
| `astra6` | max | 87 | 1 | 93.1 | 93.1 | 0.0 [0.0, 0.0] | 0 | 0 |
| `astra62` | max | 87 | 1 | 93.1 | 93.1 | 0.0 [0.0, 0.0] | 0 | 0 |
| `gemini4_carbon_high` | high | 87 | 1 | 93.1 | 93.1 | 0.0 [0.0, 0.0] | 0 | 0 |
| `sonnet55` | default (unset) | 87 | 1 | 93.1 | 93.1 | 0.0 [0.0, 0.0] | 0 | 0 |
| `opus55` | default (unset) | 87 | 1 | 91.95 | 91.95 | 0.0 [0.0, 0.0] | 0 | 0 |
| `gpt55` | high | 87 | 1 | 90.8 | 90.8 | 0.0 [0.0, 0.0] | 0 | 0 |
| `kimik3` | default (unset) | 87 | 1 | 74.71 | 74.71 | 0.0 [0.0, 0.0] | 0 | 0 |
| `deepseekv41flash` | default (unset) | 87 | 1 | 67.82 | 67.82 | 0.0 [0.0, 0.0] | 0 | 0 |
| `glm53` | default (unset) | 87 | 1 | 36.78 | 36.78 | 0.0 [0.0, 0.0] | 0 | 0 |
| `gpt4o` | n/a (non-reasoning) | 87 | 1 | 28.74 | 28.74 | 0.0 [0.0, 0.0] | 0 | 0 |
| `qwen2math7b` | n/a (non-reasoning) | 87 | 1 | 20.69 | 20.69 | 0.0 [0.0, 0.0] | 0 | 0 |

### Full set, variations, 7 models
| Model | Thinking effort | Comparable slots | Key-changed comparable slots | Old key, % | Draft key, % | Delta pp, row bootstrap [95% CI] | Delta pp, template-cluster bootstrap [95% CI] | Fail to pass | Pass to fail |
|---|---|---:|---:|---:|---:|---|---|---:|---:|
| `opus55` | default (unset) | 330 | 45 | 82.42 | 94.85 | 12.42 [9.09, 16.06] | 12.42 [5.62, 20.24] (76 clusters) | 41 | 0 |
| `astra62` | max | 330 | 45 | 81.52 | 93.94 | 12.42 [9.09, 16.06] | 12.42 [5.57, 20.38] (76 clusters) | 41 | 0 |
| `astra6` | max | 330 | 45 | 81.21 | 93.64 | 12.42 [9.09, 16.06] | 12.42 [5.57, 20.12] (76 clusters) | 41 | 0 |
| `sonnet55` | default (unset) | 330 | 45 | 79.7 | 92.12 | 12.42 [8.79, 16.06] | 12.42 [5.59, 20.13] (76 clusters) | 41 | 0 |
| `gpt55` | high | 330 | 45 | 79.09 | 91.21 | 12.12 [8.79, 15.76] | 12.12 [5.3, 19.94] (76 clusters) | 40 | 0 |
| `gpt4o` | n/a (non-reasoning) | 330 | 45 | 26.36 | 30.0 | 3.64 [1.82, 5.76] | 3.64 [0.31, 7.85] (76 clusters) | 12 | 0 |
| `qwen2math7b` | n/a (non-reasoning) | 330 | 45 | 17.27 | 20.0 | 2.73 [0.91, 4.85] | 2.73 [0.0, 6.27] (76 clusters) | 10 | 1 |

### Full set, originals, 7 models
| Model | Thinking effort | Comparable slots | Key-changed comparable slots | Old key, % | Draft key, % | Delta pp, row bootstrap [95% CI] | Delta pp, template-cluster bootstrap [95% CI] | Fail to pass | Pass to fail |
|---|---|---:|---:|---:|---:|---|---|---:|---:|
| `opus55` | default (unset) | 447 | 19 | 88.37 | 90.38 | 2.01 [0.89, 3.36] | 2.01 [0.89, 3.36] (447 clusters) | 9 | 0 |
| `sonnet55` | default (unset) | 447 | 19 | 87.92 | 89.49 | 1.57 [0.45, 2.91] | 1.57 [0.45, 2.91] (447 clusters) | 8 | 1 |
| `astra62` | max | 447 | 19 | 85.23 | 87.02 | 1.79 [0.67, 3.13] | 1.79 [0.67, 3.13] (447 clusters) | 8 | 0 |
| `astra6` | max | 447 | 19 | 83.22 | 85.01 | 1.79 [0.67, 3.13] | 1.79 [0.67, 3.13] (447 clusters) | 8 | 0 |
| `gpt55` | high | 447 | 19 | 83.22 | 85.01 | 1.79 [0.67, 3.13] | 1.79 [0.67, 3.13] (447 clusters) | 8 | 0 |
| `gpt4o` | n/a (non-reasoning) | 447 | 19 | 23.04 | 23.27 | 0.22 [0.0, 0.67] | 0.22 [0.0, 0.67] (447 clusters) | 1 | 0 |
| `qwen2math7b` | n/a (non-reasoning) | 447 | 19 | 15.88 | 15.88 | 0.0 [-0.67, 0.67] | 0.0 [-0.67, 0.67] (447 clusters) | 1 | 1 |

## Paired drop on the matched pairs
Pairs where the original and its variation are both unchanged in text: 65 of 100. Old-key median drop on all 100 pairs 10.0 pp, on the retained 65 10.77 pp, on the excluded 35 11.43 pp (so the exclusion does not by itself create the decline; both key conditions use the same 65 pairs). For individual models the excluded pairs differ a lot (Qwen: 3.08 pp retained, 14.29 pp excluded), so do not extend the result to all 100 pairs or all 500 variations. Five models (`astra6`, `astra62`, `fable52max`, `gemini4_argon_high`, `gemini4_neon_xhigh`) have degenerate [0, 0] intervals because every one of their 65 paired differences is zero; that reflects the observed pairs, not proven equivalence. The across-model median has no confidence interval.
| Model | Thinking effort | Drop, old keys (pp) [95% CI] | Drop, draft keys (pp) [95% CI] |
|---|---|---|---|
| `sonnet55` | default (unset) | 13.85 [6.15, 23.08] | 3.08 [0.0, 7.69] |
| `deepseekv41flash` | default (unset) | 12.31 [3.08, 23.08] | 4.62 [-3.08, 12.31] |
| `gem38flash` | high | 12.31 [4.62, 20.0] | 1.54 [0.0, 4.62] |
| `astra6` | max | 10.77 [4.62, 18.46] | 0.0 [0.0, 0.0] |
| `astra62` | max | 10.77 [4.62, 18.46] | 0.0 [0.0, 0.0] |
| `fable52max` | max | 10.77 [4.62, 18.46] | 0.0 [0.0, 0.0] |
| `gemini4_argon_high` | high | 10.77 [4.62, 18.46] | 0.0 [0.0, 0.0] |
| `gemini4_carbon_high` | high | 10.77 [3.08, 20.0] | 0.0 [-4.62, 4.62] |
| `gemini4_neon_xhigh` | xhigh | 10.77 [4.62, 18.46] | 0.0 [0.0, 0.0] |
| `gpt55` | high | 10.77 [4.62, 18.46] | 1.54 [0.0, 4.62] |
| `kimik3` | default (unset) | 10.77 [0.0, 21.54] | 1.54 [-7.69, 10.77] |
| `opus55` | default (unset) | 7.69 [-1.54, 16.92] | -3.08 [-7.69, 0.0] |
| `glm53` | default (unset) | 4.62 [-4.62, 15.38] | 1.54 [-9.23, 10.77] |
| `qwen2math7b` | n/a (non-reasoning) | 3.08 [-4.62, 10.77] | 1.54 [-4.62, 9.23] |
| `gpt4o` | n/a (non-reasoning) | -1.54 [-10.77, 7.69] | -4.62 [-13.85, 4.62] |

## Which key do models agree with?
Counts use each key set's own changed-and-comparable items.

| Panel and key set | Items | Draft key matched by more models | Ties | Old key matched by more models | Originals matched by no model under either key |
|---|---:|---:|---:|---:|---:|
| Matched, K1 | 10 | 8 | 2 | 0 | 1 |
| Matched, K2 | 10 | 8 | 2 | 0 | 1 |
| Full, K1 | 64 | 50 | 14 | 0 | 9 |
| Full, K2 | 66 | 50 | 15 | 1 (`1947_12`) | 10 |

Under K1 the old key never wins. Under K2 it wins once: for `1947_12` one model (`sonnet55`) matches the old box and none matches the proposed key, which is evidence about model answers, not about which key is right. The matched panel is a subset of the full panel's items, so these tables must not be added together. Per-key counts: [changed_keys_model_consensus.csv](changed_keys_model_consensus.csv).

## Caveats
- **Draft keys are not verified.** Provenance is mixed: some edits come from Experiment 08's Lean findings (for example `1970_A6`, `2001_A4`), the rest from the audit branch. If any edit followed model answers, agreement with models is not independent evidence. I did not trace each of the 93 variation edits.
- **Excluded slots.** About a third of the matched variation slots changed text; the paired-drop result covers 65 of 100 pairs and is conditional on those pairs.
- **Conditional, not a bound.** The shifts are changes on comparable slots under the draft keys; they are not an upper or lower bound for the whole benchmark.
- **Grader.** `mv_v2` timeouts on hard expressions score 0, as in Experiment 07.
- **Uncertainty.** Intervals cover sampling of problems only; they do not cover uncertainty about whether the draft keys are right.

Raw tables: [model_summary.csv](model_summary.csv), [cluster_bootstrap_full.csv](cluster_bootstrap_full.csv), [slot_scores.csv](slot_scores.csv), [rank_stability.json](rank_stability.json), [consensus_by_keyset.json](consensus_by_keyset.json), [paired_drop_matched100.json](paired_drop_matched100.json).
