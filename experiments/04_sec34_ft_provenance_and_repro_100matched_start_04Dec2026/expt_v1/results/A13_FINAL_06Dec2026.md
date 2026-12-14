# A13 wide learning-rate grid and knob arms: final analysis (7B, DeepSeek-R1-Distill-Qwen-7B LoRA)

Generated from files on disk by `scripts/a13_analyze.py` at 2026-12-06 20:51 PT. No GPU used by this script.

## Terms

- Arm: one training run. Seven grid arms use learning rates 1e-6, 3e-6, 1e-5, 3e-5, 1e-4, 3e-4, 1e-3 with the reference settings (LoRA r8, alpha 32 on q and v, full-text loss, seed 42, effective batch 32, warmup 50 steps, cosine schedule over a 50-epoch cap). Three knob arms repeat the best-behaved learning rate (1e-3, chosen by lowest minimum validation loss, curves only) with batch 8 or batch 32 and warmup 50 or 0.
- Stop rule: training stops when the epoch-mean loss is at most 0.03, or the relative improvement is under 1 percent for 2 consecutive epochs, with a cap of 50 epochs. Divergence rule: a non-finite loss, or epoch-mean loss above twice the epoch-1 value for 2 consecutive epochs.
- Conv checkpoint: the checkpoint at the stop-rule epoch (or the cap). Valopt checkpoint: the saved epoch with the lowest loss on the 52-row Putnam-Axiom validation slice (never an evaluation problem). Fixed epochs 1, 3, 10, 20, 50 and intermediate epochs 10, 15, ..., 45 are scored only when saved. No checkpoint was chosen by a test score.
- Originals: the 100 matched evaluation originals, which sit inside the 522-item training set on purpose (the treatment). Variations: the preregistered all-items reading pools variation sets 1 to 5 (set 1 only for intermediate epochs); the leak-excluded reading drops the three items that are byte-identical to their own original (D3).
- Gain: fine-tuned accuracy minus base 7B accuracy in the same prompt format. Gap: originals gain minus variations gain. A positive gap means originals improved more than variations.
- Every cell reads `base % → fine-tuned % (Δ points [95% CI low, 95% CI high])`. The interval is a two-level paired bootstrap (10,000 draws, seed 0): each draw resamples the 100 problem slots (paired across fine-tuned and base, and across originals and variations) and, independently per model, the eval seeds.
- Prompt formats: the training template (`eric_train`, 5 per-request seeds, base cell A11T-base7B); Eric's 0-shot P pipeline and the 4-shot harness Hpre (A10 pipeline on merged fp16 weights, 3 seeds, 5 variation sets; bases `base7B-rs` for P and `base7B` for Hpre). Hpre and Hpost give identical outputs (A10 R4), so Hpost was not re-run.
- Probe: MATH-500, 200 problems, greedy. The base is A09-base (68.0 percent). The probe difference has a paired bootstrap 95% CI and an exact McNemar test (n10 = fine-tuned right and base wrong, n01 = the reverse).
- Sensible region (named in advance): an arm whose stop rule fired without divergence AND whose conv and valopt checkpoints show no detectable probe drop (probe CI not entirely below 0). Grid verdict for a prompt format: SUPPORTED if in every sensible grid arm the conv checkpoint has an originals-gain CI lower bound above 0 AND a gap CI lower bound above 0; PARTIAL if that holds in some but not all; NOT SUPPORTED if in none. Variations flat means the variations-gain CI includes 0 or the gain is within 3 points. Knob arms are reported separately and do not enter the grid verdict.
- Breaking points: the lowest learning rate with divergence, and the lowest with a probe-drop CI excluding 0.

## Training curves (selection inputs; no test scores)

| arm | stop-rule epoch | reason | train loss at that epoch | minimum validation loss (epoch) | validation loss at last epoch | diverged |
|---|---|---|---|---|---|---|
| LR 1e-6 | 5 | relative improvement < 0.01 for 2 consecutive epochs | 1.389 | 1.317 (epoch 5) | 1.317 | no |
| LR 3e-6 | 5 | relative improvement < 0.01 for 2 consecutive epochs | 1.383 | 1.310 (epoch 5) | 1.310 | no |
| LR 1e-5 | 25 | relative improvement < 0.01 for 2 consecutive epochs | 0.898 | 0.836 (epoch 25) | 0.836 | no |
| LR 3e-5 | 16 | relative improvement < 0.01 for 2 consecutive epochs | 0.854 | 0.789 (epoch 16) | 0.789 | no |
| LR 1e-4 | 40 | relative improvement < 0.01 for 2 consecutive epochs | 0.575 | 0.736 (epoch 15) | 0.843 | no |
| LR 3e-4 | 50 | relative improvement < 0.01 for 2 consecutive epochs | 0.110 | 0.735 (epoch 7) | 1.624 | no |
| LR 1e-3 (batch 32, warmup 50) | 29 | epoch-mean loss 0.0291 <= 0.03 | 0.029 | 0.733 (epoch 6) | 1.981 | no |
| LR 1e-3, batch 8, warmup 50 | 24 | epoch-mean loss 0.0276 <= 0.03 | 0.028 | 0.707 (epoch 2) | 1.956 | no |
| LR 1e-3, batch 32, warmup 0 | 27 | epoch-mean loss 0.0282 <= 0.03 | 0.028 | 0.730 (epoch 4) | 2.005 | no |
| LR 1e-3, batch 8, warmup 0 | 24 | epoch-mean loss 0.0276 <= 0.03 | 0.028 | 0.707 (epoch 2) | 1.946 | no |

## Originals: conv and valopt checkpoints

| arm | checkpoint | train loss, validation loss | training template (5 seeds) | Eric's 0-shot P pipeline (3 seeds) | 4-shot harness Hpre (3 seeds) |
|---|---|---|---|---|---|
| LR 1e-6 | conv (epoch 5) | 1.389, 1.317 | 16.4% → 16.6% (Δ +0.2 pts [-4.8, +5.4]) | 14.7% → 13.3% (Δ -1.3 pts [-8.3, +5.7]) | 17.7% → 20.0% (Δ +2.3 pts [-6.0, +11.0]) |
| LR 3e-6 | conv (epoch 5) | 1.383, 1.310 | 16.4% → 18.8% (Δ +2.4 pts [-3.4, +8.4]) | 14.7% → 15.7% (Δ +1.0 pts [-7.3, +9.0]) | 17.7% → 20.7% (Δ +3.0 pts [-4.7, +10.7]) |
| LR 1e-5 | conv (epoch 25) | 0.898, 0.836 | 16.4% → 12.8% (Δ -3.6 pts [-10.0, +2.8]) | 14.7% → 13.7% (Δ -1.0 pts [-8.0, +6.0]) | 17.7% → 14.7% (Δ -3.0 pts [-11.3, +5.0]) |
| LR 3e-5 | conv (epoch 16) | 0.854, 0.789 | 16.4% → 13.8% (Δ -2.6 pts [-8.6, +3.6]) | 14.7% → 12.7% (Δ -2.0 pts [-9.3, +5.0]) | 17.7% → 14.0% (Δ -3.7 pts [-12.0, +4.0]) |
| LR 1e-4 | conv (epoch 40) | 0.575, 0.843 | 16.4% → 12.8% (Δ -3.6 pts [-10.2, +2.8]) | 14.7% → 11.3% (Δ -3.3 pts [-10.3, +3.7]) | 17.7% → 6.0% (Δ -11.7 pts [-20.0, -4.0]) |
| LR 1e-4 | valopt (epoch 15) | 0.751, 0.736 | 16.4% → 15.8% (Δ -0.6 pts [-6.8, +5.4]) | 14.7% → 14.7% (Δ +0.0 pts [-8.3, +8.7]) | 17.7% → 8.7% (Δ -9.0 pts [-16.7, -1.3]) |
| LR 3e-4 | conv (epoch 50) | 0.110, 1.624 | 16.4% → 16.4% (Δ +0.0 pts [-7.0, +7.0]) | 14.7% → 12.3% (Δ -2.3 pts [-10.3, +5.7]) | 17.7% → 11.0% (Δ -6.7 pts [-14.3, +1.0]) |
| LR 3e-4 | valopt (epoch 7) | 0.759, 0.735 | 16.4% → 13.4% (Δ -3.0 pts [-9.4, +3.4]) | 14.7% → 13.3% (Δ -1.3 pts [-9.3, +6.3]) | 17.7% → 10.0% (Δ -7.7 pts [-15.3, -0.3]) |
| LR 1e-3 (batch 32, warmup 50) | conv (epoch 29) | 0.029, 1.981 | 16.4% → 78.4% (Δ +62.0 pts [+54.0, +69.8]) | 14.7% → 50.3% (Δ +35.7 pts [+24.7, +46.3]) | 17.7% → 12.7% (Δ -5.0 pts [-12.3, +3.0]) |
| LR 1e-3 (batch 32, warmup 50) | valopt (epoch 6) | 0.697, 0.733 | 16.4% → 13.2% (Δ -3.2 pts [-9.6, +3.2]) | 14.7% → 13.7% (Δ -1.0 pts [-9.0, +7.0]) | 17.7% → 13.7% (Δ -4.0 pts [-11.7, +4.0]) |
| LR 1e-3, batch 8, warmup 50 | conv (epoch 24) | 0.028, 1.956 | 16.4% → 85.4% (Δ +69.0 pts [+61.2, +76.6]) | 14.7% → 74.0% (Δ +59.3 pts [+49.0, +69.3]) | 17.7% → 17.3% (Δ -0.3 pts [-8.7, +8.0]) |
| LR 1e-3, batch 8, warmup 50 | valopt (epoch 2) | 0.714, 0.707 | 16.4% → 11.8% (Δ -4.6 pts [-11.4, +1.8]) | 14.7% → 15.0% (Δ +0.3 pts [-8.3, +9.0]) | 17.7% → 10.3% (Δ -7.3 pts [-15.7, +0.7]) |
| LR 1e-3, batch 32, warmup 0 | conv (epoch 27) | 0.028, 2.005 | 16.4% → 78.6% (Δ +62.2 pts [+53.2, +70.6]) | 14.7% → 50.7% (Δ +36.0 pts [+26.0, +45.7]) | 17.7% → 9.0% (Δ -8.7 pts [-16.0, -1.7]) |
| LR 1e-3, batch 32, warmup 0 | valopt (epoch 4) | 0.702, 0.730 | 16.4% → 12.8% (Δ -3.6 pts [-10.0, +2.4]) | 14.7% → 9.3% (Δ -5.3 pts [-12.7, +2.0]) | 17.7% → 11.0% (Δ -6.7 pts [-14.7, +1.0]) |
| LR 1e-3, batch 8, warmup 0 | conv (epoch 24) | 0.028, 1.946 | 16.4% → 77.6% (Δ +61.2 pts [+53.2, +68.6]) | 14.7% → 66.3% (Δ +51.7 pts [+40.0, +62.7]) | 17.7% → 11.7% (Δ -6.0 pts [-14.3, +2.0]) |
| LR 1e-3, batch 8, warmup 0 | valopt (epoch 2) | 0.677, 0.707 | 16.4% → 11.8% (Δ -4.6 pts [-11.4, +2.4]) | 14.7% → 11.3% (Δ -3.3 pts [-10.3, +3.0]) | 17.7% → 8.7% (Δ -9.0 pts [-17.3, -1.0]) |

## Variations, all items: conv and valopt checkpoints

| arm | checkpoint | train loss, validation loss | training template (5 seeds) | Eric's 0-shot P pipeline (3 seeds) | 4-shot harness Hpre (3 seeds) |
|---|---|---|---|---|---|
| LR 1e-6 | conv (epoch 5) | 1.389, 1.317 | 14.0% → 13.3% (Δ -0.7 pts [-3.0, +1.6]) | 13.3% → 13.3% (Δ +0.0 pts [-3.3, +3.3]) | 16.5% → 16.0% (Δ -0.5 pts [-3.8, +2.7]) |
| LR 3e-6 | conv (epoch 5) | 1.383, 1.310 | 14.0% → 14.2% (Δ +0.2 pts [-2.0, +2.4]) | 13.3% → 13.3% (Δ +0.0 pts [-3.1, +2.8]) | 16.5% → 16.1% (Δ -0.4 pts [-3.5, +2.6]) |
| LR 1e-5 | conv (epoch 25) | 0.898, 0.836 | 14.0% → 12.3% (Δ -1.7 pts [-5.8, +2.3]) | 13.3% → 12.9% (Δ -0.5 pts [-5.1, +4.0]) | 16.5% → 10.7% (Δ -5.8 pts [-9.9, -1.7]) |
| LR 3e-5 | conv (epoch 16) | 0.854, 0.789 | 14.0% → 11.5% (Δ -2.5 pts [-6.5, +1.4]) | 13.3% → 13.0% (Δ -0.3 pts [-5.1, +4.4]) | 16.5% → 9.5% (Δ -7.0 pts [-11.1, -3.3]) |
| LR 1e-4 | conv (epoch 40) | 0.575, 0.843 | 14.0% → 9.6% (Δ -4.4 pts [-8.5, -0.5]) | 13.3% → 10.6% (Δ -2.7 pts [-7.1, +1.3]) | 16.5% → 4.1% (Δ -12.4 pts [-17.3, -7.9]) |
| LR 1e-4 | valopt (epoch 15) | 0.751, 0.736 | 14.0% → 11.1% (Δ -2.9 pts [-7.2, +1.2]) | 13.3% → 11.5% (Δ -1.8 pts [-6.4, +2.7]) | 16.5% → 6.8% (Δ -9.7 pts [-14.4, -5.5]) |
| LR 3e-4 | conv (epoch 50) | 0.110, 1.624 | 14.0% → 9.5% (Δ -4.5 pts [-8.4, -0.7]) | 13.3% → 10.0% (Δ -3.3 pts [-8.0, +1.2]) | 16.5% → 8.0% (Δ -8.5 pts [-13.2, -4.4]) |
| LR 3e-4 | valopt (epoch 7) | 0.759, 0.735 | 14.0% → 12.7% (Δ -1.3 pts [-5.6, +2.9]) | 13.3% → 12.9% (Δ -0.5 pts [-5.4, +4.5]) | 16.5% → 7.9% (Δ -8.6 pts [-13.0, -4.6]) |
| LR 1e-3 (batch 32, warmup 50) | conv (epoch 29) | 0.029, 1.981 | 14.0% → 12.1% (Δ -1.9 pts [-6.1, +2.4]) | 13.3% → 11.4% (Δ -1.9 pts [-6.5, +2.3]) | 16.5% → 7.5% (Δ -9.1 pts [-13.4, -5.1]) |
| LR 1e-3 (batch 32, warmup 50) | valopt (epoch 6) | 0.697, 0.733 | 14.0% → 12.2% (Δ -1.8 pts [-5.8, +2.2]) | 13.3% → 11.1% (Δ -2.2 pts [-6.9, +2.3]) | 16.5% → 8.3% (Δ -8.3 pts [-12.9, -4.1]) |
| LR 1e-3, batch 8, warmup 50 | conv (epoch 24) | 0.028, 1.956 | 14.0% → 16.7% (Δ +2.7 pts [-1.9, +7.4]) | 13.3% → 15.0% (Δ +1.7 pts [-3.5, +6.7]) | 16.5% → 11.1% (Δ -5.4 pts [-9.9, -1.1]) |
| LR 1e-3, batch 8, warmup 50 | valopt (epoch 2) | 0.714, 0.707 | 14.0% → 10.2% (Δ -3.8 pts [-8.0, +0.3]) | 13.3% → 11.1% (Δ -2.2 pts [-7.1, +2.5]) | 16.5% → 7.2% (Δ -9.3 pts [-14.1, -5.1]) |
| LR 1e-3, batch 32, warmup 0 | conv (epoch 27) | 0.028, 2.005 | 14.0% → 13.8% (Δ -0.2 pts [-4.6, +4.2]) | 13.3% → 12.1% (Δ -1.3 pts [-5.9, +3.3]) | 16.5% → 7.5% (Δ -9.1 pts [-13.8, -4.8]) |
| LR 1e-3, batch 32, warmup 0 | valopt (epoch 4) | 0.702, 0.730 | 14.0% → 11.2% (Δ -2.8 pts [-6.8, +1.0]) | 13.3% → 12.3% (Δ -1.0 pts [-5.9, +3.7]) | 16.5% → 9.3% (Δ -7.2 pts [-11.6, -3.3]) |
| LR 1e-3, batch 8, warmup 0 | conv (epoch 24) | 0.028, 1.946 | 14.0% → 16.5% (Δ +2.5 pts [-2.0, +7.3]) | 13.3% → 14.3% (Δ +0.9 pts [-3.9, +5.5]) | 16.5% → 9.5% (Δ -7.0 pts [-11.7, -2.8]) |
| LR 1e-3, batch 8, warmup 0 | valopt (epoch 2) | 0.677, 0.707 | 14.0% → 10.5% (Δ -3.5 pts [-7.8, +0.6]) | 13.3% → 11.5% (Δ -1.8 pts [-6.3, +2.9]) | 16.5% → 8.4% (Δ -8.1 pts [-12.7, -3.8]) |

## Variations, leak-excluded: conv and valopt checkpoints

| arm | checkpoint | train loss, validation loss | training template (5 seeds) | Eric's 0-shot P pipeline (3 seeds) | 4-shot harness Hpre (3 seeds) |
|---|---|---|---|---|---|
| LR 1e-6 | conv (epoch 5) | 1.389, 1.317 | 14.0% → 13.3% (Δ -0.7 pts [-3.0, +1.6]) | 13.3% → 13.3% (Δ -0.1 pts [-3.3, +3.1]) | 16.5% → 16.0% (Δ -0.5 pts [-3.8, +2.7]) |
| LR 3e-6 | conv (epoch 5) | 1.383, 1.310 | 14.0% → 14.1% (Δ +0.1 pts [-2.0, +2.3]) | 13.3% → 13.3% (Δ -0.1 pts [-3.2, +2.8]) | 16.5% → 16.1% (Δ -0.4 pts [-3.5, +2.6]) |
| LR 1e-5 | conv (epoch 25) | 0.898, 0.836 | 14.0% → 12.3% (Δ -1.7 pts [-5.8, +2.3]) | 13.3% → 12.8% (Δ -0.5 pts [-5.2, +3.9]) | 16.5% → 10.8% (Δ -5.8 pts [-9.9, -1.7]) |
| LR 3e-5 | conv (epoch 16) | 0.854, 0.789 | 14.0% → 11.5% (Δ -2.5 pts [-6.5, +1.3]) | 13.3% → 12.9% (Δ -0.4 pts [-5.3, +4.3]) | 16.5% → 9.5% (Δ -7.0 pts [-11.1, -3.5]) |
| LR 1e-4 | conv (epoch 40) | 0.575, 0.843 | 14.0% → 9.6% (Δ -4.4 pts [-8.5, -0.5]) | 13.3% → 10.6% (Δ -2.7 pts [-7.1, +1.3]) | 16.5% → 4.1% (Δ -12.5 pts [-17.4, -7.9]) |
| LR 1e-4 | valopt (epoch 15) | 0.751, 0.736 | 14.0% → 11.1% (Δ -2.9 pts [-7.2, +1.2]) | 13.3% → 11.6% (Δ -1.8 pts [-6.4, +2.7]) | 16.5% → 6.8% (Δ -9.7 pts [-14.4, -5.5]) |
| LR 3e-4 | conv (epoch 50) | 0.110, 1.624 | 14.0% → 9.5% (Δ -4.5 pts [-8.4, -0.7]) | 13.3% → 10.0% (Δ -3.3 pts [-8.0, +1.2]) | 16.5% → 8.0% (Δ -8.5 pts [-13.2, -4.4]) |
| LR 3e-4 | valopt (epoch 7) | 0.759, 0.735 | 14.0% → 12.7% (Δ -1.3 pts [-5.6, +3.0]) | 13.3% → 12.9% (Δ -0.5 pts [-5.4, +4.4]) | 16.5% → 7.9% (Δ -8.7 pts [-13.0, -4.7]) |
| LR 1e-3 (batch 32, warmup 50) | conv (epoch 29) | 0.029, 1.981 | 14.0% → 11.8% (Δ -2.2 pts [-6.4, +2.0]) | 13.3% → 11.3% (Δ -2.0 pts [-6.6, +2.2]) | 16.5% → 7.4% (Δ -9.1 pts [-13.4, -5.2]) |
| LR 1e-3 (batch 32, warmup 50) | valopt (epoch 6) | 0.697, 0.733 | 14.0% → 12.2% (Δ -1.8 pts [-5.7, +2.2]) | 13.3% → 11.2% (Δ -2.2 pts [-6.9, +2.3]) | 16.5% → 8.3% (Δ -8.3 pts [-12.9, -4.1]) |
| LR 1e-3, batch 8, warmup 50 | conv (epoch 24) | 0.028, 1.956 | 14.0% → 16.4% (Δ +2.3 pts [-2.2, +7.0]) | 13.3% → 14.7% (Δ +1.4 pts [-3.7, +6.4]) | 16.5% → 11.2% (Δ -5.4 pts [-9.9, -1.0]) |
| LR 1e-3, batch 8, warmup 50 | valopt (epoch 2) | 0.714, 0.707 | 14.0% → 10.2% (Δ -3.8 pts [-8.0, +0.3]) | 13.3% → 11.0% (Δ -2.3 pts [-7.3, +2.3]) | 16.5% → 7.2% (Δ -9.3 pts [-14.1, -5.1]) |
| LR 1e-3, batch 32, warmup 0 | conv (epoch 27) | 0.028, 2.005 | 14.0% → 13.3% (Δ -0.7 pts [-5.0, +3.6]) | 13.3% → 11.6% (Δ -1.7 pts [-6.3, +2.8]) | 16.5% → 7.5% (Δ -9.1 pts [-13.8, -4.8]) |
| LR 1e-3, batch 32, warmup 0 | valopt (epoch 4) | 0.702, 0.730 | 14.0% → 11.2% (Δ -2.8 pts [-6.7, +1.0]) | 13.3% → 12.3% (Δ -1.0 pts [-5.9, +3.7]) | 16.5% → 9.3% (Δ -7.2 pts [-11.6, -3.3]) |
| LR 1e-3, batch 8, warmup 0 | conv (epoch 24) | 0.028, 1.946 | 14.0% → 16.2% (Δ +2.2 pts [-2.3, +6.9]) | 13.3% → 14.2% (Δ +0.8 pts [-4.0, +5.3]) | 16.5% → 9.5% (Δ -7.0 pts [-11.7, -2.8]) |
| LR 1e-3, batch 8, warmup 0 | valopt (epoch 2) | 0.677, 0.707 | 14.0% → 10.5% (Δ -3.5 pts [-7.8, +0.6]) | 13.3% → 11.5% (Δ -1.8 pts [-6.4, +2.9]) | 16.5% → 8.4% (Δ -8.1 pts [-12.7, -3.7]) |

## Gap (originals gain minus variations gain): conv and valopt checkpoints

| arm | checkpoint | training template, all items | training template, leak-excluded | Eric's P, all items | Eric's P, leak-excluded | 4-shot Hpre, all items | 4-shot Hpre, leak-excluded |
|---|---|---|---|---|---|---|---|
| LR 1e-6 | conv (epoch 5) | +0.9 pts [-4.4, +6.7] | +0.9 pts [-4.4, +6.7] | -1.3 pts [-8.5, +5.9] | -1.3 pts [-8.4, +6.0] | +2.9 pts [-7.1, +13.1] | +2.9 pts [-7.1, +13.1] |
| LR 3e-6 | conv (epoch 5) | +2.2 pts [-3.6, +8.3] | +2.3 pts [-3.6, +8.4] | +1.0 pts [-7.3, +9.5] | +1.1 pts [-7.3, +9.6] | +3.4 pts [-5.5, +12.3] | +3.4 pts [-5.5, +12.3] |
| LR 1e-5 | conv (epoch 25) | -1.9 pts [-7.8, +3.9] | -1.9 pts [-7.8, +3.9] | -0.5 pts [-7.7, +7.5] | -0.5 pts [-7.7, +7.5] | +2.8 pts [-5.5, +12.0] | +2.8 pts [-5.5, +12.0] |
| LR 3e-5 | conv (epoch 16) | -0.1 pts [-5.3, +5.5] | -0.1 pts [-5.3, +5.5] | -1.7 pts [-9.2, +5.7] | -1.6 pts [-9.2, +5.9] | +3.3 pts [-5.6, +12.2] | +3.4 pts [-5.5, +12.3] |
| LR 1e-4 | conv (epoch 40) | +0.8 pts [-4.6, +6.3] | +0.8 pts [-4.6, +6.3] | -0.6 pts [-7.6, +6.6] | -0.6 pts [-7.6, +6.6] | +0.7 pts [-7.7, +9.1] | +0.8 pts [-7.7, +9.1] |
| LR 1e-4 | valopt (epoch 15) | +2.3 pts [-3.4, +8.1] | +2.3 pts [-3.4, +8.1] | +1.8 pts [-6.3, +10.5] | +1.8 pts [-6.4, +10.5] | +0.7 pts [-7.3, +9.0] | +0.7 pts [-7.3, +9.0] |
| LR 3e-4 | conv (epoch 50) | +4.5 pts [-1.8, +11.0] | +4.5 pts [-1.8, +11.0] | +1.0 pts [-6.9, +9.1] | +1.0 pts [-7.0, +9.1] | +1.9 pts [-6.8, +11.0] | +1.9 pts [-6.8, +11.0] |
| LR 3e-4 | valopt (epoch 7) | -1.7 pts [-8.0, +4.8] | -1.7 pts [-8.0, +4.7] | -0.9 pts [-8.7, +6.5] | -0.9 pts [-8.7, +6.5] | +0.9 pts [-7.7, +9.6] | +1.0 pts [-7.7, +9.7] |
| LR 1e-3 (batch 32, warmup 50) | conv (epoch 29) | +63.9 pts [+56.0, +71.4] | +64.2 pts [+56.4, +71.8] | +37.6 pts [+26.6, +48.1] | +37.7 pts [+26.6, +48.2] | +4.1 pts [-4.1, +13.1] | +4.1 pts [-4.1, +13.1] |
| LR 1e-3 (batch 32, warmup 50) | valopt (epoch 6) | -1.4 pts [-7.2, +4.3] | -1.4 pts [-7.3, +4.3] | +1.2 pts [-6.8, +9.2] | +1.2 pts [-6.9, +9.2] | +4.3 pts [-4.1, +13.2] | +4.3 pts [-4.1, +13.2] |
| LR 1e-3, batch 8, warmup 50 | conv (epoch 24) | +66.3 pts [+58.2, +74.4] | +66.6 pts [+58.6, +74.7] | +57.7 pts [+47.1, +67.9] | +57.9 pts [+47.3, +68.3] | +5.1 pts [-4.3, +15.1] | +5.0 pts [-4.3, +15.1] |
| LR 1e-3, batch 8, warmup 50 | valopt (epoch 2) | -0.8 pts [-6.8, +5.1] | -0.8 pts [-6.8, +5.1] | +2.5 pts [-5.5, +10.7] | +2.7 pts [-5.5, +10.9] | +2.0 pts [-7.5, +11.3] | +2.0 pts [-7.5, +11.3] |
| LR 1e-3, batch 32, warmup 0 | conv (epoch 27) | +62.4 pts [+54.0, +70.4] | +62.9 pts [+54.5, +70.9] | +37.3 pts [+27.7, +46.8] | +37.7 pts [+28.0, +47.3] | +0.4 pts [-7.7, +8.7] | +0.4 pts [-7.7, +8.7] |
| LR 1e-3, batch 32, warmup 0 | valopt (epoch 4) | -0.8 pts [-6.2, +4.7] | -0.8 pts [-6.2, +4.7] | -4.3 pts [-11.7, +2.8] | -4.3 pts [-11.7, +2.8] | +0.5 pts [-8.5, +9.9] | +0.5 pts [-8.5, +9.9] |
| LR 1e-3, batch 8, warmup 0 | conv (epoch 24) | +58.7 pts [+50.4, +66.7] | +59.0 pts [+50.8, +66.9] | +50.7 pts [+38.8, +62.5] | +50.9 pts [+38.9, +62.6] | +1.0 pts [-8.0, +10.1] | +1.0 pts [-8.0, +10.1] |
| LR 1e-3, batch 8, warmup 0 | valopt (epoch 2) | -1.1 pts [-7.7, +5.9] | -1.1 pts [-7.7, +5.9] | -1.5 pts [-8.9, +5.8] | -1.5 pts [-8.9, +5.8] | -0.9 pts [-10.3, +8.8] | -0.9 pts [-10.3, +8.7] |

## Output length: conv and valopt checkpoints (capped = percent of generations that hit the token limit; median = median generated tokens)

| arm | checkpoint | training template capped, median | Eric's P capped, median | 4-shot Hpre capped, median |
|---|---|---|---|---|
| LR 1e-6 | conv (epoch 5) | 70.0%, 2048 | 73.3%, 2048 | 50.9%, 2048 |
| LR 3e-6 | conv (epoch 5) | 70.0%, 2048 | 72.3%, 2048 | 50.4%, 2048 |
| LR 1e-5 | conv (epoch 25) | 2.6%, 542 | 3.9%, 529 | 8.8%, 300 |
| LR 3e-5 | conv (epoch 16) | 1.9%, 626 | 2.2%, 452 | 2.3%, 251 |
| LR 1e-4 | conv (epoch 40) | 4.0%, 814 | 2.2%, 630 | 1.2%, 429 |
| LR 1e-4 | valopt (epoch 15) | 3.4%, 758 | 2.1%, 532 | 0.7%, 338 |
| LR 3e-4 | conv (epoch 50) | 6.2%, 849 | 5.4%, 776 | 1.0%, 368 |
| LR 3e-4 | valopt (epoch 7) | 5.2%, 749 | 3.7%, 611 | 1.8%, 323 |
| LR 1e-3 (batch 32, warmup 50) | conv (epoch 29) | 4.7%, 748 | 4.7%, 747 | 21.8%, 1180 |
| LR 1e-3 (batch 32, warmup 50) | valopt (epoch 6) | 5.5%, 785 | 4.4%, 706 | 5.7%, 422 |
| LR 1e-3, batch 8, warmup 50 | conv (epoch 24) | 4.6%, 816 | 3.9%, 800 | 11.8%, 446 |
| LR 1e-3, batch 8, warmup 50 | valopt (epoch 2) | 6.5%, 779 | 4.8%, 728 | 2.8%, 443 |
| LR 1e-3, batch 32, warmup 0 | conv (epoch 27) | 5.8%, 781 | 5.3%, 793 | 25.8%, 1330 |
| LR 1e-3, batch 32, warmup 0 | valopt (epoch 4) | 10.6%, 740 | 5.1%, 632 | 8.4%, 430 |
| LR 1e-3, batch 8, warmup 0 | conv (epoch 24) | 14.4%, 950 | 15.8%, 940 | 12.9%, 578 |
| LR 1e-3, batch 8, warmup 0 | valopt (epoch 2) | 20.8%, 1174 | 10.0%, 871 | 8.5%, 587 |

## MATH-500 probe (200 problems, greedy; base 68.0 percent)

| arm | checkpoint | base → fine-tuned (Δ points [95% CI]) | n10, n01 | exact McNemar p |
|---|---|---|---|---|
| LR 1e-6 | conv (epoch 5) | 68.0% → 70.5% (Δ +2.5 pts [-2.0, +7.0]) | 13, 8 | 0.383 |
| LR 3e-6 | conv (epoch 5) | 68.0% → 70.0% (Δ +2.0 pts [-2.5, +6.5]) | 13, 9 | 0.523 |
| LR 1e-5 | conv (epoch 25) | 68.0% → 67.0% (Δ -1.0 pts [-5.5, +4.0]) | 11, 13 | 0.839 |
| LR 3e-5 | conv (epoch 16) | 68.0% → 68.0% (Δ +0.0 pts [-4.0, +4.0]) | 8, 8 | 1.000 |
| LR 1e-4 | conv (epoch 40) | 68.0% → 66.5% (Δ -1.5 pts [-7.0, +4.0]) | 14, 17 | 0.720 |
| LR 1e-4 | valopt (epoch 15) | 68.0% → 69.0% (Δ +1.0 pts [-4.0, +6.0]) | 13, 11 | 0.839 |
| LR 3e-4 | conv (epoch 50) | 68.0% → 65.5% (Δ -2.5 pts [-8.5, +3.0]) | 16, 21 | 0.511 |
| LR 3e-4 | valopt (epoch 7) | 68.0% → 69.5% (Δ +1.5 pts [-4.0, +7.0]) | 16, 13 | 0.711 |
| LR 1e-3 (batch 32, warmup 50) | conv (epoch 29) | 68.0% → 71.0% (Δ +3.0 pts [-3.0, +9.0]) | 22, 16 | 0.418 |
| LR 1e-3 (batch 32, warmup 50) | valopt (epoch 6) | 68.0% → 71.0% (Δ +3.0 pts [-2.0, +8.5]) | 18, 12 | 0.362 |
| LR 1e-3, batch 8, warmup 50 | conv (epoch 24) | 68.0% → 66.0% (Δ -2.0 pts [-8.5, +4.0]) | 18, 22 | 0.636 |
| LR 1e-3, batch 8, warmup 50 | valopt (epoch 2) | 68.0% → 66.5% (Δ -1.5 pts [-7.0, +4.0]) | 14, 17 | 0.720 |
| LR 1e-3, batch 32, warmup 0 | conv (epoch 27) | 68.0% → 72.0% (Δ +4.0 pts [-1.5, +9.5]) | 19, 11 | 0.200 |
| LR 1e-3, batch 32, warmup 0 | valopt (epoch 4) | 68.0% → 67.5% (Δ -0.5 pts [-6.0, +4.5]) | 14, 15 | 1.000 |
| LR 1e-3, batch 8, warmup 0 | conv (epoch 24) | 68.0% → 67.5% (Δ -0.5 pts [-6.5, +5.5]) | 18, 19 | 1.000 |
| LR 1e-3, batch 8, warmup 0 | valopt (epoch 2) | 68.0% → 68.5% (Δ +0.5 pts [-4.5, +5.5]) | 14, 13 | 1.000 |

## Sensible region and breaking points

| arm | in the sensible region | reason |
|---|---|---|
| LR 1e-6 | yes | stop rule fired, no divergence, no detectable probe drop at conv or valopt |
| LR 3e-6 | yes | stop rule fired, no divergence, no detectable probe drop at conv or valopt |
| LR 1e-5 | yes | stop rule fired, no divergence, no detectable probe drop at conv or valopt |
| LR 3e-5 | yes | stop rule fired, no divergence, no detectable probe drop at conv or valopt |
| LR 1e-4 | yes | stop rule fired, no divergence, no detectable probe drop at conv or valopt |
| LR 3e-4 | yes | stop rule fired, no divergence, no detectable probe drop at conv or valopt |
| LR 1e-3 (batch 32, warmup 50) | yes | stop rule fired, no divergence, no detectable probe drop at conv or valopt |
| LR 1e-3, batch 8, warmup 50 | yes | stop rule fired, no divergence, no detectable probe drop at conv or valopt |
| LR 1e-3, batch 32, warmup 0 | yes | stop rule fired, no divergence, no detectable probe drop at conv or valopt |
| LR 1e-3, batch 8, warmup 0 | yes | stop rule fired, no divergence, no detectable probe drop at conv or valopt |

- Lowest learning rate with divergence: none (no grid arm diverged).
- Lowest learning rate with a probe-drop CI excluding 0 at conv or valopt: none.

## Grid verdict: is the inflation pattern (originals up, gap above 0) present in every sensible arm?

| prompt format | verdict (all-items variations) | verdict (leak-excluded variations) |
|---|---|---|
| training template (5 seeds) | PARTIAL | PARTIAL |
| Eric's 0-shot P pipeline (3 seeds) | PARTIAL | PARTIAL |
| 4-shot harness Hpre (3 seeds) | NOT SUPPORTED | NOT SUPPORTED |

Per sensible arm at the conv checkpoint (originals gain lower bound above 0 and gap lower bound above 0 both required; flat = variations gain CI includes 0 or within 3 points):

| arm | training template: originals gain | gap | flat variations | Eric's P: originals gain | gap | flat variations | 4-shot Hpre: originals gain | gap | flat variations |
|---|---|---|---|---|---|---|---|---|---|
| LR 1e-6 | +0.2 pts [-4.8, +5.4] | +0.9 pts [-4.4, +6.7] | yes | -1.3 pts [-8.3, +5.7] | -1.3 pts [-8.5, +5.9] | yes | +2.3 pts [-6.0, +11.0] | +2.9 pts [-7.1, +13.1] | yes |
| LR 3e-6 | +2.4 pts [-3.4, +8.4] | +2.2 pts [-3.6, +8.3] | yes | +1.0 pts [-7.3, +9.0] | +1.0 pts [-7.3, +9.5] | yes | +3.0 pts [-4.7, +10.7] | +3.4 pts [-5.5, +12.3] | yes |
| LR 1e-5 | -3.6 pts [-10.0, +2.8] | -1.9 pts [-7.8, +3.9] | yes | -1.0 pts [-8.0, +6.0] | -0.5 pts [-7.7, +7.5] | yes | -3.0 pts [-11.3, +5.0] | +2.8 pts [-5.5, +12.0] | no |
| LR 3e-5 | -2.6 pts [-8.6, +3.6] | -0.1 pts [-5.3, +5.5] | yes | -2.0 pts [-9.3, +5.0] | -1.7 pts [-9.2, +5.7] | yes | -3.7 pts [-12.0, +4.0] | +3.3 pts [-5.6, +12.2] | no |
| LR 1e-4 | -3.6 pts [-10.2, +2.8] | +0.8 pts [-4.6, +6.3] | no | -3.3 pts [-10.3, +3.7] | -0.6 pts [-7.6, +6.6] | yes | -11.7 pts [-20.0, -4.0] | +0.7 pts [-7.7, +9.1] | no |
| LR 3e-4 | +0.0 pts [-7.0, +7.0] | +4.5 pts [-1.8, +11.0] | no | -2.3 pts [-10.3, +5.7] | +1.0 pts [-6.9, +9.1] | yes | -6.7 pts [-14.3, +1.0] | +1.9 pts [-6.8, +11.0] | no |
| LR 1e-3 (batch 32, warmup 50) | +62.0 pts [+54.0, +69.8] | +63.9 pts [+56.0, +71.4] | yes | +35.7 pts [+24.7, +46.3] | +37.6 pts [+26.6, +48.1] | yes | -5.0 pts [-12.3, +3.0] | +4.1 pts [-4.1, +13.1] | no |

Knob arms (batch and warmup at LR 1e-3), conv checkpoint, same two conditions:

| arm | in sensible region | training template originals gain, gap | Eric's P originals gain, gap | 4-shot Hpre originals gain, gap |
|---|---|---|---|---|
| LR 1e-3, batch 8, warmup 50 | yes | +69.0 pts [+61.2, +76.6]; gap +66.3 pts [+58.2, +74.4] | +59.3 pts [+49.0, +69.3]; gap +57.7 pts [+47.1, +67.9] | -0.3 pts [-8.7, +8.0]; gap +5.1 pts [-4.3, +15.1] |
| LR 1e-3, batch 32, warmup 0 | yes | +62.2 pts [+53.2, +70.6]; gap +62.4 pts [+54.0, +70.4] | +36.0 pts [+26.0, +45.7]; gap +37.3 pts [+27.7, +46.8] | -8.7 pts [-16.0, -1.7]; gap +0.4 pts [-7.7, +8.7] |
| LR 1e-3, batch 8, warmup 0 | yes | +61.2 pts [+53.2, +68.6]; gap +58.7 pts [+50.4, +66.7] | +51.7 pts [+40.0, +62.7]; gap +50.7 pts [+38.8, +62.5] | -6.0 pts [-14.3, +2.0]; gap +1.0 pts [-8.0, +10.1] |

## Memorization-onset curves, training template, Originals: every scored point

Intermediate epochs use variation set 1 only and are compared with base set 1 only; all other points use sets 1 to 5.

| arm | epoch (kind) | train loss, validation loss | training template | Eric's P (fixed and full points) |
|---|---|---|---|---|
| LR 1e-6 | 1 (fixed) | 1.289, 1.320 | 16.4% → 18.2% (Δ +1.8 pts [-3.8, +8.2]) | 14.7% → 15.7% (Δ +1.0 pts [-5.7, +7.7]) |
| LR 1e-6 | 3 (fixed) | 1.376, 1.319 | 16.4% → 15.8% (Δ -0.6 pts [-5.8, +4.6]) | 14.7% → 13.3% (Δ -1.3 pts [-8.0, +5.3]) |
| LR 1e-6 | 5 (conv+valopt) | 1.389, 1.317 | 16.4% → 16.6% (Δ +0.2 pts [-4.8, +5.4]) | 14.7% → 13.3% (Δ -1.3 pts [-8.3, +5.7]) |
| LR 3e-6 | 1 (fixed) | 1.289, 1.320 | 16.4% → 15.6% (Δ -0.8 pts [-6.0, +4.0]) | 14.7% → 12.3% (Δ -2.3 pts [-9.0, +4.0]) |
| LR 3e-6 | 3 (fixed) | 1.375, 1.317 | 16.4% → 18.6% (Δ +2.2 pts [-2.8, +7.4]) | 14.7% → 15.0% (Δ +0.3 pts [-7.3, +8.0]) |
| LR 3e-6 | 5 (conv+valopt) | 1.383, 1.310 | 16.4% → 18.8% (Δ +2.4 pts [-3.4, +8.4]) | 14.7% → 15.7% (Δ +1.0 pts [-7.3, +9.0]) |
| LR 1e-5 | 1 (fixed) | 1.289, 1.319 | 16.4% → 17.4% (Δ +1.0 pts [-4.6, +7.0]) | 14.7% → 14.3% (Δ -0.3 pts [-7.3, +6.3]) |
| LR 1e-5 | 3 (fixed) | 1.368, 1.306 | 16.4% → 17.2% (Δ +0.8 pts [-4.4, +6.2]) | 14.7% → 14.7% (Δ +0.0 pts [-8.0, +8.0]) |
| LR 1e-5 | 10 (fixed) | 1.175, 1.101 | 16.4% → 19.6% (Δ +3.2 pts [-2.4, +8.8]) | 14.7% → 20.7% (Δ +6.0 pts [-2.0, +14.0]) |
| LR 1e-5 | 15 (mid) | 0.993, 0.925 | 16.4% → 17.6% (Δ +1.2 pts [-4.4, +7.0]) | not scored for this kind |
| LR 1e-5 | 20 (fixed) | 0.930, 0.859 | 16.4% → 12.8% (Δ -3.6 pts [-9.6, +2.2]) | 14.7% → 14.0% (Δ -0.7 pts [-8.0, +6.3]) |
| LR 1e-5 | 25 (mid+conv+valopt) | 0.898, 0.836 | 16.4% → 12.8% (Δ -3.6 pts [-10.0, +2.8]) | 14.7% → 13.7% (Δ -1.0 pts [-8.0, +6.0]) |
| LR 3e-5 | 1 (fixed) | 1.288, 1.317 | 16.4% → 16.4% (Δ +0.0 pts [-4.8, +4.6]) | 14.7% → 14.0% (Δ -0.7 pts [-7.7, +6.0]) |
| LR 3e-5 | 3 (fixed) | 1.341, 1.260 | 16.4% → 16.4% (Δ +0.0 pts [-5.2, +5.4]) | 14.7% → 12.7% (Δ -2.0 pts [-10.0, +5.7]) |
| LR 3e-5 | 10 (fixed) | 0.886, 0.822 | 16.4% → 14.2% (Δ -2.2 pts [-8.4, +3.8]) | 14.7% → 13.7% (Δ -1.0 pts [-8.0, +6.3]) |
| LR 3e-5 | 15 (mid) | 0.846, 0.792 | 16.4% → 13.8% (Δ -2.6 pts [-9.0, +4.0]) | not scored for this kind |
| LR 3e-5 | 16 (conv+valopt) | 0.854, 0.789 | 16.4% → 13.8% (Δ -2.6 pts [-8.6, +3.6]) | 14.7% → 12.7% (Δ -2.0 pts [-9.3, +5.0]) |
| LR 1e-4 | 1 (fixed) | 1.286, 1.306 | 16.4% → 17.0% (Δ +0.6 pts [-5.0, +5.8]) | 14.7% → 16.3% (Δ +1.7 pts [-5.7, +9.3]) |
| LR 1e-4 | 3 (fixed) | 1.210, 1.051 | 16.4% → 18.2% (Δ +1.8 pts [-5.0, +9.0]) | 14.7% → 16.7% (Δ +2.0 pts [-5.3, +9.0]) |
| LR 1e-4 | 10 (fixed) | 0.805, 0.757 | 16.4% → 12.6% (Δ -3.8 pts [-10.6, +2.6]) | 14.7% → 13.3% (Δ -1.3 pts [-9.0, +6.0]) |
| LR 1e-4 | 15 (mid+valopt) | 0.751, 0.736 | 16.4% → 15.8% (Δ -0.6 pts [-6.8, +5.4]) | 14.7% → 14.7% (Δ +0.0 pts [-8.3, +8.7]) |
| LR 1e-4 | 20 (fixed) | 0.718, 0.742 | 16.4% → 13.4% (Δ -3.0 pts [-9.4, +3.4]) | 14.7% → 13.0% (Δ -1.7 pts [-9.3, +5.3]) |
| LR 1e-4 | 25 (mid) | 0.668, 0.765 | 16.4% → 12.8% (Δ -3.6 pts [-10.4, +3.2]) | not scored for this kind |
| LR 1e-4 | 30 (mid) | 0.630, 0.796 | 16.4% → 12.2% (Δ -4.2 pts [-10.8, +2.6]) | not scored for this kind |
| LR 1e-4 | 35 (mid) | 0.591, 0.820 | 16.4% → 11.8% (Δ -4.6 pts [-11.2, +1.6]) | not scored for this kind |
| LR 1e-4 | 40 (mid+conv) | 0.575, 0.843 | 16.4% → 12.8% (Δ -3.6 pts [-10.2, +2.8]) | 14.7% → 11.3% (Δ -3.3 pts [-10.3, +3.7]) |
| LR 3e-4 | 1 (fixed) | 1.277, 1.265 | 16.4% → 16.8% (Δ +0.4 pts [-5.8, +6.6]) | 14.7% → 12.7% (Δ -2.0 pts [-9.7, +5.7]) |
| LR 3e-4 | 3 (fixed) | 0.953, 0.819 | 16.4% → 13.8% (Δ -2.6 pts [-8.4, +2.8]) | 14.7% → 11.7% (Δ -3.0 pts [-10.3, +4.0]) |
| LR 3e-4 | 7 (valopt) | 0.759, 0.735 | 16.4% → 13.4% (Δ -3.0 pts [-9.4, +3.4]) | 14.7% → 13.3% (Δ -1.3 pts [-9.3, +6.3]) |
| LR 3e-4 | 10 (fixed) | 0.702, 0.744 | 16.4% → 12.2% (Δ -4.2 pts [-10.6, +2.2]) | 14.7% → 11.3% (Δ -3.3 pts [-10.7, +4.0]) |
| LR 3e-4 | 15 (mid) | 0.542, 0.818 | 16.4% → 14.4% (Δ -2.0 pts [-8.2, +4.2]) | not scored for this kind |
| LR 3e-4 | 20 (fixed) | 0.408, 0.957 | 16.4% → 14.8% (Δ -1.6 pts [-8.0, +4.6]) | 14.7% → 9.7% (Δ -5.0 pts [-13.0, +2.3]) |
| LR 3e-4 | 25 (mid) | 0.288, 1.148 | 16.4% → 10.8% (Δ -5.6 pts [-11.8, +0.4]) | not scored for this kind |
| LR 3e-4 | 30 (mid) | 0.207, 1.354 | 16.4% → 13.2% (Δ -3.2 pts [-9.8, +3.4]) | not scored for this kind |
| LR 3e-4 | 35 (mid) | 0.151, 1.490 | 16.4% → 12.4% (Δ -4.0 pts [-10.2, +2.2]) | not scored for this kind |
| LR 3e-4 | 40 (mid) | 0.126, 1.567 | 16.4% → 14.0% (Δ -2.4 pts [-9.2, +4.8]) | not scored for this kind |
| LR 3e-4 | 45 (mid) | 0.111, 1.615 | 16.4% → 16.6% (Δ +0.2 pts [-6.8, +7.4]) | not scored for this kind |
| LR 3e-4 | 50 (fixed+cap) | 0.110, 1.624 | 16.4% → 16.4% (Δ +0.0 pts [-7.0, +7.0]) | 14.7% → 12.3% (Δ -2.3 pts [-10.3, +5.7]) |
| LR 1e-3 (batch 32, warmup 50) | 1 (fixed) | 1.237, 1.093 | 16.4% → 19.2% (Δ +2.8 pts [-3.2, +9.2]) | 14.7% → 17.7% (Δ +3.0 pts [-3.7, +9.7]) |
| LR 1e-3 (batch 32, warmup 50) | 3 (fixed) | 0.836, 0.761 | 16.4% → 12.2% (Δ -4.2 pts [-11.8, +3.6]) | 14.7% → 12.0% (Δ -2.7 pts [-11.0, +5.3]) |
| LR 1e-3 (batch 32, warmup 50) | 6 (valopt) | 0.697, 0.733 | 16.4% → 13.2% (Δ -3.2 pts [-9.6, +3.2]) | 14.7% → 13.7% (Δ -1.0 pts [-9.0, +7.0]) |
| LR 1e-3 (batch 32, warmup 50) | 10 (fixed) | 0.447, 0.867 | 16.4% → 13.8% (Δ -2.6 pts [-8.8, +3.2]) | 14.7% → 12.0% (Δ -2.7 pts [-10.3, +5.0]) |
| LR 1e-3 (batch 32, warmup 50) | 15 (mid) | 0.219, 1.142 | 16.4% → 13.4% (Δ -3.0 pts [-9.6, +3.8]) | not scored for this kind |
| LR 1e-3 (batch 32, warmup 50) | 20 (fixed) | 0.094, 1.519 | 16.4% → 20.2% (Δ +3.8 pts [-3.4, +11.0]) | 14.7% → 17.7% (Δ +3.0 pts [-5.3, +11.7]) |
| LR 1e-3 (batch 32, warmup 50) | 25 (mid) | 0.046, 1.794 | 16.4% → 46.0% (Δ +29.6 pts [+20.6, +38.6]) | not scored for this kind |
| LR 1e-3 (batch 32, warmup 50) | 29 (conv) | 0.029, 1.981 | 16.4% → 78.4% (Δ +62.0 pts [+54.0, +69.8]) | 14.7% → 50.3% (Δ +35.7 pts [+24.7, +46.3]) |
| LR 1e-3, batch 8, warmup 50 | 1 (fixed) | 0.929, 0.740 | 16.4% → 13.6% (Δ -2.8 pts [-9.2, +3.6]) | 14.7% → 12.7% (Δ -2.0 pts [-9.7, +5.3]) |
| LR 1e-3, batch 8, warmup 50 | 2 (valopt) | 0.714, 0.707 | 16.4% → 11.8% (Δ -4.6 pts [-11.4, +1.8]) | 14.7% → 15.0% (Δ +0.3 pts [-8.3, +9.0]) |
| LR 1e-3, batch 8, warmup 50 | 3 (fixed) | 0.623, 0.725 | 16.4% → 14.2% (Δ -2.2 pts [-8.8, +4.0]) | 14.7% → 14.7% (Δ +0.0 pts [-8.0, +8.3]) |
| LR 1e-3, batch 8, warmup 50 | 10 (fixed) | 0.194, 1.107 | 16.4% → 13.8% (Δ -2.6 pts [-9.2, +4.0]) | 14.7% → 17.0% (Δ +2.3 pts [-5.3, +9.7]) |
| LR 1e-3, batch 8, warmup 50 | 15 (mid) | 0.088, 1.502 | 16.4% → 28.8% (Δ +12.4 pts [+4.0, +21.0]) | not scored for this kind |
| LR 1e-3, batch 8, warmup 50 | 20 (fixed) | 0.045, 1.769 | 16.4% → 55.0% (Δ +38.6 pts [+29.2, +47.8]) | 14.7% → 47.0% (Δ +32.3 pts [+22.0, +43.0]) |
| LR 1e-3, batch 8, warmup 50 | 24 (conv) | 0.028, 1.956 | 16.4% → 85.4% (Δ +69.0 pts [+61.2, +76.6]) | 14.7% → 74.0% (Δ +59.3 pts [+49.0, +69.3]) |
| LR 1e-3, batch 32, warmup 0 | 1 (fixed) | 0.940, 0.784 | 16.4% → 12.0% (Δ -4.4 pts [-10.4, +1.6]) | 14.7% → 9.7% (Δ -5.0 pts [-12.0, +1.7]) |
| LR 1e-3, batch 32, warmup 0 | 3 (fixed) | 0.749, 0.734 | 16.4% → 13.6% (Δ -2.8 pts [-10.0, +4.0]) | 14.7% → 14.0% (Δ -0.7 pts [-8.7, +8.0]) |
| LR 1e-3, batch 32, warmup 0 | 4 (valopt) | 0.702, 0.730 | 16.4% → 12.8% (Δ -3.6 pts [-10.0, +2.4]) | 14.7% → 9.3% (Δ -5.3 pts [-12.7, +2.0]) |
| LR 1e-3, batch 32, warmup 0 | 10 (fixed) | 0.321, 1.010 | 16.4% → 14.0% (Δ -2.4 pts [-9.2, +4.2]) | 14.7% → 15.0% (Δ +0.3 pts [-7.7, +8.3]) |
| LR 1e-3, batch 32, warmup 0 | 15 (mid) | 0.142, 1.354 | 16.4% → 15.0% (Δ -1.4 pts [-8.0, +5.2]) | not scored for this kind |
| LR 1e-3, batch 32, warmup 0 | 20 (fixed) | 0.065, 1.706 | 16.4% → 29.2% (Δ +12.8 pts [+5.0, +20.6]) | 14.7% → 16.7% (Δ +2.0 pts [-6.3, +10.3]) |
| LR 1e-3, batch 32, warmup 0 | 25 (mid) | 0.034, 1.922 | 16.4% → 65.2% (Δ +48.8 pts [+40.2, +57.4]) | not scored for this kind |
| LR 1e-3, batch 32, warmup 0 | 27 (conv) | 0.028, 2.005 | 16.4% → 78.6% (Δ +62.2 pts [+53.2, +70.6]) | 14.7% → 50.7% (Δ +36.0 pts [+26.0, +45.7]) |
| LR 1e-3, batch 8, warmup 0 | 1 (fixed) | 0.804, 0.723 | 16.4% → 13.4% (Δ -3.0 pts [-9.2, +3.4]) | 14.7% → 10.0% (Δ -4.7 pts [-12.3, +2.7]) |
| LR 1e-3, batch 8, warmup 0 | 2 (valopt) | 0.677, 0.707 | 16.4% → 11.8% (Δ -4.6 pts [-11.4, +2.4]) | 14.7% → 11.3% (Δ -3.3 pts [-10.3, +3.0]) |
| LR 1e-3, batch 8, warmup 0 | 3 (fixed) | 0.579, 0.735 | 16.4% → 15.6% (Δ -0.8 pts [-7.8, +6.0]) | 14.7% → 13.3% (Δ -1.3 pts [-9.0, +6.0]) |
| LR 1e-3, batch 8, warmup 0 | 10 (fixed) | 0.169, 1.149 | 16.4% → 12.6% (Δ -3.8 pts [-10.2, +2.8]) | 14.7% → 17.0% (Δ +2.3 pts [-6.0, +10.7]) |
| LR 1e-3, batch 8, warmup 0 | 15 (mid) | 0.077, 1.538 | 16.4% → 32.4% (Δ +16.0 pts [+8.0, +24.4]) | not scored for this kind |
| LR 1e-3, batch 8, warmup 0 | 20 (fixed) | 0.041, 1.793 | 16.4% → 59.8% (Δ +43.4 pts [+34.8, +52.0]) | 14.7% → 45.3% (Δ +30.7 pts [+20.7, +40.3]) |
| LR 1e-3, batch 8, warmup 0 | 24 (conv) | 0.028, 1.946 | 16.4% → 77.6% (Δ +61.2 pts [+53.2, +68.6]) | 14.7% → 66.3% (Δ +51.7 pts [+40.0, +62.7]) |

## Memorization-onset curves, training template, Variations, all items: every scored point

Intermediate epochs use variation set 1 only and are compared with base set 1 only; all other points use sets 1 to 5.

| arm | epoch (kind) | train loss, validation loss | training template | Eric's P (fixed and full points) |
|---|---|---|---|---|
| LR 1e-6 | 1 (fixed) | 1.289, 1.320 | 14.0% → 12.9% (Δ -1.1 pts [-3.4, +1.2]) | 13.3% → 13.0% (Δ -0.3 pts [-3.3, +2.4]) |
| LR 1e-6 | 3 (fixed) | 1.376, 1.319 | 14.0% → 14.0% (Δ +0.0 pts [-2.4, +2.3]) | 13.3% → 12.8% (Δ -0.5 pts [-3.5, +2.3]) |
| LR 1e-6 | 5 (conv+valopt) | 1.389, 1.317 | 14.0% → 13.3% (Δ -0.7 pts [-3.0, +1.6]) | 13.3% → 13.3% (Δ +0.0 pts [-3.3, +3.3]) |
| LR 3e-6 | 1 (fixed) | 1.289, 1.320 | 14.0% → 13.9% (Δ -0.1 pts [-2.2, +2.1]) | 13.3% → 12.9% (Δ -0.4 pts [-3.5, +2.5]) |
| LR 3e-6 | 3 (fixed) | 1.375, 1.317 | 14.0% → 14.9% (Δ +0.9 pts [-1.5, +3.4]) | 13.3% → 13.1% (Δ -0.3 pts [-3.5, +2.7]) |
| LR 3e-6 | 5 (conv+valopt) | 1.383, 1.310 | 14.0% → 14.2% (Δ +0.2 pts [-2.0, +2.4]) | 13.3% → 13.3% (Δ +0.0 pts [-3.1, +2.8]) |
| LR 1e-5 | 1 (fixed) | 1.289, 1.319 | 14.0% → 13.4% (Δ -0.6 pts [-2.9, +1.6]) | 13.3% → 13.4% (Δ +0.1 pts [-3.1, +3.1]) |
| LR 1e-5 | 3 (fixed) | 1.368, 1.306 | 14.0% → 14.2% (Δ +0.2 pts [-2.0, +2.5]) | 13.3% → 13.7% (Δ +0.3 pts [-3.1, +3.6]) |
| LR 1e-5 | 10 (fixed) | 1.175, 1.101 | 14.0% → 16.7% (Δ +2.7 pts [-0.2, +5.8]) | 13.3% → 15.2% (Δ +1.9 pts [-1.9, +5.5]) |
| LR 1e-5 | 15 (mid) | 0.993, 0.925 | 15.6% → 14.6% (Δ -1.0 pts [-6.6, +4.8]) | not scored for this kind |
| LR 1e-5 | 20 (fixed) | 0.930, 0.859 | 14.0% → 13.9% (Δ -0.1 pts [-4.0, +3.7]) | 13.3% → 14.4% (Δ +1.1 pts [-3.5, +5.6]) |
| LR 1e-5 | 25 (mid+conv+valopt) | 0.898, 0.836 | 14.0% → 12.3% (Δ -1.7 pts [-5.8, +2.3]) | 13.3% → 12.9% (Δ -0.5 pts [-5.1, +4.0]) |
| LR 3e-5 | 1 (fixed) | 1.288, 1.317 | 14.0% → 14.1% (Δ +0.1 pts [-2.1, +2.3]) | 13.3% → 13.7% (Δ +0.3 pts [-2.8, +3.3]) |
| LR 3e-5 | 3 (fixed) | 1.341, 1.260 | 14.0% → 15.2% (Δ +1.2 pts [-1.4, +3.9]) | 13.3% → 14.1% (Δ +0.7 pts [-2.5, +3.9]) |
| LR 3e-5 | 10 (fixed) | 0.886, 0.822 | 14.0% → 12.2% (Δ -1.8 pts [-6.0, +2.4]) | 13.3% → 12.3% (Δ -1.0 pts [-5.4, +3.2]) |
| LR 3e-5 | 15 (mid) | 0.846, 0.792 | 15.6% → 11.2% (Δ -4.4 pts [-10.2, +1.4]) | not scored for this kind |
| LR 3e-5 | 16 (conv+valopt) | 0.854, 0.789 | 14.0% → 11.5% (Δ -2.5 pts [-6.5, +1.4]) | 13.3% → 13.0% (Δ -0.3 pts [-5.1, +4.4]) |
| LR 1e-4 | 1 (fixed) | 1.286, 1.306 | 14.0% → 14.2% (Δ +0.2 pts [-2.0, +2.4]) | 13.3% → 13.0% (Δ -0.3 pts [-3.4, +2.5]) |
| LR 1e-4 | 3 (fixed) | 1.210, 1.051 | 14.0% → 15.9% (Δ +1.9 pts [-1.4, +5.3]) | 13.3% → 14.3% (Δ +0.9 pts [-2.5, +4.5]) |
| LR 1e-4 | 10 (fixed) | 0.805, 0.757 | 14.0% → 10.5% (Δ -3.5 pts [-7.7, +0.6]) | 13.3% → 11.7% (Δ -1.7 pts [-6.7, +3.1]) |
| LR 1e-4 | 15 (mid+valopt) | 0.751, 0.736 | 14.0% → 11.1% (Δ -2.9 pts [-7.2, +1.2]) | 13.3% → 11.5% (Δ -1.8 pts [-6.4, +2.7]) |
| LR 1e-4 | 20 (fixed) | 0.718, 0.742 | 14.0% → 11.2% (Δ -2.8 pts [-6.9, +1.3]) | 13.3% → 10.3% (Δ -3.0 pts [-7.6, +1.4]) |
| LR 1e-4 | 25 (mid) | 0.668, 0.765 | 15.6% → 11.6% (Δ -4.0 pts [-10.0, +2.2]) | not scored for this kind |
| LR 1e-4 | 30 (mid) | 0.630, 0.796 | 15.6% → 13.0% (Δ -2.6 pts [-8.6, +3.8]) | not scored for this kind |
| LR 1e-4 | 35 (mid) | 0.591, 0.820 | 15.6% → 11.2% (Δ -4.4 pts [-11.2, +2.8]) | not scored for this kind |
| LR 1e-4 | 40 (mid+conv) | 0.575, 0.843 | 14.0% → 9.6% (Δ -4.4 pts [-8.5, -0.5]) | 13.3% → 10.6% (Δ -2.7 pts [-7.1, +1.3]) |
| LR 3e-4 | 1 (fixed) | 1.277, 1.265 | 14.0% → 14.8% (Δ +0.8 pts [-1.6, +3.4]) | 13.3% → 13.3% (Δ -0.1 pts [-3.0, +2.8]) |
| LR 3e-4 | 3 (fixed) | 0.953, 0.819 | 14.0% → 10.6% (Δ -3.4 pts [-7.5, +0.7]) | 13.3% → 10.7% (Δ -2.6 pts [-7.3, +1.9]) |
| LR 3e-4 | 7 (valopt) | 0.759, 0.735 | 14.0% → 12.7% (Δ -1.3 pts [-5.6, +2.9]) | 13.3% → 12.9% (Δ -0.5 pts [-5.4, +4.5]) |
| LR 3e-4 | 10 (fixed) | 0.702, 0.744 | 14.0% → 10.8% (Δ -3.2 pts [-7.2, +0.8]) | 13.3% → 11.9% (Δ -1.5 pts [-6.1, +3.3]) |
| LR 3e-4 | 15 (mid) | 0.542, 0.818 | 15.6% → 11.2% (Δ -4.4 pts [-10.0, +1.4]) | not scored for this kind |
| LR 3e-4 | 20 (fixed) | 0.408, 0.957 | 14.0% → 10.3% (Δ -3.7 pts [-7.8, +0.2]) | 13.3% → 11.5% (Δ -1.9 pts [-6.4, +2.5]) |
| LR 3e-4 | 25 (mid) | 0.288, 1.148 | 15.6% → 8.8% (Δ -6.8 pts [-13.0, -0.8]) | not scored for this kind |
| LR 3e-4 | 30 (mid) | 0.207, 1.354 | 15.6% → 9.4% (Δ -6.2 pts [-12.2, -0.2]) | not scored for this kind |
| LR 3e-4 | 35 (mid) | 0.151, 1.490 | 15.6% → 9.4% (Δ -6.2 pts [-12.8, +0.6]) | not scored for this kind |
| LR 3e-4 | 40 (mid) | 0.126, 1.567 | 15.6% → 9.8% (Δ -5.8 pts [-12.2, +0.6]) | not scored for this kind |
| LR 3e-4 | 45 (mid) | 0.111, 1.615 | 15.6% → 9.0% (Δ -6.6 pts [-12.6, -0.6]) | not scored for this kind |
| LR 3e-4 | 50 (fixed+cap) | 0.110, 1.624 | 14.0% → 9.5% (Δ -4.5 pts [-8.4, -0.7]) | 13.3% → 10.0% (Δ -3.3 pts [-8.0, +1.2]) |
| LR 1e-3 (batch 32, warmup 50) | 1 (fixed) | 1.237, 1.093 | 14.0% → 15.2% (Δ +1.2 pts [-1.8, +4.1]) | 13.3% → 14.4% (Δ +1.1 pts [-2.2, +4.4]) |
| LR 1e-3 (batch 32, warmup 50) | 3 (fixed) | 0.836, 0.761 | 14.0% → 11.1% (Δ -2.9 pts [-7.0, +1.1]) | 13.3% → 11.0% (Δ -2.3 pts [-6.9, +2.3]) |
| LR 1e-3 (batch 32, warmup 50) | 6 (valopt) | 0.697, 0.733 | 14.0% → 12.2% (Δ -1.8 pts [-5.8, +2.2]) | 13.3% → 11.1% (Δ -2.2 pts [-6.9, +2.3]) |
| LR 1e-3 (batch 32, warmup 50) | 10 (fixed) | 0.447, 0.867 | 14.0% → 11.4% (Δ -2.6 pts [-6.7, +1.4]) | 13.3% → 12.2% (Δ -1.1 pts [-5.7, +3.3]) |
| LR 1e-3 (batch 32, warmup 50) | 15 (mid) | 0.219, 1.142 | 15.6% → 10.2% (Δ -5.4 pts [-11.4, +0.6]) | not scored for this kind |
| LR 1e-3 (batch 32, warmup 50) | 20 (fixed) | 0.094, 1.519 | 14.0% → 12.0% (Δ -2.0 pts [-6.2, +2.2]) | 13.3% → 10.8% (Δ -2.5 pts [-7.0, +1.9]) |
| LR 1e-3 (batch 32, warmup 50) | 25 (mid) | 0.046, 1.794 | 15.6% → 11.4% (Δ -4.2 pts [-9.6, +1.4]) | not scored for this kind |
| LR 1e-3 (batch 32, warmup 50) | 29 (conv) | 0.029, 1.981 | 14.0% → 12.1% (Δ -1.9 pts [-6.1, +2.4]) | 13.3% → 11.4% (Δ -1.9 pts [-6.5, +2.3]) |
| LR 1e-3, batch 8, warmup 50 | 1 (fixed) | 0.929, 0.740 | 14.0% → 10.2% (Δ -3.8 pts [-7.8, +0.2]) | 13.3% → 11.6% (Δ -1.7 pts [-6.3, +2.6]) |
| LR 1e-3, batch 8, warmup 50 | 2 (valopt) | 0.714, 0.707 | 14.0% → 10.2% (Δ -3.8 pts [-8.0, +0.3]) | 13.3% → 11.1% (Δ -2.2 pts [-7.1, +2.5]) |
| LR 1e-3, batch 8, warmup 50 | 3 (fixed) | 0.623, 0.725 | 14.0% → 11.7% (Δ -2.3 pts [-6.8, +2.1]) | 13.3% → 12.5% (Δ -0.9 pts [-5.6, +4.0]) |
| LR 1e-3, batch 8, warmup 50 | 10 (fixed) | 0.194, 1.107 | 14.0% → 11.8% (Δ -2.2 pts [-6.4, +1.8]) | 13.3% → 12.2% (Δ -1.1 pts [-5.5, +3.1]) |
| LR 1e-3, batch 8, warmup 50 | 15 (mid) | 0.088, 1.502 | 15.6% → 16.2% (Δ +0.6 pts [-5.6, +7.0]) | not scored for this kind |
| LR 1e-3, batch 8, warmup 50 | 20 (fixed) | 0.045, 1.769 | 14.0% → 14.8% (Δ +0.8 pts [-3.7, +5.5]) | 13.3% → 13.3% (Δ +0.0 pts [-4.5, +4.5]) |
| LR 1e-3, batch 8, warmup 50 | 24 (conv) | 0.028, 1.956 | 14.0% → 16.7% (Δ +2.7 pts [-1.9, +7.4]) | 13.3% → 15.0% (Δ +1.7 pts [-3.5, +6.7]) |
| LR 1e-3, batch 32, warmup 0 | 1 (fixed) | 0.940, 0.784 | 14.0% → 10.2% (Δ -3.8 pts [-7.8, +0.1]) | 13.3% → 9.5% (Δ -3.9 pts [-8.3, +0.4]) |
| LR 1e-3, batch 32, warmup 0 | 3 (fixed) | 0.749, 0.734 | 14.0% → 10.2% (Δ -3.8 pts [-8.0, +0.3]) | 13.3% → 11.4% (Δ -1.9 pts [-6.5, +2.7]) |
| LR 1e-3, batch 32, warmup 0 | 4 (valopt) | 0.702, 0.730 | 14.0% → 11.2% (Δ -2.8 pts [-6.8, +1.0]) | 13.3% → 12.3% (Δ -1.0 pts [-5.9, +3.7]) |
| LR 1e-3, batch 32, warmup 0 | 10 (fixed) | 0.321, 1.010 | 14.0% → 11.6% (Δ -2.4 pts [-6.6, +1.6]) | 13.3% → 11.5% (Δ -1.8 pts [-6.5, +2.7]) |
| LR 1e-3, batch 32, warmup 0 | 15 (mid) | 0.142, 1.354 | 15.6% → 9.8% (Δ -5.8 pts [-11.6, +0.0]) | not scored for this kind |
| LR 1e-3, batch 32, warmup 0 | 20 (fixed) | 0.065, 1.706 | 14.0% → 10.4% (Δ -3.6 pts [-7.4, +0.2]) | 13.3% → 11.4% (Δ -1.9 pts [-6.5, +2.5]) |
| LR 1e-3, batch 32, warmup 0 | 25 (mid) | 0.034, 1.922 | 15.6% → 11.6% (Δ -4.0 pts [-10.6, +2.8]) | not scored for this kind |
| LR 1e-3, batch 32, warmup 0 | 27 (conv) | 0.028, 2.005 | 14.0% → 13.8% (Δ -0.2 pts [-4.6, +4.2]) | 13.3% → 12.1% (Δ -1.3 pts [-5.9, +3.3]) |
| LR 1e-3, batch 8, warmup 0 | 1 (fixed) | 0.804, 0.723 | 14.0% → 9.6% (Δ -4.4 pts [-8.6, -0.4]) | 13.3% → 11.6% (Δ -1.7 pts [-6.8, +3.1]) |
| LR 1e-3, batch 8, warmup 0 | 2 (valopt) | 0.677, 0.707 | 14.0% → 10.5% (Δ -3.5 pts [-7.8, +0.6]) | 13.3% → 11.5% (Δ -1.8 pts [-6.3, +2.9]) |
| LR 1e-3, batch 8, warmup 0 | 3 (fixed) | 0.579, 0.735 | 14.0% → 12.7% (Δ -1.3 pts [-5.4, +2.7]) | 13.3% → 12.2% (Δ -1.1 pts [-5.8, +3.5]) |
| LR 1e-3, batch 8, warmup 0 | 10 (fixed) | 0.169, 1.149 | 14.0% → 11.7% (Δ -2.3 pts [-6.4, +1.6]) | 13.3% → 12.1% (Δ -1.2 pts [-5.3, +2.8]) |
| LR 1e-3, batch 8, warmup 0 | 15 (mid) | 0.077, 1.538 | 15.6% → 11.4% (Δ -4.2 pts [-9.8, +1.2]) | not scored for this kind |
| LR 1e-3, batch 8, warmup 0 | 20 (fixed) | 0.041, 1.793 | 14.0% → 14.2% (Δ +0.2 pts [-4.3, +4.6]) | 13.3% → 13.5% (Δ +0.1 pts [-4.6, +5.0]) |
| LR 1e-3, batch 8, warmup 0 | 24 (conv) | 0.028, 1.946 | 14.0% → 16.5% (Δ +2.5 pts [-2.0, +7.3]) | 13.3% → 14.3% (Δ +0.9 pts [-3.9, +5.5]) |

