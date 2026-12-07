# PREREG AMENDMENT 02 — 7B LoRA trained to loss convergence (12-04-2026)

**As of:** 12-04-2026 ~17:10 PST. Written and committed BEFORE any 7B training step ran (the 16:05 PST launch OOMed at model load because another user took the GPUs; no 7B checkpoint or 7B eval exists). Requested by Brando via AGI 12-04-2026 ("trained to loss convergence"; Eric Chen: "we trained to loss convergence"). Amends `PREREG_snap_run_04Dec2026.md`; everything not changed here still applies.

## Change

Candidates L and M (10 fixed epochs) are replaced as the primary 7B runs by **LC** and **MC**: identical model (`deepseek-ai/DeepSeek-R1-Distill-Qwen-7B`), data (all 522 originals), LoRA (r 8, alpha 32, dropout 0.1, `q_proj`/`v_proj`), lr 2e-4, linear decay with no warmup over the 50-epoch cap, per-device batch 2 × accumulation 4 (1 GPU, effective 8), max length 2003, fp16, seed 0. LC = full-text next-token loss; MC = prompt-masked (loss on solution tokens only). Implemented in `expt_v1/scripts/train_sft.py` (`ConvergenceStop`).

## Stopping rule (fixed now, train loss only)

- Smoothed train loss = mean of the per-step training losses within an epoch (`logging_steps=1`).
- Stop at the end of epoch *e* if (a) the epoch-mean loss ≤ 0.03, or (b) the relative improvement (prev − cur)/prev < 1% for 2 consecutive epochs.
- Cap: 50 epochs (end of epoch 50 if neither fires). A checkpoint is saved every epoch. The decision and all epoch means are written to `stop_decision.json`.
- Note: the learning-rate schedule is defined over the 50-epoch cap, so an early stop happens at a non-zero learning rate. Documented, not tuned.

## Evaluation cells

| Cell | Checkpoint | Role |
|---|---|---|
| LC-conv | LC at the stopping epoch (`final`) | primary |
| LC-ep5 | LC end of epoch 5 | secondary (rebuttal says 5 epochs) |
| MC-conv | MC at the stopping epoch | primary contrast |
| MC-ep5 | MC end of epoch 5 | secondary |

Base = the 7B `base` cell. Same prompts, decoding (T 0.9, top-p 0.95, max 2048, stop `Problem:\n`), seeds 0/1/2, grader, paired bootstrap (10,000 draws over problem ids, seed 0) for accuracies, gains and the gap, and exact McNemar on seed-majority correctness as a secondary paired test. PREREG criteria 1–3 apply to LC-conv first. The objective question (full-text vs prompt-masked explains ~80 vs ~25) uses LC-conv vs MC-conv with the PREREG thresholds (L ≥ 60% and M ≤ 40% on originals, paired CI of the difference excluding 0).

## Forbidden (unchanged)

No checkpoint, seed, prompt, grader, stopping threshold or hyperparameter chosen by eval score. The 10-epoch L/M cells are dropped from the plan (never run), not hidden.
