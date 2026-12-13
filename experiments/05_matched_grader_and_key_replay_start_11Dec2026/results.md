# Which part of the Putnam-AXIOM gap is sensitive to grading? • 12-11-2026

As of 12-11-2026. Fifteen model configurations supplied the same 100 original and first-variation slots each. We kept the November 2026 responses fixed. With our exploratory parser and the archived answer keys, the mean original-minus-variation accuracy difference was 10.20 percentage points. Substituting proposed answer keys only for byte-identical questions reduced it to 3.60 points. This comparison tests the grading of a fixed response archive. A rerun on rewritten questions would measure a different quantity.

| Scoring policy | Original correct /1,500 | First variation correct /1,500 | Difference in points [95% interval] | Change from archived [95% interval] |
|---|---:|---:|---:|---:|
| Archived scoring | 1,057 (70.47%) | 906 (60.40%) | 10.07 [5.53, 15.07] | 0 |
| Archived grader, fixed-prompt key edits | 1,059 (70.60%) | 1,008 (67.20%) | 3.40 [−0.47, 7.40] | −6.67 [−11.40, −2.53] |
| Exploratory parser, archived keys | 1,065 (71.00%) | 912 (60.80%) | 10.20 [5.13, 15.60] | +0.13 [−2.27, 2.13] |
| Exploratory parser, fixed-prompt key edits | 1,065 (71.00%) | 1,011 (67.40%) | 3.60 [−0.47, 7.73] | −6.47 [−11.20, −2.20] |

The draft grader alone narrowed the gap for 6/15 models. The panel average rose by 0.13 points, contradicting our prediction of a smaller average. The exploratory parser patch reproduced the draft's decisions on every one of the 3,000 matched slots under both archived keys and eligible key edits. This agreement applies to these outputs only.

**Pairing sensitivity.** One historical pair links a prime-powers problem to an unrelated cubic polynomial. We preserved all 100 original row identities for the primary replay. On 66 pairs with unchanged wording on both sides and aligned family IDs, archived scoring gave 740/990 against 660/990, a difference of 8.08 points [2.72, 14.24]. With the exploratory parser and eligible key changes the counts became 740/990 against 735/990, a difference of 0.51 [−0.61, 1.62]. The paired change was −7.58 [−13.74, −2.32]. The 66 are a selected subset.

**Where the 99 additional variation credits come from.** Eight of nine eligible first-variation key changes affect grades. On row 145, the polygon can itself be the square of side 46. Its squared side lengths sum to 8,464. The archived upper bound 184 is therefore impossible. Thirteen archived responses gain credit on this item. The [key-level ledger](expt_v1/results/matched_key_effects.csv) counts the effect per item. The [adjudication notes](expt_v1/ADJUDICATION.md) cover all ten eligible key edits, including the original problem and a first variation that restate an equivalent finite series. These are provisional mathematical checks by Codex.

Holding the exploratory parser fixed isolates a key effect of −6.60 points [−11.27, −2.47], with 100 new credits and one lost. In a further exploratory restriction to the 41 aligned, unchanged pairs whose variation passed the near-copy guard, the change was −8.29 points [−16.75, −1.95]. Four items account for that shift. A few influential tasks drive both estimates.

For example, Claude Opus 5.5 in Claude Code 2.1.329 at default thinking effort achieved 83/100 on originals and 73/100 on first variations. Changing the parser alone produced 87 and 76. Applying eligible key changes produced 87 and 84. The earlier draft reported 88 and 86 after also replacing 1976 A4 with A3 and applying new keys to changed questions.

**Analysis.** Intervals are percentile intervals from 10,000 paired bootstrap resamples of problem families, seed 0. The same family indices apply to all 15 configurations and scoring policies. Shared tasks induce dependence, and the model panel is fixed. Each interval describes sensitivity to sampling families. The calculation neither samples model configurations nor measures training or generation variance. The panel contains 2,762 usable final answers. The remaining 238 slots retain zero credit under the archived policy. The 2025 paper used a different response archive.

## Model comparisons

Each entry shows the number correct on originals and then on first variations, both out of 100. The last column gives the change in the original-minus-variation gap from archived scoring to the exploratory parser with eligible key edits, in percentage points. Intervals are descriptive and unadjusted for multiple comparisons.

| Model | Harness | Thinking effort | Archived | Parser only | Parser and eligible keys | Change [95% interval] |
|---|---|---|---:|---:|---:|---:|
| Claude Fable 5.2 | Claude Code | max | 88 / 74 | 89 / 77 | 89 / 85 | −10 [−16, −5] |
| GPT-6.2 Astra | Responses | max | 81 / 71 | 82 / 70 | 82 / 78 | −6 [−12, 0] |
| GPT-6 Astra | Responses | max | 82 / 71 | 83 / 71 | 83 / 79 | −7 [−13, −2] |
| GPT-5.5 | Responses | high | 80 / 69 | 80 / 69 | 80 / 76 | −7 [−13, −2] |
| GPT-4o | Responses | n/a | 27 / 24 | 27 / 25 | 27 / 27 | −3 [−7, 0] |
| Claude Sonnet 5.5 | Claude Code | default | 83 / 72 | 85 / 72 | 85 / 80 | −6 [−12, 0] |
| Claude Opus 5.5 | Claude Code | default | 83 / 73 | 87 / 76 | 87 / 84 | −7 [−13, −2] |
| Gemini 3.8 Flash | generateContent | high | 87 / 73 | 85 / 72 | 85 / 80 | −9 [−15, −3] |
| Qwen2-Math-7B-Instruct | Transformers | n/a | 19 / 12 | 19 / 12 | 19 / 14 | −2 [−6, 2] |
| Gemini 4 Neon | Antigravity | xhigh | 87 / 77 | 86 / 77 | 86 / 85 | −9 [−15, −3] |
| Gemini 4 Argon | Antigravity | high | 88 / 77 | 90 / 77 | 90 / 85 | −6 [−12, 0] |
| Gemini 4 Carbon | Antigravity | high | 86 / 77 | 87 / 77 | 87 / 85 | −7 [−14, 0] |
| GLM 5.3 | STAIR | default | 34 / 28 | 34 / 29 | 34 / 32 | −4 [−8, −1] |
| Kimi K3 | STAIR | default | 67 / 57 | 67 / 57 | 67 / 64 | −7 [−12, −2] |
| DeepSeek V4.1 Flash 1017 | STAIR | default | 65 / 51 | 64 / 51 | 64 / 57 | −7 [−13, −2] |

The STAIR gateway archives contain 127, 39 and 49 empty final outputs for GLM, Kimi and DeepSeek, respectively. Antigravity returned 9, 3 and 11 unsuccessful records for Neon, Argon and Carbon. The same excluded or empty slots receive zero in every scoring policy. This comparison holds each configuration fixed.

## Loader and grader audit

The draft branch labels every variation as number 1. Both harness versions select 500/500 rows in that file versus 100/500 on the archive. The replay restores historical variation numbers in memory, verifies family identities and asserts exactly the 100 original first-variation indices for each harness. The [item ledger](expt_v1/results/item_audit.csv) shows 93/500 changed normalized variation keys and 37/522 changed normalized original keys. Only 45 and 19 of those changes, respectively, preserve exact question bytes. Among the 100 selected pairs the counts are nine and one.

The historical variation guard flags 198/500 rows by default. Its character-similarity check alone flags 152/500. We logged a historical override to reproduce the exact archived evaluation, which contains near copies. These cases constrain any interpretation about reasoning on unfamiliar problems. [Selection check](expt_v1/results/alignment.json)

| Controlled check | Archived | Draft | Exploratory patch |
|---|---:|---:|---:|
| Exact archived keys rejected | 10/500 | 0/500 | 0/500 |
| Literal suffix +1 accepted | 10/500 | 0/500 | 0/500 |
| Additional targeted examples failed | 7/12 | 6/12 | 0/12 |

The suffix probe measures parser behavior. Some keys are tuples or equations. The additional examples were selected after seeing draft behavior. For example, the draft accepts `2=3` against `3` and a malformed `1+` against `1`. The [experimental patch](expt_v1/parser.patch) limits assignment stripping and requires complete expression parsing. It still lacks a task-specific rule for distinguishing tuple brackets from interval endpoints. [Control outcomes](expt_v1/results/parser_checks.json)

## Reproducibility

We independently reproduced all 8,754 recorded grades, including 8,516 eligible answers and 238 zero-credit slots. Seven configurations supplied 1,022 slots each. Eight others supplied 200 each. Two unsuccessful archived Opus attempts had successful retries and were counted once per task. The recorded original and first-variation totals for all nine configurations in the earlier draft agreed with the replay on the original 100 identifiers under each of its three comparable policies. The controls found no discrepancy between the vendored Experiment 02 grader and the corresponding harness source at either revision.

[Per-item decisions](expt_v1/results/scores.csv) · [Exploratory parser decisions](expt_v1/results/parser_scores.csv) · [Paired statistics](expt_v1/results/paired.json) · [Models, harnesses, thinking effort, versions and input hashes](expt_v1/results/manifest.json)

The fields `frozen` and `candidate` use archived keys. The suffix `_fixed_prompt` substitutes the draft key only when the prompt text is byte-identical. The suffix `_draft` applies every draft key even to changed questions solely to reconstruct the earlier draft's sensitivity calculation. Scores from changed questions cannot establish performance on those rewritten questions.
