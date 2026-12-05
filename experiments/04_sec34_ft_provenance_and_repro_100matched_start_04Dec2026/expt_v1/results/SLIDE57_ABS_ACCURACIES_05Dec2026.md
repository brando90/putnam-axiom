# Absolute accuracies for slide 57 speaker notes

Written 2026-12-05, 2:25 PM PT from files already on disk (no new runs). Accuracies are percent exact match. 95% CIs are a two-level bootstrap that resamples problems and eval seeds (10,000 draws, seed 0), the same method as A14 / A12 gains. O = originals, V = variations (preregistered all-items reading). Evaluation is always the 100 matched originals and their variations — not the full 522.

| model | training template (A12 eric_train; 5 seeds; variation set 1) | training template, no prefix (A12 train_noprefix; 5 seeds; set 1) | Eric's 0-shot P (A12; 5 seeds; set 1) | Eric's 0-shot P (A10; 3 seeds; 5 variation sets) | 4-shot harness Hpost (A10; 3 seeds; set 1) |
|---|---|---|---|---|---|
| base 7B | O 14.8 [9.4, 21.0]  /  V 13.8 [8.6, 19.6]  (n_O=100, n_V=100, 5 seeds) | O 5.2 [2.0, 9.0]  /  V 4.6 [1.6, 8.4]  (n_O=100, n_V=100, 5 seeds) | O 13.0 [7.8, 18.8]  /  V 11.0 [6.6, 16.2]  (n_O=100, n_V=100, 5 seeds) | O 14.7 [8.7, 21.3]  /  V 13.3 [8.8, 18.5]  (n_O=100, n_V=100, 3 seeds) | O 17.7 [10.7, 25.0]  /  V 15.7 [9.0, 23.0]  (n_O=100, n_V=100, 3 seeds) |
| 7B L | O 54.4 [46.2, 62.6]  /  V 11.0 [6.6, 16.0]  (n_O=100, n_V=100, 5 seeds) | O 9.6 [5.4, 14.4]  /  V 6.2 [2.4, 11.0]  (n_O=100, n_V=100, 5 seeds) | O 13.8 [8.6, 19.6]  /  V 10.8 [5.8, 16.4]  (n_O=100, n_V=100, 5 seeds) | O 11.3 [6.0, 17.7]  /  V 12.5 [8.1, 17.6]  (n_O=100, n_V=100, 3 seeds) | O 8.0 [4.0, 13.0]  /  V 11.3 [6.0, 17.3]  (n_O=100, n_V=100, 3 seeds) |
| base 14B | O 13.6 [8.4, 19.2]  /  V 12.2 [7.0, 18.0]  (n_O=100, n_V=100, 5 seeds) | O 10.8 [5.8, 16.6]  /  V 8.0 [3.8, 12.8]  (n_O=100, n_V=100, 5 seeds) | O 10.0 [5.4, 15.4]  /  V 9.8 [5.8, 14.4]  (n_O=100, n_V=100, 5 seeds) | O 9.3 [4.3, 15.0]  /  V 8.7 [4.9, 13.1]  (n_O=100, n_V=100, 3 seeds) | O 23.7 [16.7, 31.3]  /  V 21.0 [13.7, 28.7]  (n_O=100, n_V=100, 3 seeds) |
| 14B L | O 57.4 [49.4, 65.4]  /  V 11.0 [6.4, 16.2]  (n_O=100, n_V=100, 5 seeds) | O 13.4 [8.6, 18.8]  /  V 9.4 [5.0, 14.4]  (n_O=100, n_V=100, 5 seeds) | O 23.4 [16.6, 30.4]  /  V 11.0 [6.4, 16.2]  (n_O=100, n_V=100, 5 seeds) | O 25.0 [18.0, 32.7]  /  V 9.3 [5.9, 13.2]  (n_O=100, n_V=100, 3 seeds) | O 13.7 [8.0, 20.3]  /  V 11.7 [6.3, 17.7]  (n_O=100, n_V=100, 3 seeds) |
| ck800 | O 75.4 [68.0, 82.2]  /  V 11.8 [6.4, 17.8]  (n_O=100, n_V=100, 5 seeds) | O 11.0 [6.2, 16.4]  /  V 7.6 [3.8, 12.4]  (n_O=100, n_V=100, 5 seeds) | O 14.8 [9.4, 20.8]  /  V 8.0 [4.0, 12.8]  (n_O=100, n_V=100, 5 seeds) | O 14.3 [8.7, 20.3]  /  V 8.8 [5.6, 12.4]  (n_O=100, n_V=100, 3 seeds) | O 12.3 [6.3, 19.3]  /  V 9.0 [3.0, 15.3]  (n_O=100, n_V=100, 3 seeds) |

A12 P and A10 P differ in seeds (5 vs 3) and in how many variation sets are averaged (set 1 vs sets 1–5). They are not interchangeable; both are shown. For A10 P, n_V=100 means 100 problems with the five variation sets averaged per problem (500 scored items per seed). For A12 and Hpost, n_V=100 is variation set 1 only. A10 P used the `-rs` clean rescores for base 7B and 7B L. Hpre is omitted because it is output-identical to Hpost (A10 R4, difference 0.0).

## What the L-run models were trained on

The L runs (7B L = `runs/train_LC`, 14B L = `runs/train_LC_14B`) were fine-tuned on **all 522 original problems** in `Putnam_AXIOM_Original_v3.json` (`historical_train_on_all_522: true`; `holdout.train_n=522`). All 100 matched evaluation originals are inside that 522 (`matched_ids_found_in_train: 100`). They were not trained only on the 100-item eval slice. Loss is full-text (instruction + problem + solution; pad labels −100). The stop rule, applied to the epoch-mean train loss, is: stop at the end of epoch e if (a) that mean is ≤ 0.03, or (b) the relative improvement is < 1% for 2 consecutive epochs; cap 50 epochs. 7B L stopped at **epoch 49** (relative improvement < 1% for 2 consecutive epochs; step 3250). 14B L stopped at **epoch 23** (epoch-mean loss 0.0290 ≤ 0.03; step 1518). Checkpoints were not chosen by test score. Source: each run's `resolved_config.json` and `stop_decision.json`.

## Meaning of L vs M

**L (LC) is full-text loss**: next-token loss on the instruction, the problem, and the solution. **M (MC) is prompt-masked loss**: tokens before the solution marker are set to −100, so loss is only on the solution. Both are LoRA fine-tunes of the same 7B base, on the same 522 originals, with the same stop rule; 7B M stopped at epoch 34 (loss 0.0261 ≤ 0.03). The slide table uses the L runs (and ck800). Source: `resolved_config.json` (`loss: full_text` vs `prompt_masked`) and PREREG_AMENDMENT_03.

## Exact model names

Base 7B, 7B L, and 7B M: `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B`. Base 14B, 14B L, and ck800: `deepseek-ai/DeepSeek-R1-Distill-Qwen-14B`. ck800 is Eric's recovered LoRA adapter at `checkpoint-800`, loaded on the 14B base (48 layers, q_proj width 5120). Source: each adapter's `adapter_config.json` `base_model_name_or_path`.

## File sources

- A12 cells: `expt_v1/results/a12_eval/A12-{base7B,L7,base14B,L14,ck800}-{eric_train,train_noprefix,p_raw}_seed{0-4}.jsonl`
- A10 P: `expt_v1/results/a10/{base7B-rs,L-conv-rs,base14B,L14-conv,ck800}__P.jsonl.gz`
- A10 Hpost: `expt_v1/results/a10/{base7B,L-conv,base14B,L14-conv,ck800}__Hpost.jsonl.gz`
- Script: this file was produced by `abs_acc.py` (committed beside the table).
## Paired deltas (fine-tuned minus matched base)

Added 2026-12-05, 2:30 PM PT from the same on-disk files (no new runs). Each cell is `base % → FT % (Δ pts [95% CI])`. The CI is a two-level paired bootstrap: problems are resampled together across the two models, eval seeds are resampled independently per model (10,000 draws, seed 0). This is the same method as A12 / A14. A10 Hpost and A10 P have 3 eval seeds, so the seed half of those intervals is coarser than the 5-seed A12 columns. A10 P averages five variation sets per problem; A12 and Hpost use variation set 1 only.

| pair | training template (A12 eric_train; 5 seeds; set 1) | training template, no prefix (A12; 5 seeds; set 1) | Eric's 0-shot P (A12; 5 seeds; set 1) | Eric's 0-shot P (A10; 3 seeds; 5 sets) | 4-shot harness Hpost (A10; 3 seeds; set 1) |
|---|---|---|---|---|---|
| 7B L vs base 7B | O 14.8% → 54.4% (Δ +39.6 pts [+31.6, +47.8]);  V 13.8% → 11.0% (Δ -2.8 pts [-8.4, +2.4]) | O 5.2% → 9.6% (Δ +4.4 pts [-0.6, +9.6]);  V 4.6% → 6.2% (Δ +1.6 pts [-3.0, +6.4]) | O 13.0% → 13.8% (Δ +0.8 pts [-5.4, +7.2]);  V 11.0% → 10.8% (Δ -0.2 pts [-5.4, +5.0]) | O 14.7% → 11.3% (Δ -3.3 pts [-11.0, +4.0]);  V 13.3% → 12.5% (Δ -0.9 pts [-5.5, +3.7]) | O 17.7% → 8.0% (Δ -9.7 pts [-17.0, -2.3]);  V 15.7% → 11.3% (Δ -4.3 pts [-12.3, +3.3]) |
| 14B L vs base 14B | O 13.6% → 57.4% (Δ +43.8 pts [+35.2, +52.6]);  V 12.2% → 11.0% (Δ -1.2 pts [-7.8, +5.4]) | O 10.8% → 13.4% (Δ +2.6 pts [-4.2, +9.2]);  V 8.0% → 9.4% (Δ +1.4 pts [-3.4, +6.0]) | O 10.0% → 23.4% (Δ +13.4 pts [+5.4, +21.4]);  V 9.8% → 11.0% (Δ +1.2 pts [-4.2, +6.8]) | O 9.3% → 25.0% (Δ +15.7 pts [+7.3, +24.0]);  V 8.7% → 9.3% (Δ +0.7 pts [-4.1, +5.1]) | O 23.7% → 13.7% (Δ -10.0 pts [-17.3, -2.7]);  V 21.0% → 11.7% (Δ -9.3 pts [-16.3, -2.7]) |
| ck800 vs base 14B | O 13.6% → 75.4% (Δ +61.8 pts [+53.6, +69.6]);  V 12.2% → 11.8% (Δ -0.4 pts [-7.6, +6.4]) | O 10.8% → 11.0% (Δ +0.2 pts [-5.8, +6.4]);  V 8.0% → 7.6% (Δ -0.4 pts [-5.8, +5.0]) | O 10.0% → 14.8% (Δ +4.8 pts [-2.2, +11.8]);  V 9.8% → 8.0% (Δ -1.8 pts [-7.0, +3.8]) | O 9.3% → 14.3% (Δ +5.0 pts [-2.7, +12.3]);  V 8.7% → 8.8% (Δ +0.1 pts [-4.3, +4.3]) | O 23.7% → 12.3% (Δ -11.3 pts [-19.3, -3.7]);  V 21.0% → 9.0% (Δ -12.0 pts [-20.7, -3.3]) |

