# PREREG — SNAP GPU run of candidates L and M (12-04-2026)

**As of:** 12-04-2026 ~16:20 PST. Written and committed BEFORE any training or evaluation output of this run existed. Author: Grok Bot executor (for Brando Miranda). Extends the locked `PROTOCOL.md`; where they differ, `PROTOCOL.md` wins except for the explicitly listed additions below.

## Runs (fixed list, no additions chosen after seeing results)

| Cell | Weights | Notes |
|---|---|---|
| base | `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B` (HF revision recorded in `run_manifest.json`) | before-training reference for every gap |
| L-ep5 | candidate L adapter, end of epoch 5 (the checkpoint whose `trainer_state.json` epoch is 5.0) | rebuttal says 5 epochs; prespecified, not chosen by score |
| L-ep10 | candidate L adapter, end of epoch 10 (`final`) | March 30 script length |
| M-ep10 | candidate M adapter, end of epoch 10 (`final`) | prompt-masked contrast |

Each cell: 100 matched originals + 100 variations (snapshot 1), decoding seeds 0, 1, 2, temperature 0.9, top-p 0.95, max 2048 new tokens, stop `Problem:\n`, grader `process_results` (harness `utils.py`). vLLM serves adapters with `LoRARequest` (no merge). Training seed 0, one training run per candidate (training-seed noise not covered; stated as a limitation).

## Primary estimand and statistics

- Accuracy per cell = mean over the 3 decoding seeds of (correct/100). Report the 3 per-seed values and raw counts.
- 95% CI for an accuracy: bootstrap over the 100 problem ids (10,000 draws, seed 0) of the per-item seed-mean correctness.
- Gap = (orig_after − orig_before) − (var_after − var_before), paired by problem id (`{year}_{id}`), per-item seed means. 95% CI: paired bootstrap over problem ids, 10,000 draws, seed 0; two-sided bootstrap p for H0: gap = 0.
- Primary reproduction cell: **L-ep5** vs base (rebuttal epoch count). L-ep10 is the secondary (script length). Both are reported regardless of which is closer to 80/33.

## Criteria (from PROTOCOL.md, applied to L-ep5 first, then L-ep10)

1. Exact numerical reproduction: 23/12/80/33 counts on the same ids (a seed-mean will rarely be an integer; report whether any single seed hits all four).
2. Approximate numerical reproduction: each of the four accuracies within 8 pp of published AND gap within 10 pp of 36.
3. Directional scientific replication: variation accuracy rises (var_after − var_before > 0), original gain > variation gain, and gap > 0 with the 95% CI lower bound > 0. (If gap > 0 but the CI includes 0, call it "directional, not statistically supported".)
4. Otherwise failed; inconclusive if a cell did not finish (failed cells stay in the denominator).

Baseline check: if base orig or base var differs from 23% / 12% by more than 10 pp, flag the evaluation pipeline before interpreting after-training numbers.

## Objective question (L vs M), prespecified

"Full-text vs prompt-masked objective explains 80 vs ~25" is SUPPORTED if: orig accuracy of L-ep10 − M-ep10 > 0 with a paired-bootstrap 95% CI excluding 0, AND M-ep10 original accuracy is ≤ 40% while L-ep10 (or L-ep5) original accuracy is ≥ 60%. PARTIAL if the difference is positive and CI excludes 0 but the thresholds are not both met. NOT SUPPORTED otherwise. Same comparison reported for variations.

## Forbidden

No checkpoint, seed, prompt, grader or hyperparameter selection by closeness to 80/33. No training past 10 epochs. Documented deviations allowed only for feasibility (e.g. gradient checkpointing on OOM — does not change the objective) and must be listed in the results.
