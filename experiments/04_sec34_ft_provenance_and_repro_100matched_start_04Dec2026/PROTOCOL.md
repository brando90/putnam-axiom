# Folder 04 — PROTOCOL (LOCKED before any expensive run)

This file freezes the protocol before any LLM-budget-spending run begins.
It is written PRIOR to seeing any results of a new fine-tune. Any deviation observed
during execution is documented in the results report, not by editing this file.
The historical forensic findings in `RESULTS_sec34_ft_recovery.md` are evidence about
the 2025 claim. They are not an edit of this protocol.

## Scientific question (locked)

Does a fine-tune of `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B` on the 522 original Putnam-AXIOM problems and their solutions, in the design the authors described to reviewers, improve accuracy more on the 100 matched originals than on the 100 matched variations?

Operational criterion, in this order. A later row is not a substitute for an earlier one.

1. Exact numerical reproduction: the four counts are 23/100, 12/100, 80/100, and 33/100 on the same item ids, one sample, seed recorded.
2. Approximate numerical reproduction: each of the four accuracies is within 8 percentage points of the published value, and the gap (defined below) is within 10 percentage points of 36.
3. Directional scientific replication: variation accuracy rises, the gain on originals is larger than the gain on variations, and the gap is positive.
4. Otherwise the reproduction failed, or it is inconclusive if the run did not finish.

The historical question (which configuration produced the published numbers) is not answered by a successful reproduction.

## Locked parameters

- Model: `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B`. No substitute if this model fails to download.
- Training file: `data/Putnam_AXIOM_Original_v3.json`, SHA-256 `b763cba941864a53557d603634dd519f2f9edb9eda342fe9cf4826b67da3d00b`, 522 rows. The run must pass `--historical-train-on-all-522` because those 522 include the 100 scored originals.
- Scored originals: `data/Putnam-AXIOM_Variations_v4/original.json`, 100 rows, SHA-256 `71f5cb5e29d1d8c92e8400ac1a31b64c52a2db486cc7bb2fe92dcb4c77805ef1`.
- Scored variations: snapshot `variation == 1` of `data/Putnam-AXIOM_Variations_v4/test.json`, 100 rows. Not a mean over the five snapshots. The May 13, 2025 harness change pinned snapshot 1. The paper's main table is a five-trial mean; this protocol does not mix that mean into the after-training number.
- Amendment, 12-04-2026, before any training, after the Discord read. The primary candidate is L, not A. Eric Chen said on May 29, 2025 that the rebuttal run was LoRA with full-text next-token loss, and that the words "full-parameter" were his typo. The March 30 script is that objective: LoRA r=8, alpha=32, dropout 0.1, `q_proj` and `v_proj`, learning rate 2e-4, 10 epochs, batch 2, accumulation 4, max length 2003, fp16, no prompt mask. Candidate L trains that for 10 epochs and saves every epoch. Epoch 5 is kept because the rebuttal text says 5. Neither epoch is chosen by the eval score. Do not extend past 10 epochs to chase 80%.
- Candidate M is the contrast: the same LoRA and 10 epochs, with labels before the solution set to -100. Eric said this prompt-masked objective, tried in May and June 2025, scored about 25% on originals and about 10% on variations, and he named the 10% figure for Qwen2.5-Math-7B-Instruct, not for the 7B distill model. M exists so the loss, not a search over hyperparameters, is the comparison.
- Candidates A (5-epoch full, lr 1e-5), B (5-epoch LoRA, full-text), C (same as L), and D (20-epoch full, lr 1e-5) stay available and are not the first run. Run L, and run M on the same machine after L's base evaluation exists. Do not launch A or D until L and M have a recorded base evaluation.
- LoRA, when selected: r=8, alpha=32, dropout 0.1, target modules `q_proj` and `v_proj`. The script must abort if any non-LoRA parameter has `requires_grad`.
- Full-parameter, when selected: the script must abort unless every parameter has `requires_grad` and no LoRA parameter exists.
- Training prompt: problem plus solution, no few-shot block. Loss: causal language modeling on that text. Padding labels are -100.
- Evaluation prompt: harness description, four few-shot samples from `list_fewshot_samples`, then `Problem:\n...\n\nSolution:`. Temperature 0.9, top-p 0.95, max 2048 tokens, stop string `Problem:\n`. Three seeds: 0, 1, 2. Report the mean and the seed-to-seed range. The historical script set the harness seeds to None and did not pass a sampling seed; fixing seeds here is a deliberate deviation so the interval is estimable.
- Grader: `process_results` in `src/lm_evaluation_harness/tasks/putnam_axiom/utils.py`.
- Tensor parallel default 1. The May 27 eval script sets 4. Using 1 for a 7B model is a documented deviation, not a search.
- Cells: 1 model × 2 splits × 2 conditions (before, after) × 3 seeds = 12 generations of 100 items. Every cell stays in the denominator if it fails.
- Gap = (original after − original before) − (variation after − variation before), in percentage points, paired on problem id. 95% interval: paired bootstrap, 10,000 resamples of problem ids, seed 0. Null for the p-value: gap = 0. The interval does not cover training-seed noise beyond the three declared seeds.
- Do not choose the checkpoint, seed, prompt, or grader by which one lands nearest 80 and 33.

## Scale verification (no further normalization)

Accuracies are percents out of 100 items, already on a 0–100 scale. Do not divide again. The gap is a difference of those percents.

## Verified data layout

Training rows use `id` like `1938_1` and fields `problem`, `solution`. Matched originals use separate `year` and `id`; the join key is `{year}_{id}`. Variation rows add `variation` in `1..5`. Confirmed 12-04-2026: 100/100 matched originals are verbatim in the 522, including solutions. Three variation texts are verbatim copies of training problems (`1938_11` snapshot 2, `1939_6_i` snapshot 5, `1970_A6` snapshot 1). Few-shot items `1965_A1`, `1965_A2`, and `1965_B1` are inside the 100 scored originals. `1965_B3` is in the 522 and not in the 100.

## Pre-conditions for run

A CUDA GPU, `CUDA_VISIBLE_DEVICES` set to devices the operator may use, and the packages in `expt_v1/requirements-gpu.txt`. No API key. The audit machine on 12-04-2026 had no GPU and did not satisfy this section.

## Estimated wall-clock

Not measured. From the step count only: candidate A at world size 1 is 325 optimizer steps; at world size 2 it is 160. A 7B full-parameter fp16 step with sequence length 2003 is on the order of seconds per step on one 80 GB GPU, and slower under the historical ZeRO-3 CPU offload. Evaluation of 100 prompts at up to 2048 tokens is a separate job, twelve times for the locked cell list. Treat a single A100-80GB as a one-day job for candidate A plus the twelve evals, and do not treat that as a measurement.

## Pass/fail / abort rules

The smoke test is `--plan`, which must print the hold-out acknowledgement and must refuse to plan when the flag is absent. A passing plan does not complete the study. Abort training if the gradient mask check fails. An aborted or unfinished eval keeps its cells in the denominator.

## Identity / contact crib (verified)

GitHub repository `brando90/putnam-axiom`, confirmed by `git remote` in this checkout. The training commits are authored by Eric Chen (`3ricme`). This protocol does not authorize contacting him.
