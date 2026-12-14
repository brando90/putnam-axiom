# Experiment 07 Results: `lm-evaluation-harness` Rylan Schaeffer & Brando Miranda `math_verify` and Reasoning Replay

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/07_lm_harness_rylan_math_verify_and_reasoning_replay_start_12Dec2026/expt_v1/results/RESULTS_rylan_lm_harness_replay.md>

**Companion dated Google Doc:** <https://docs.google.com/document/d/122LXs1VnnY7K9ytWIyKrH7npFsNH3MmnAwn_q5LkEx4/edit>

**Date:** 12-14-2026 (Post-Mega-QA reconciled)

**Scope:** Pure-CPU (`$0` API spend) verification of `src/lm_evaluation_harness/tasks/putnam_axiom/` `v2.0` (Rylan Schaeffer & Brando Miranda's `math_verify` and reasoning fixes `#3210`, `#3259`, `max_gen_toks: 2048`, `db75c5f2`, `NormalizationConfig(units=False)` preserving `1947_11` `a+b+c+d`, plus official upstream normalizer/equivalence fixes `#4034`, `#4037`, `#4039`) on the canonical released `main` benchmark keys (`data/Putnam_AXIOM_Original_v3.json`, `N=522`; `data/Putnam-AXIOM_Variations_v4/test.json`, `N=500`, with explicit logged `variation_guard` historical override in `guard.txt`) and all `15` archived frontier/open models (`3,000` matched-100 model×task slots from Experiments 02 and 03).

## 1. Gold Self-Check (`N=522` Originals, `N=500` Variations v4)

| Split | `N` | Pre-fix unboxed `math_verify` (`#3210` bug) | Empty parses (`#3210` bug) | Post-fix boxed `math_verify` (`#3210`/`#3259`) | Historical `exact_match` v1 (Minerva) | Updated `exact_match` v2 (`#4034`/`#4037`/`#4039`) |
|---|---:|---:|---:|---:|---:|---:|
| `Putnam_AXIOM_Original_v3.json` | 522 | 378 / 522 (72.41%) | 144 | **522 / 522 (100.00%)** | 499 / 522 (95.59%) | **522 / 522 (100.00%)** |
| `Putnam-AXIOM_Variations_v4/test.json` | 500 | 330 / 500 (66.00%) | 170 | **500 / 500 (100.00%)** | 490 / 500 (98.00%) | **500 / 500 (100.00%)** |

Preserving `\boxed{...}` on reference answers eliminates `144/522` (`27.59%`) and `170/500` (`34.00%`) silent empty-parse failures in `math_verify 0.9.0`. Upstream normalizer/equivalence fixes (`#4034` string-identity fast-path plus `#4037`/`#4039` normalizer fixes) eliminate the remaining `23/522` and `10/500` gold self-check failures under `exact_match`.

## 2. 256-Token Truncation and Unboxed Bare-Number False-Positive Audit (`3,000` Archived Slots)

- **Eligible archived responses:** `2,762 / 3,000` slots (`238` incomplete/error slots retained as `0` in the full denominator).
- **Historical exact-match verification:** `0 / 3,000` disagreements between replayed `em_v1` and archived `strict` scores from Experiments 02 and 03.
- **256-token truncation risk (`#3210#issuecomment-3193885294`):** `1,082 / 2,762` (`39.17%`) eligible responses exceed `256` whitespace words and `2,026 / 2,762` (`73.35%`) exceed `1,024` characters, showing that omitting `max_gen_toks` (which defaults to `DEFAULT_MAX_GEN_TOKS = 256` in `lm-evaluation-harness`) truncates a substantial share of reasoning solutions. Setting `max_gen_toks: 2048` raises the generation budget `8x` (matching the 4,096-context budget in `#3210#issuecomment-3193885294`) to mitigate 256-token default truncation (without claiming 2,048 tokens eliminates all possible reasoning truncation).
- **Unboxed bare-number false-positive guard (`db75c5f2`):** `41 / 2,762` eligible responses omit both `\boxed{...}`/`\fbox{...}` and an explicit `Final Answer:` template.
  - Unguarded `math_verify` (`require_boxed=False`): **`2 / 41` (`4.88%`) false positives** (both on `Qwen/Qwen2-Math-7B-Instruct`, inflating its Original score from `19.0%` to `21.0%` and its Orig−Var drop from `7.0 pp`, `p = 0.0654` to `9.0 pp`, `p = 0.0117`).
  - Boxed-required `math_verify` (`require_boxed=True`): **`0 / 41` (`0.00%`) false positives**.
- **Scope note on `<think>` and `\fbox`:** `0 / 2,762` archived API/CLI responses in Experiments 02–03 contain literal `<think>` tags or `\fbox{...}` commands (wrappers strip reasoning traces before returning final text); those paths are verified deterministically in `tests/test_lm_harness_rylan_reasoning_fix.py`.

## 3. 15-Model Archived Matched-100 Replay (`100` Originals vs. `100` Snapshot-1 Variations per Model)

All percentages use the full denominator (`N = 100` Original, `N = 100` Variation; failures/missing slots count as `0`). Paired Orig−Var drops report 10,000-draw paired bootstrap 95% confidence intervals (seed `20261214`, common random draws across models and graders) and exact two-sided McNemar sign-test `p`-values.

| Model | Thinking effort | Eligible (`n/200`) | `em_v1` Orig / Var (%) | `em_v1` Drop pp [95% CI] | `em_v2` Orig / Var (%) | `em_v2` Drop pp [95% CI] | `mv_v2` Orig / Var (%) | `mv_v2` Drop pp [95% CI] | `mv_v2` McNemar `p` |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `claude-fable-5-2` | `max` | 200 | 88.0 / 74.0 | 14.0 [8.0, 21.0] | 92.0 / 79.0 | 13.0 [7.0, 20.0] | 92.0 / 80.0 | 12.0 [6.0, 19.0] | 0.000488 |
| `gemini-4-argon-high` | `high` | 197 | 88.0 / 77.0 | 11.0 [5.0, 18.0] | 91.0 / 79.0 | 12.0 [5.0, 19.0] | 91.0 / 80.0 | 11.0 [5.0, 17.0] | 0.000977 |
| `gemini-4-carbon-high` | `high` | 189 | 86.0 / 77.0 | 9.0 [2.0, 16.0] | 89.0 / 78.0 | 11.0 [3.0, 19.0] | 90.0 / 78.0 | 12.0 [5.0, 19.0] | 0.001831 |
| `gemini-3.8-flash` | `high` | 200 | 87.0 / 73.0 | 14.0 [8.0, 21.0] | 87.0 / 74.0 | 13.0 [6.0, 20.0] | 88.0 / 76.0 | 12.0 [6.0, 19.0] | 0.000488 |
| `gemini-4-neon-xhigh` | `xhigh` | 191 | 87.0 / 77.0 | 10.0 [3.0, 18.0] | 88.0 / 78.0 | 10.0 [2.0, 18.0] | 88.0 / 79.0 | 9.0 [1.0, 17.0] | 0.049042 |
| `claude-opus-5-5` | `default (unset)` | 200 | 83.0 / 73.0 | 10.0 [4.0, 17.0] | 88.0 / 77.0 | 11.0 [4.0, 18.0] | 87.0 / 78.0 | 9.0 [2.0, 17.0] | 0.035156 |
| `claude-sonnet-5-5` | `default (unset)` | 200 | 83.0 / 72.0 | 11.0 [3.0, 19.0] | 88.0 / 74.0 | 14.0 [7.0, 22.0] | 86.0 / 73.0 | 13.0 [5.0, 21.0] | 0.004425 |
| `gpt-6-astra` | `max` | 200 | 82.0 / 71.0 | 11.0 [5.0, 18.0] | 84.0 / 72.0 | 12.0 [6.0, 19.0] | 84.0 / 74.0 | 10.0 [4.0, 17.0] | 0.006348 |
| `gpt-6.2-astra` | `max` | 200 | 81.0 / 71.0 | 10.0 [5.0, 16.0] | 83.0 / 71.0 | 12.0 [5.0, 19.0] | 84.0 / 73.0 | 11.0 [5.0, 18.0] | 0.003418 |
| `gpt-5.5` | `high` | 200 | 80.0 / 69.0 | 11.0 [5.0, 18.0] | 81.0 / 70.0 | 11.0 [4.0, 18.0] | 81.0 / 72.0 | 9.0 [2.0, 16.0] | 0.035156 |
| `Kimi K3` | `default (unset)` | 161 | 67.0 / 57.0 | 10.0 [2.0, 18.0] | 68.0 / 58.0 | 10.0 [2.0, 19.0] | 67.0 / 58.0 | 9.0 [1.0, 18.0] | 0.078354 |
| `DeepSeek V4.1 Flash 1017` | `default (unset)` | 151 | 65.0 / 51.0 | 14.0 [6.0, 22.0] | 65.0 / 52.0 | 13.0 [6.0, 21.0] | 62.0 / 50.0 | 12.0 [4.0, 20.0] | 0.007538 |
| `GLM 5.3` | `default (unset)` | 73 | 34.0 / 28.0 | 6.0 [-1.0, 14.0] | 34.0 / 29.0 | 5.0 [-2.0, 12.0] | 32.0 / 28.0 | 4.0 [-3.0, 11.0] | 0.423950 |
| `gpt-4o` | `n/a (non-reasoning)` | 200 | 27.0 / 24.0 | 3.0 [-5.0, 11.0] | 27.0 / 25.0 | 2.0 [-6.0, 10.0] | 27.0 / 26.0 | 1.0 [-8.0, 9.0] | 1.000000 |
| `Qwen/Qwen2-Math-7B-Instruct` | `n/a (non-reasoning)` | 200 | 19.0 / 12.0 | 7.0 [1.0, 13.0] | 19.0 / 12.0 | 7.0 [1.0, 13.0] | 19.0 / 12.0 | 7.0 [1.0, 13.0] | 0.065430 |

## 4. Cross-Model Rank Stability (Perlitz et al., `arXiv:2404.02112`)

Per Perlitz et al. (*"Do These Decisions Matter? Analyzing the Impact of Design Choices on LLM Evaluation"*, `arXiv:2404.02112`), we test whether grader upgrades shift absolute scores more than model rankings across the 15-model panel:

| Grader comparison | Metric | Spearman $\rho$ (`p`) | Kendall $\tau$ (`p`) | Pearson $r$ (`p`) | Mean signed shift (pp) | Mean abs shift (pp) | Max abs shift (pp) |
|---|---|---:|---:|---:|---:|---:|---:|
| `em_v1` vs `em_v2` | Original (%) | 0.9578 (`2.07e-08`) | 0.9020 (`4.43e-06`) | 0.9983 (`2.10e-17`) | +1.80 | 1.80 | 5.0 |
| `em_v1` vs `em_v2` | Variation (%) | 0.9766 (`4.66e-10`) | 0.9307 (`2.59e-06`) | 0.9984 (`1.24e-17`) | +1.47 | 1.47 | 5.0 |
| `em_v1` vs `em_v2` | Orig−Var Drop (pp) | 0.8791 (`1.59e-05`) | 0.7895 (`1.70e-04`) | 0.9210 (`1.11e-06`) | +0.33 | 1.00 | 3.0 |
| `em_v1` vs `mv_v2` | Original (%) | 0.9865 (`1.31e-11`) | 0.9464 (`1.37e-06`) | 0.9978 (`1.01e-16`) | +1.40 | 2.07 | 4.0 |
| `em_v1` vs `mv_v2` | Variation (%) | 0.9649 (`6.33e-09`) | 0.9010 (`5.34e-06`) | 0.9976 (`1.84e-16`) | +2.07 | 2.20 | 6.0 |
| `em_v1` vs `mv_v2` | Orig−Var Drop (pp) | 0.7330 (`1.88e-03`) | 0.6484 (`2.19e-03`) | 0.8766 (`1.80e-05`) | -0.67 | 1.47 | 3.0 |
| `em_v2` vs `mv_v2` | Original (%) | 0.9785 (`2.74e-10`) | 0.9366 (`1.72e-06`) | 0.9990 (`7.75e-19`) | -0.40 | 0.80 | 3.0 |
| `em_v2` vs `mv_v2` | Variation (%) | 0.9874 (`8.42e-12`) | 0.9608 (`1.03e-06`) | 0.9987 (`2.98e-18`) | +0.60 | 1.13 | 2.0 |

**Conclusion:** Upgrading to Rylan Schaeffer & Brando Miranda's `math_verify` (`mv_v2`) and official upstream normalizer fixes (`em_v2`) eliminates `100%` of gold self-check failures (`522/522` Originals, `500/500` Variations v4) and eliminates unboxed bare-number false positives (`0/41` vs `2/41`), while keeping cross-model Original and Variation accuracy rankings highly correlated (`em_v1` vs `mv_v2`: $\rho = 0.9865$ Orig, $\rho = 0.9649$ Var, $r \ge 0.9976$; Orig−Var Drop $\rho = 0.7330$–$0.9227$). All `15/15` models show positive Original-minus-Variation drop point estimates (`+1.0` to `+13.0 pp` under `mv_v2`), with `11/15` statistically significant at $\alpha = 0.05$ under exact two-sided McNemar (`4/15` non-significant, and `2/15` with 95% CIs spanning negative drops: `GLM 5.3 [-3.0, 11.0]` and `gpt-4o [-8.0, 9.0]`).
