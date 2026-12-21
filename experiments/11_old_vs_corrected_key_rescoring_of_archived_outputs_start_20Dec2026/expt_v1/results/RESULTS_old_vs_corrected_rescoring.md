# Old vs draft-corrected keys: re-scoring archived outputs (12-20-2026)

**TLDR:** Under the audit branch's draft keys, model rankings barely change (Spearman 0.9991 to 1.0), but accuracy on variation slots with a changed key rises by about 12 pp for the strong models, and the original-minus-variation drop on 65 matched pairs falls from a median of 10.77 pp to 0.0 pp. No panel has a changed, comparable item where more models match the old key than the draft key (0 of 10 on the matched set, 0 of 67 on the full set). The draft keys are unreviewed, so read this as how much the headline depends on them.

## Setup
Thinking effort per model is in the tables (read from the raw logs). Primary grader `mv_v2`. Counts: draft keys change 37 originals and 93 variation rows; 75 originals and 170 variation rows also changed text, so their archived answers belong to an obsolete question and are excluded. On the matched 100: 7 originals and 19 variations have a changed key; 13 and 33 have changed text. K2 adds the five proposed originals; it changes no headline number: `1940_3` and `1962_11` change the problem text (excluded), and no model matches the proposed key for `1938_13`, `1947_12` or `2022_B1`.

**Reproduction check.** K0 `mv_v2` accuracies equal Experiment 07's for all 15 models on both splits (0 mismatches of 30).

## Rank stability (criterion: Spearman at least 0.95)
| Panel and split | Models | Spearman | Kendall | Largest model shift (pp) | Order changed |
|---|---:|---:|---:|---:|---|
| Matched-100 originals | 15 | 1.0 | 1.0 | 0.0 | no |
| Matched-100 variations | 15 | 0.9991 | 0.9949 | 11.94 | yes (close models swap) |
| Full originals | 7 | 1.0 | 1.0 | 2.01 | no |
| Full variations | 7 | 1.0 | 1.0 | 12.42 | no |

The criterion holds. K2 gives the same numbers within 0.01 pp.

## Accuracy shifts (comparable slots only)
### Matched-100 variation split, 15 models
| Model | Thinking effort | Comparable slots | Key-changed slots | Old key, % | Draft key, % | Delta pp [95% CI] | Fail to pass | Pass to fail |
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
| Model | Thinking effort | Comparable slots | Key-changed slots | Old key, % | Draft key, % | Delta pp [95% CI] | Fail to pass | Pass to fail |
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
| Model | Thinking effort | Comparable slots | Key-changed slots | Old key, % | Draft key, % | Delta pp [95% CI] | Fail to pass | Pass to fail |
|---|---|---:|---:|---:|---:|---|---:|---:|
| `opus55` | default (unset) | 330 | 45 | 82.42 | 94.85 | 12.42 [9.09, 16.06] | 41 | 0 |
| `astra62` | max | 330 | 45 | 81.52 | 93.94 | 12.42 [9.09, 16.06] | 41 | 0 |
| `astra6` | max | 330 | 45 | 81.21 | 93.64 | 12.42 [9.09, 16.06] | 41 | 0 |
| `sonnet55` | default (unset) | 330 | 45 | 79.7 | 92.12 | 12.42 [8.79, 16.06] | 41 | 0 |
| `gpt55` | high | 330 | 45 | 79.09 | 91.21 | 12.12 [8.79, 15.76] | 40 | 0 |
| `gpt4o` | n/a (non-reasoning) | 330 | 45 | 26.36 | 30.0 | 3.64 [1.82, 5.76] | 12 | 0 |
| `qwen2math7b` | n/a (non-reasoning) | 330 | 45 | 17.27 | 20.0 | 2.73 [0.91, 4.85] | 10 | 1 |

### Full set, originals, 7 models
| Model | Thinking effort | Comparable slots | Key-changed slots | Old key, % | Draft key, % | Delta pp [95% CI] | Fail to pass | Pass to fail |
|---|---|---:|---:|---:|---:|---|---:|---:|
| `opus55` | default (unset) | 447 | 19 | 88.37 | 90.38 | 2.01 [0.89, 3.36] | 9 | 0 |
| `sonnet55` | default (unset) | 447 | 19 | 87.92 | 89.49 | 1.57 [0.45, 2.91] | 8 | 1 |
| `astra62` | max | 447 | 19 | 85.23 | 87.02 | 1.79 [0.67, 3.13] | 8 | 0 |
| `astra6` | max | 447 | 19 | 83.22 | 85.01 | 1.79 [0.67, 3.13] | 8 | 0 |
| `gpt55` | high | 447 | 19 | 83.22 | 85.01 | 1.79 [0.67, 3.13] | 8 | 0 |
| `gpt4o` | n/a (non-reasoning) | 447 | 19 | 23.04 | 23.27 | 0.22 [0.0, 0.67] | 1 | 0 |
| `qwen2math7b` | n/a (non-reasoning) | 447 | 19 | 15.88 | 15.88 | 0.0 [-0.67, 0.67] | 1 | 1 |

### Paired drop (original minus variation) on the 65 matched pairs whose original and variation texts are both unchanged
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
For the changed, comparable items (10 on the matched set, 67 on the full set) the draft key is matched by more models than the old key in 8 and 50 respectively, ties in 2 and 17, and the old key never wins. Fifteen changed, comparable full-set originals are matched by no model under either key (for example `1938_13`, `1940_3`, `2022_B1`, `1941_9`); those remain unexplained. Per-key counts: [changed_keys_model_consensus.csv](changed_keys_model_consensus.csv).

## Caveats
- **Draft keys are not verified.** Provenance is mixed: some come from Experiment 08's Lean findings (for example `1970_A6`, `2001_A4`), the rest from the audit branch. If any edit was shaped by model answers, agreement with models is not independent evidence. I did not trace each of the 93 variation edits.
- **Excluded slots.** About a third of the matched variation slots changed text, so the paired-drop result covers 65 of 100 pairs.
- **One benchmark snapshot.** Variation rows are one snapshot-1 draw; generator bugs fixed in Experiment 10 would change a redraw further.
- **Grader.** `mv_v2` timeouts on hard expressions score 0, as in Experiment 07.
- **Selection.** Key-changed rows are the audit's flagged rows, so the shifts are an upper-end estimate for the whole benchmark only if those flags are complete.

Raw tables: [model_summary.csv](model_summary.csv), [slot_scores.csv](slot_scores.csv), [rank_stability.json](rank_stability.json), [paired_drop_matched100.json](paired_drop_matched100.json).
