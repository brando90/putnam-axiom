# Experiment 07 Results Ledger: `lm-evaluation-harness` Rylan `math_verify` and Reasoning Replay

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/07_lm_harness_rylan_math_verify_and_reasoning_replay_start_12Dec2026/results.md>

- **Started:** 12-14-2026 11:26 PST
- **Last updated:** 12-14-2026 12:20 PST
- **State:** `COMPLETE` (pure CPU, `$0` API spend, `0/3,000` historical `em_v1` disagreements; Round-1 Mega QA findings fixed and re-verified)
- **Authoritative report:** [`expt_v1/results/RESULTS_rylan_lm_harness_replay.md`](expt_v1/results/RESULTS_rylan_lm_harness_replay.md)
- **Companion dated Google Doc:** [Putnam-AXIOM Exp 07 (12-14-2026)](https://docs.google.com/document/d/1jc4fw29N-jw9xtSmCgo6swMzK2IF4wFONF5KlcDltXU/edit)
- **Raw artifacts:** [`gold_self_check.json`](expt_v1/results/gold_self_check.json), [`reasoning_truncation_and_fp_audit.json`](expt_v1/results/reasoning_truncation_and_fp_audit.json), [`model_panel_replay.csv`](expt_v1/results/model_panel_replay.csv), [`model_panel_summary.json`](expt_v1/results/model_panel_summary.json), [`guard.txt`](expt_v1/results/guard.txt)

## Summary of verified measurements

1. **Gold self-check:** `math_verify` rises from `378/522` (`72.41%`, `144` empty parses) to **`522/522` (`100.00%`)** on `Putnam_AXIOM_Original_v3.json` and from `330/500` (`66.00%`, `170` empty parses) to **`500/500` (`100.00%`)** on `Putnam-AXIOM_Variations_v4/test.json`. Updated `exact_match` (`em_v2`) rises from `499/522` (`95.59%`) and `490/500` (`98.00%`) to **`522/522` (`100.00%`)** and **`500/500` (`100.00%`)**.
2. **Truncation & false-positive audit (`2,762/3,000` eligible slots):** `1,082/2,762` (`39.17%`) responses exceed `256` whitespace words (`2,026/2,762` exceed `1,024` chars), showing the `256`-token harness default (`DEFAULT_MAX_GEN_TOKS = 256`) truncates a substantial share of solutions; `max_gen_toks: 2048` raises the generation budget `8x` (fitting inside 4,096-context models) to mitigate 256-token truncation. On the `41` unboxed eligible responses, unguarded `math_verify` produces `2/41` (`4.88%`) false positives (`Qwen/Qwen2-Math-7B-Instruct`), whereas boxed-required `mv_v2` produces **`0/41` (`0.00%`)**.
3. **Rank stability across `15` models (Perlitz et al., `arXiv:2404.02112`):** `em_v1` vs `mv_v2` Original Spearman $\rho = 0.9811$ ($p = 1.16 \times 10^{-10}$), Kendall $\tau = 0.9412$, Pearson $r = 0.9980$; Variation $\rho = 0.9649$, $\tau = 0.9010$, $r = 0.9976$ (Orig−Var Drop $\rho = 0.6972$). All `15/15` drop point estimates are positive (`+1.0` to `+12.0 pp`), with `9/15` significant at $\alpha = 0.05$ under exact two-sided McNemar.

## Matched-100 Panel (`N=100` Originals, `N=100` Variations per model)

| Model | Thinking effort | Eligible (`n/200`) | `em_v1` Orig / Var (%) | `em_v2` Orig / Var (%) | `mv_v2` Orig / Var (%) | `mv_v2` Drop pp [95% CI] |
|---|---|---:|---:|---:|---:|---:|
| `claude-fable-5-2` | `max` | 200 | 88.0 / 74.0 | 91.0 / 79.0 | 91.0 / 80.0 | 11.0 [5.0, 17.0] |
| `gemini-4-argon-high` | `high` | 197 | 88.0 / 77.0 | 90.0 / 79.0 | 90.0 / 80.0 | 10.0 [5.0, 16.0] |
| `gemini-4-carbon-high` | `high` | 189 | 86.0 / 77.0 | 89.0 / 78.0 | 90.0 / 78.0 | 12.0 [5.0, 19.0] |
| `gemini-3.8-flash` | `high` | 200 | 87.0 / 73.0 | 87.0 / 74.0 | 88.0 / 76.0 | 12.0 [6.0, 19.0] |
| `gemini-4-neon-xhigh` | `xhigh` | 191 | 87.0 / 77.0 | 88.0 / 78.0 | 88.0 / 79.0 | 9.0 [1.0, 17.0] |
| `claude-opus-5-5` | `default (unset)` | 200 | 83.0 / 73.0 | 87.0 / 77.0 | 86.0 / 78.0 | 8.0 [1.0, 15.0] |
| `claude-sonnet-5-5` | `default (unset)` | 200 | 83.0 / 72.0 | 87.0 / 74.0 | 85.0 / 73.0 | 12.0 [4.0, 20.0] |
| `gpt-6-astra` | `max` | 200 | 82.0 / 71.0 | 83.0 / 72.0 | 83.0 / 74.0 | 9.0 [3.0, 16.0] |
| `gpt-6.2-astra` | `max` | 200 | 81.0 / 71.0 | 82.0 / 71.0 | 83.0 / 73.0 | 10.0 [4.0, 17.0] |
| `gpt-5.5` | `high` | 200 | 80.0 / 69.0 | 81.0 / 70.0 | 80.0 / 72.0 | 8.0 [1.0, 15.0] |
| `Kimi K3` | `default (unset)` | 161 | 67.0 / 57.0 | 67.0 / 58.0 | 66.0 / 58.0 | 8.0 [0.0, 17.0] |
| `DeepSeek V4.1 Flash 1017` | `default (unset)` | 151 | 65.0 / 51.0 | 66.0 / 52.0 | 62.0 / 50.0 | 12.0 [4.0, 20.0] |
| `GLM 5.3` | `default (unset)` | 73 | 34.0 / 28.0 | 34.0 / 29.0 | 32.0 / 28.0 | 4.0 [-3.0, 11.0] |
| `gpt-4o` | `n/a (non-reasoning)` | 200 | 27.0 / 24.0 | 27.0 / 25.0 | 27.0 / 26.0 | 1.0 [-8.0, 9.0] |
| `Qwen/Qwen2-Math-7B-Instruct` | `n/a (non-reasoning)` | 200 | 19.0 / 12.0 | 19.0 / 12.0 | 19.0 / 12.0 | 7.0 [1.0, 13.0] |

**TLDR-end:** [putnam-axiom: expt07 lm-evaluation-harness Rylan math_verify + reasoning replay complete on main]
