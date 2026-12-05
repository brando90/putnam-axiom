# Section 3.4 fine-tune: what the record supports (12-04-2026)

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/cursor/sec34-ft-recovery-a3fd/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/RESULTS_sec34_ft_recovery.md>

**TLDR:** Eric Chen said the rebuttal run was LoRA next-token training of the 7B model. A real LoRA checkpoint of his was then found on SNAP, but it is the 14B model, trained about 50 epochs to a loss of 0.021 on March 31, 2025, and its log has no accuracy. It is not yet the 80/33 run. The slide stays in backup.

## A09 verdict and A10 interim (12-05-2026, as of ~10:35 PT; Grok Bot for Brando)

**Priority question, answered separately.**
- *Does the scientific conclusion hold?* Partly. Fine-tuning to convergence on the 522 originals does memorize them: big gain on originals,
  flat variations, at 7B and 14B (A04/A05/A06). Ours reaches 56 at 7B and 59 at 14B; Eric's ckpt-800 reaches 76. Variations stay at about 10,
  so variations do expose the memorization. This inflation is confirmed in the training-template prompt. Whether it also appears in Eric's exact Apr 1 2025
  eval pipeline (A10 arm P) is PENDING a clean rescore. The first P numbers were WITHDRAWN at 10:48 PT, because some A10 files were truncated
  mid-write (commit 62f83da). Under the paper's 4-shot harness prompt, the models lose accuracy on both splits.
- *Do 23 -> 80 and 12 -> 33 reproduce?* No. The 80/33 checkpoint and its second-round training settings are unrecoverable (Eric: folder emptied
  around Aug 2025). Base 7B in Eric's pipeline gives 15.4 (CI 12.2 to 18.6) in his hands vs the paper's 23, and ours is pending the clean A10 rescore. Nothing we have scored reaches 33 on variations in any format.

**A09 (LR sweep in Eric's schedule; commit bb65ad7; runner fix 3ef06a6).** 7B L, warmup 50, cosine, effective batch 32, seed 42, 160 steps.
That is 17 steps per epoch, so "epoch 10" = checkpoint-160 = 9.41 epochs; epochs 1 and 3 are checkpoint-17 and checkpoint-51.
Cells are originals / variations (3 seeds, snapshot 1). Gains are vs base in the same format, with 95% paired-bootstrap CIs.
Probe = MATH-500 200, greedy, 4096 tokens; base 68.0.
| arm | ep | harness O / V | harness gain O [CI] | gain V [CI] | med tok | train-fmt O / V | train gain O [CI] | probe | probe diff [CI] |
|---|---|---|---|---|---|---|---|---|---|
| base | - | 21.7 / 17.3 | - | - | 2048 | 15.7 / 12.3 | - | 68.0 | - |
| LR 0 (no-op) | 1 | 23.7 / 15.7 | +2.0 [-3.0, 7.0] | -1.7 [-6.0, 2.3] | 2048 | 15.0 / 13.3 | -0.7 [-4.0, 2.7] | 67.5 | -0.5 [-4.5, 3.5] |
| 1e-5 | 1 | 19.0 / 16.0 | -2.7 [-7.0, 1.7] | -1.3 [-5.7, 3.0] | 2048 | 17.7 / 12.7 | +2.0 [-2.3, 6.7] | 71.0 | +3.0 [-1.5, 7.5] |
| 1e-5 | 3 | 23.7 / 16.0 | +2.0 [-2.7, 7.0] | -1.3 [-5.7, 3.3] | 2048 | 15.3 / 15.3 | -0.3 [-4.3, 4.0] | 71.0 | +3.0 [-1.5, 7.5] |
| 1e-5 | 10 | 23.3 / 15.7 | +1.7 [-3.3, 7.0] | -1.7 [-6.7, 3.3] | 1016 | 19.0 / 14.7 | +3.3 [-2.3, 9.3] | 72.0 | +4.0 [0.0, 8.0] |
| 5e-5 | 1 | 22.3 / 14.7 | +0.7 [-3.7, 5.3] | -2.7 [-6.3, 1.0] | 2048 | 16.7 / 15.0 | +1.0 [-3.3, 5.3] | 74.0 | +6.0 [1.5, 11.0] |
| 5e-5 | 3 | 28.0 / 14.7 | +6.3 [0.3, 12.7] | -2.7 [-7.7, 2.0] | 687 | 20.3 / 18.7 | +4.7 [-0.3, 9.7] | 72.5 | +4.5 [-0.5, 9.5] |
| 5e-5 | 10 | 11.3 / 6.0 | -10.3 [-16.0, -4.7] | -11.3 [-17.3, -5.3] | 281 | 14.7 / 10.3 | -1.0 [-6.3, 4.3] | 72.0 | +4.0 [-0.5, 8.5] |
| 2e-4 | 1 | 22.0 / 15.0 | +0.3 [-3.7, 4.3] | -2.3 [-6.3, 1.3] | 2047 | 19.0 / 13.7 | +3.3 [-0.7, 7.7] | 70.0 | +2.0 [-2.5, 6.5] |
| 2e-4 | 3 | 11.0 / 6.3 | -10.7 [-16.7, -5.0] | -11.0 [-16.3, -6.0] | 282 | 10.0 / 12.7 | -5.7 [-10.7, -0.3] | 70.5 | +2.5 [-2.5, 7.5] |
| 2e-4 | 10 | 8.3 / 7.3 | -13.3 [-19.7, -7.3] | -10.0 [-15.7, -4.7] | 302 | 11.0 / 11.0 | -4.7 [-10.3, 1.3] | 66.0 | -2.0 [-7.5, 3.5] |
Decision rules as preregistered:
1. No-op sanity: PASS. Every no-op CI includes 0: both formats, both splits, and the probe. (The A10 arm-P no-op check is pending the clean rescore.)
2. "LR-driven forgetting": NOT SUPPORTED. LR 2e-4 at epoch 1 does not drop (+0.3), and no probe cell drops.
3. "Target/format-driven" (all three LRs short-output and dropping by epoch 3): NOT SUPPORTED as written. LR 1e-5 is still in long-output mode at epoch 3 (median 2048).
4. Verdict: MIXED.
Reading (revised after the Cursor QA pass, 12-05 ~10:50 PT):
- No probe cell drops significantly. The lowest is 2e-4 at epoch 10: -2.0 [-7.5, 3.5]. So there is no evidence of general forgetting, though
  a small loss cannot be ruled out.
- Every significant harness drop sits in the fully short-output regime: medians 281 to 302 tokens, truncation 5% or less. That covers 2e-4 at
  epochs 3 and 10, and 5e-5 at epoch 10. The one intermediate-length cell (5e-5 at epoch 3, median 687) instead rises.
- Reaching that regime depends on LR x steps. At 1e-5 the outputs start to shorten by epoch 10 (median 1016, truncation 43%), with no
  significant change in accuracy or memorization.
- So the drop looks like a dose-dependent style or format capture on the Putnam prompt, not detectable capability loss, and not a "learning
  rate too big" artifact.
- The 5e-5 epoch-3 originals-only gain (+6.3 [0.3, 12.7], gap +9.0 [1.3, 17.0]) is one of 18 tested cells and was not a preregistered
  hypothesis, so treat it as exploratory.

**A10 interim (commit 3ef06a6, before any score).** Eric's exact pipeline, pinned. The prompts are byte-identical to the ones Eric logged
(100/100). Merged fp16 models, 3 seeds; P uses all 5 variation sets. Full table: `expt_v1/results/a10/ANALYSIS_A10.md`. ARM-P NUMBERS WITHDRAWN (10:48 PT, commit 62f83da): an autostash during a 10:37 git pull rewrote result files that were still being
written. All P cells are being rescored with atomic writes (tmp file + rename); no P number is quoted until the rescore lands.
R4 (harness version): pre-fix (157ba840) vs post-fix (4137e44) task code gives IDENTICAL outputs and scores, a difference of exactly 0.0 on
every cell. Checked at 10:49 PT: these cells (base 7B, L converged, M converged) come from files that pass gzip -t, have complete
row counts (1800 / 600 / 1800) and were last written 09:36 to 10:10 PT, before the 10:37 incident. They are intact. The version change does not explain any of the gap. R5 (0-shot raw vs 4-shot) is the live format effect. The 14B, ck800, L epoch
sweep and remaining A09 rows are still running (GPUs 3 to 7).

**Harness diff, pre-fix vs post-fix (from code and confirmed empirically).** Prompt text, few-shot items, doc_to_text, stop sequence, last-\boxed
extraction, fallback regex (only a trailing comma was reformatted) and is_equiv are unchanged. What changed: the data source moved from local
JSON to the HF dataset ICML-2025-522, and the variation set went from random 1..5 per run to fixed set 1. Brando's harness commits (Nov 26 to
Dec 5 2024, incl. "fixed the random comma") predate 157ba840. We found no Rylan-authored commit in any clone reachable from the box.

**Git archaeology.** 41ab6b4 (Mar 30 2025) exists. It holds the round-1 recipe: 7B LoRA r8, LR 2e-4, 10 epochs, batch 8, linear schedule,
`Question:` prompt, pad=eos so EOS is masked. 0a376c1 (Mar 31) is the ADDITIONAL_TUNING script: it saves `lora_finetuned_ADDITIONAL_TUNING_*`
and merges to `merged_ADDITIONAL_TUNING_*`, with LR 2e-4, cosine_with_restarts, warmup 50, effective batch 32, 10 epochs and a `Problem:`
prompt. As committed, though, it names the 14B model and has the "continue from saved LoRA" block commented out, so it does not pin the 7B
second round. No `merged_FINAL_FT`, no weights and no logs exist anywhere. A two-round rebuild (41ab6b4, then 0a376c1 on the same adapter) is
possible as a new amendment (A11, not run).

## Final verdict, SNAP runs (12-04-2026, as of ~22:40 PT; Grok Bot for Brando)

This section replaces the older "Objective B: no 7B number" text further down, which predates the GPU runs. All runs use 100
originals plus 100 matched variations (snapshot 1 unless stated), 3 seeds, T 0.9, top-p 0.95, max 2048 tokens, paired bootstrap over
problem ids (10,000 draws), and exact McNemar. Every number comes from `expt_v1/results/snap_eval_04Dec2026/ANALYSIS_*.json`. Each
evaluation was preregistered (amendments 01-08) before it ran. "harness" = the paper's 4-shot prompt. "train format" = Eric's March 31
training template, cut at "Solution:".

**Eric's recovered 14B LoRA (ckpt-800, 50 epochs, loss 0.021).** Originals / variations, then gains vs the 14B base in the same setting:
| Setting | Base | ckpt-800 | Gain orig [CI] | Gain var [CI] | Gap [CI] |
|---|---|---|---|---|---|
| harness, our render (A01) | 25.7 / 19.0 | 11.3 / 12.7 | -14.3 [-21.3, -7.7] | -6.3 | -8.0 [-16.0, 0.3] |
| harness, exact lm-eval-fork render, T 0.9 = Eric's driver (A07) | 26.0 / 22.3 | 10.3 / 11.0 | -15.7 [-21.0, -10.7] | -11.3 | -4.3 [-9.3, 0.7] |
| exact fork render, greedy YAML settings (A08) | 32.0 / 26.0 | 7.0 / 13.7 | -25.0 [-33.7, -16.7] | -12.3 | -12.7 [-22.7, -3.0] |
| train format (A04) | 14.0 / 8.7 | **76.3 / 10.3** | **+62.3 [54.7, 69.7]** | +1.7 [-3.0, 6.3] | **+60.7 [52.7, 68.3]** |
| train format, snapshots 2-5 (A06) | 13.0-15.3 / 9.0-10.3 | 75.0-76.7 / 8.7-11.7 | +60.0 to +63.7 | -0.7 to +1.3 | +58.7 to +64.0 |

ckpt-700 behaves the same as ckpt-800 (train format 74.3 / 10.3; A07 9.3 / 8.3). The mean over all 5 snapshots in train format is 10.1 on
variations. Eric's driver (`src/lm_harness_eval.py` @0a376c1) overrides the fork YAML's greedy setting with T 0.9 / top-p 0.95 / 2048 tokens.

**Independent 7B reproduction (LoRA r8/a32 on q,v, LR 2e-4, all 522 originals, trained to the preregistered stop rule).** L = full-text
loss, stopped at epoch 49 (relative-improvement rule, loss 0.035). M = prompt-masked loss, stopped at epoch 34 (loss 0.026 <= 0.03).
7B base: harness 21.7 / 17.3, train format 15.7 / 12.3.
| Cell | harness orig / var | harness gap [CI] | train-format orig / var | train-format gain orig [CI] | train-format gap [CI] |
|---|---|---|---|---|---|
| L converged | 11.0 / 10.0 | -3.3 [-10.0, 3.3] | **56.3 / 10.3** | **+40.7 [32.3, 49.0]** | **+42.7 [33.7, 52.0]** |
| M converged | 7.3 / 10.3 | -7.3 [-14.7, -0.3] | 40.7 / 9.3 | +25.0 [16.3, 33.7] | +28.0 [19.0, 37.3] |
| L epoch 5 | 11.0 / 7.3 (A05 sweep cell LC-e5; the A02 pipeline cell LC-ep5 scored the same checkpoint-330 at 10.7 / 8.0, gap -1.7) | -0.7 [-7.3, 6.0] | 13.7 / 10.0 | -2.0 [-7.3, 3.3] | +0.3 |
| M epoch 5 | 9.3 / 8.7 | -3.7 | 11.7 / 12.0 | -4.0 | -3.7 |
Epoch sweep (A05; epochs 1-8 and 10, reported in full in `ANALYSIS_SWEEP_*`): every L and M epoch 1-10 in harness format is 8-13% on
originals (gains -8 to -13, CIs exclude 0, gaps' CIs include 0). In train format every epoch 1-10 is 11.7-15.7% with gains whose CIs
include 0. The memorization signal appears only at convergence. L minus M on originals: train format +15.7 [8.0, 23.7], harness
+3.7 [0.3, 7.3]. Both are PARTIAL under the preregistered rule (L 56.3 < 60, M 40.7 > 40).

**Size sweep, 1.5B L** (stopped at epoch 45, the loss plateaued at 0.331 and never fit the data): base 5.7 / 3.3 (harness), 5.0 / 4.7 (train format).
Converged: 3.7 / 4.0 harness, 7.7 / 6.0 train format. The only gap CI that excludes 0 across epochs 1-10 and conv is negative (harness epoch 6, -3.7). No memorization.
**Size sweep, 14B L** (same recipe; stopped at epoch 23, loss 0.029 <= 0.03; base = the 14B base cells E14-base / E14T-base): converged harness 13.7 / 10.3 vs base 25.7 / 19.0 (gain orig -12.0 [-19.0, -5.3], var -8.7, gap -3.3 [-12.0, 5.3]); converged train format **59.3 / 10.3** vs base 14.0 / 8.7 (gain orig **+45.3 [37.0, 53.7]**, var +1.7 [-2.7, 6.0], gap **+43.7 [35.3, 52.0]**). Epochs 1-10: harness 8.0-15.3 on originals (every gain CI excludes 0); train format 12.7-17.0 (no originals gain CI excludes 0). Same pattern as Eric's ckpt-800 and our 7B L (`ANALYSIS_SIZE_L14B_*.json`).

**Amendment 08 complete.** Greedy with the fork's settings on snapshots 2-5 (seed 0): ckpt-800 originals 7-9 vs base 30-33, variations 8-12 vs base 20-27; ckpt-700 (3 seeds) 6.3 / 12.7 vs base 32.0 / 26.0. No snapshot is near 33.

**Verdicts against the preregistered criteria.**
- Primary (7B L converged vs base, harness): FAILED. Accuracy falls on both splits and the gap CI includes 0.
- Train format (A05): approximate reproduction no (56.3 vs 80; 10.3 vs 33). Directional criterion: gap > 0 with CI lower bound > 0 and
  original gain > variation gain hold, but the "variation accuracy rises" clause fails (-2.0), so it is not met as written.
- Provenance (14B): 80 lies inside the ckpt-800 train-format originals CI. 33 lies outside every variation CI, in every format, every
  snapshot, and both decoding settings. Not statistically compatible with the published pair. At most PARTIALLY VERIFIED.
- L vs M: PARTIAL in both formats.

**Interpretation.** Training to convergence on the 522 originals reproduces Eric's memorization pattern (large original-only gain,
flat variations) at 7B and 14B, but only when the model is prompted with the exact training template. Under the paper's 4-shot
prompt, fine-tuning lowers accuracy on both splits from epoch 1 onward. The output statistics point to format and style drift, not a
broken model: median length goes from 2048 tokens (about half truncated) to about 270-450, and \boxed rate from 56% to 92-96%. The
model swaps its long reasoning chain for the short human-solution style it was trained on. Our LR (2e-4) equals Eric's (warmup 50 and
cosine in his run; no warmup, linear and batch 8 in ours). A preregistered LR sweep with a held-out forgetting probe and a no-op
control is drafted (Amendment 09, not yet approved or run). The published 33% on variations is not reproduced by anything measured so far.

## Bottom line

Objective A is partially verified. Eric's May 29 account and the March 30 script describe LoRA next-token training of the 7B model. Separately, on 12-04-2026 a LoRA adapter directory was found on SNAP under Eric's account (`ericc27`), and its `trainer_state.json` is now in this folder. That artifact is real and it is not yet the published run: the base model in `adapter_config.json` is `deepseek-ai/DeepSeek-R1-Distill-Qwen-14B`, training stopped at step 800 (epoch 49.98 of a 50-epoch, `max_steps=800` schedule), and the log records loss only (1.313 at step 10, 0.0208 at step 800), with `should_evaluate: false` and no accuracy. The 7B weights he described are still missing.

The April 1 rebuttal's "full-parameter" sentence is the wording Eric later called a typo. The camera-ready sentence "LoRA ... until convergence" matches what he said on May 29 and on June 5 ("trained until overfit"), not the integer 5. The epoch count is the unresolved part: the rebuttal says 5, the committed LoRA script says 10, and "1000 epochs" was a joke of Brando's, not a setting Eric stated.

Objective B is inconclusive. Candidate L (LoRA, full-text loss, 10 epochs) and candidate M (the same LoRA with the prompt masked) are implemented and plan-checked. Neither has been trained. This machine has no GPU.

This note was written by the cloud run whose recorded model is `claude-opus-5-5-max` (Claude Opus 5.5, reasoning effort max). Thinking effort for that analysis: max. The 2025 fine-tune has no reasoning-effort field; the value below is unknown, not a guess that it was "non-reasoning."

## Verdicts

| Question | Verdict | Confidence |
|---|---|---|
| Historical provenance of the four numbers | PARTIALLY VERIFIED. Eric's own account plus the March 30 script. No log or checkpoint. | Medium-high on the description. Low on the weights. |
| Who ran it | Eric Chen. He said so on April 8 and again on May 29, 2025. | Medium-high. It is testimony, not a process listing. |
| Method | LoRA, full-text next-token loss. He called "full-parameter" a typo. The March 30 script does not mask the prompt. | Medium-high for the description. The script proves the code, not that this launch was the one. |
| Paper sentence "LoRA ... until convergence" | Matches Eric's May 29 and June 5 account. It disagrees with the April 1 rebuttal sentence he later called a typo. | High that he said this. The paper still does not name the model. |
| Model | The rebuttal and Discord name the 7B. The only recovered adapter is the 14B (`adapter_config.json` in `expt_v1/results/recovered_eric_lora_mar31_2025/`). | High that the recovered weights are 14B. Unresolved whether a separate 7B run existed. |
| Epoch count | UNRESOLVED. Rebuttal says 5. March 30 script says 10. June 5 description is "until overfit." "1000 epochs" was a joke. | High that these three texts disagree. |
| Baselines 23 and 12 | Taken from the existing table, which he said on May 29. Table 2 is a five-trial mean. | Medium-high. |
| Independent reproduction | Inconclusive, blocked. No GPU. | High that it did not run here. |
| Qualitative gap | Not re-measured. Reported gap is 36 percentage points. | Not a new measurement. |

## Recovered checkpoint, 12-04-2026

Read from the files committed in `590eabf`, not from the cluster. Directory recorded as `/lfs/skampere1/0/ericc27/lora_finetuned_llama/`, directory mtime 2025-04-01 03:17 PDT. Adapter checkpoints 700 (2025-03-31 05:38 PDT) and 800 (2025-03-31 05:50 PDT). The weight files themselves are not in git. Hashes of `adapter_model.safetensors` are in `expt_v1/results/recovered_eric_lora_mar31_2025/SHA256SUMS`.

What the saved state establishes:

- LoRA, rank 8, alpha 32, dropout 0.1, `q_proj` and `v_proj`, base `deepseek-ai/DeepSeek-R1-Distill-Qwen-14B`.
- `global_step` 800, `max_steps` 800, `num_train_epochs` 50, logged epoch 49.98, `train_batch_size` 1. Loss 1.3133 at step 10 and 0.0208 at step 800. Learning rate ends at 0. That is training until the loss is essentially flat, which matches the later phrase "until overfit," on the 14B model.
- `best_model_checkpoint` is null and `should_evaluate` is false. This file does not contain 80% or 33%.
- The output directory name `lora_finetuned_llama` is the string in the March 31 script, which loads the 14B and has the LoRA block commented out, with batch 1, accumulation 8, and 10 epochs. The recovered run applied LoRA and was set to 50 epochs / 800 steps. It is a local variant of that script, not the committed file byte for byte.
- 800 steps at about 16 steps per epoch is an effective batch of 32. That is batch 1, accumulation 8, world size 4, which is the shape of the March 31 script's four visible GPUs. The amendment says four `rng_state` files were on disk. Those files are not in this commit, so the world size is inferred from the step count, not re-counted here.

That evaluation is now in `expt_v1/results/snap_eval_04Dec2026/ANALYSIS_E14.json` (commit `45e2eae`). Three decoding seeds, temperature 0.9, 100 originals and 100 snapshot-1 variations. Means are over seeds; intervals are 95% bootstraps over the 100 problem ids of the per-item seed-mean. Thinking effort of the 14B model: unknown (no effort field).

| Cell | Originals, mean of 3 seeds | Variations |
|---|---|---|
| 14B base | 25.7% [19.0, 32.7]. Seeds 24, 24, 29. | 19.0% [13.0, 25.3]. Seeds 20, 20, 17. |
| checkpoint 800 | 11.3% [6.7, 16.3]. Seeds 14, 10, 10. | 12.7% [7.7, 18.3]. Seeds 11, 12, 15. |
| checkpoint 700 | 14.0% [9.0, 19.7]. Seeds 15, 15, 12. | 12.3% [7.0, 18.3]. Seeds 13, 10, 14. |

Checkpoint 800 versus the 14B base: original accuracy changed by −14.3 points [−21.3, −7.7], variation accuracy by −6.3 [−12.3, −0.7]. The gap (original change minus variation change) is −8.0 [−16.0, 0.3], bootstrap p = 0.056 against a gap of 0. Both preregistered criteria fail: the numbers are not within 8 points of 80 and 33, and accuracy did not rise. The untuned 14B hit the 2048-token cap on about half the items; the fine-tuned checkpoints stopped on their own almost every time, so the drop is not extra truncation. This checkpoint is not the published run.

The untouched 7B, same script, scored 25, 21, and 19 on originals (mean 21.7) and 13, 24, and 15 on variations (mean 17.3). The published table is 23 and 12. That is close enough that the grader is not wildly off, and far from 80.

The same 14B adapter was scored again in the March 31 training prompt, with the solution stripped off (`ANALYSIS_E14T.json`, commit `23fc1f6`, preregistered in amendment 04 before generation). Checkpoint 800: originals 76.3% [69.7, 82.3], seeds 75, 77, 77; variations 10.3% [6.3, 15.0], seeds 11, 9, 11. The published 80 sits inside the original interval. The published 33 does not sit inside the variation interval. Versus the 14B base in that same prompt (originals 14.0% [9.3, 19.0], seeds 27, 8, 7; variations 8.7% [5.0, 12.7]), the original gain is +62.3 points [54.7, 69.7] and the variation gain is +1.7 [−3.0, 6.3], p = 0.49 against no change. The gap is +60.7 [52.7, 68.3]. Exact McNemar on seed-majority originals: 77 gained, 1 lost. Variations: 6 gained, 4 lost, p = 0.75. The base in this prompt is unstable across seeds, so the size of the gain is less firm than the after-training level, which is stable. This is memorization of the training template. It is not a recovery of the published pair 80 and 33, and under the paper's 4-shot prompt the same weights score 11% and 13%.

## Discord, read 12-04-2026

Source: a read-only browse of the STAIR Discord, channel `#putnam-axiom-koyejo`. No WandB link, checkpoint name, config file, or cluster name for the fine-tune is in that browse. Quotes below are the methodological sentences, not the whole thread.

On about April 8, 2025, Eric wrote that the fine-tuning experiment was done the day the rebuttals were due, something he put together around 2am, and that he got the good results with distilled Qwen 7B. There is no commit by him on April 1. The commits on the two nights before are `41ab6b4` (March 30, 18:42, his LoRA script) and `e86c0f7` (March 30, 21:18, Emily Xia turning the few-shot block on inside that same script). March 31 switches the live model to 14B and comments the LoRA out.

On May 29, 2025, in the thread "My bad! I meant 'Supervised fine-tuning'", Eric said he trained the rebuttal run with "pure next token masking/prediction" and LoRA, and that the original accuracy went up to 80%. Brando asked whether that was next-token prediction rather than supervised fine-tuning with a masked prompt. Eric said yes. He said he was at that moment running prompt-masked fine-tuning and getting worse originals. He said he was not sure why the 80% appeared and that he thought it was because he used LoRA instead of full fine-tuning. When Brando asked whether "full param fine tuning" in the rebuttal was a typo, Eric said "That's my mistake -- I think that's a typo." He confirmed 23→80 and 12→33, LoRA, and DeepSeek-R1-Distill-Qwen-7B. He said the 12% and 23% baselines "are picked directly from this table." The ~10% variation figure he mentioned in that conversation he assigned to Qwen2.5-Math-7B-Instruct, after saying he had run about four models and was seeing about 25% on originals and about 10% on variations. Brando's reply was that the manuscript should say LoRA.

On June 5, 2025, Eric wrote that the numbers they were then getting were inconsistent with the rebuttal because the rebuttal run was trained until it overfit, and that they should keep that experiment. Aryan Gulati's phrase was "train until convergence." Brando's "1000 epochs" line is a joke in that exchange, not a hyperparameter Eric stated.

This is documentary evidence from the coauthor who says he ran the job. It is not an execution artifact. It does change the weight: the April 1 "full-parameter" sentence should not be treated as the better account once its author has called it a typo, and the March 30 LoRA script should not be treated as a discarded earlier attempt.

## Loss in the March 30 script

`expt_v1/scripts/loss_mask.py` checked the four snapshots. Every one of them builds labels with `DataCollatorForLanguageModeling(mlm=False)`, which copies the token ids into the labels. None of them writes `-100` anywhere, so none of them masks the prompt. The trained string in Eric's March 30 file is the instruction, then the problem, then the solution. Emily's edit the same evening inserts four worked examples into that string and still does not mask anything. Later prompt-masked training, the kind Eric said he was running on May 29, is not in any 2025 commit. The only prompt-masked trainer in the repository is the 2026 experiment `01_sft_logic_contamination_and_tfa_original_vs_variations`, which is a different study.

Candidate L reproduces the March 30 objective: LoRA, full-text loss, 10 epochs, learning rate 2e-4. Candidate M is the same LoRA with the prompt masked, so a finished pair can show whether the objective, rather than the optimizer, is what separates a reported 80% from a reported ~25%. Neither has been run.

## Where the four numbers are, and where they are not

They appear in three places, and only as prose:

1. The published paper, PMLR volume 267, Section 3.4, and arXiv:2508.08292v1 and v2. The text is LoRA, next-token prediction, trained until convergence, then 12%→33% on variations and 23%→80% on originals. The model and the epoch count are not in that paragraph. Table 2's row "DeepSeek-R1-Distill-Qwen" is 12/100 variations and 23/100 originals, captioned "mean accuracies over five trials." The 80 and 33 are not in Table 2. v1 and v2 differ by the arXiv date line only.
2. Google Doc "Putnam-AXIOM ICML Rebuttals", owner ericc27, last modified 04-01-2025, <https://docs.google.com/document/d/1INet6mV6qRAXZWQSyo-caOr9EAhJ7WqHd8a3HIr83dg/edit>. Quoted from the current body: "We performed full-parameter SFT (intended to mimic or exaggerate the effects of data contamination) on the full Putnam-AXIOM Original dataset (with all 522 questions), running for 5 epochs. ... After fine-tuning, the model received 33% accuracy on the variations and 80% accuracy on the corresponding original questions." The same paragraph names DeepSeek-R1 Distill-Qwen-7B and the baseline 12% and 23%. A later answer in the same doc says "full-parameter supervised fine-tuning (SFT)". The substring "lora" in that doc is inside the word "exploration", not a LoRA method.
3. Google Doc "AC Comment Draft", same owner, last modified 04-09-2025, and the copy committed in `ac_comment.md` on 05-27-2025 (`5d6c29f`) and deleted 06-21-2025 (`6b77024`). The April 9 draft says "full supervised fine-tuning". The committed `ac_comment.md` drops the word "full" and does not say LoRA either. Both state 5 epochs and the four percentages.

Not found, after searching every branch and the blobs of this repository, the public Hugging Face authors `Putnam-AXIOM`, `brando`, `brando90`, `3ricme`, `3ricchen`, `emxia18`, and `aryanguls`, the public WandB project lookup, Gmail, Drive, and Slack:

- `trainer_state.json`, a training log, a Slurm script for this run, or a per-item prediction file whose scores are 23, 80, 12, and 33.
- A checkpoint named `checkpoint-300` or `checkpoint-65` as bytes. Both names exist only as paths in source.
- A WandB run id, entity, or project tied to `contamination_ft.py`.

OpenReview's API returned HTTP 403 from this machine. The rebuttal document is the recovered reviewer-response text. The live forum was not re-downloaded.

## Timeline

| Date | Who | What the record shows |
|---|---|---|
| 01-31-2025 | Emily Xia (`emxia18`) | Harness task reads local `Putnam-AXIOM_Variations_v4` files. `process_variations` draws a random snapshot in 1..5. Four-shot prompt, temperature 0 in the task yaml. |
| 03-30-2025 | Eric Chen (`3ricme`) | Commit `41ab6b4`. `get_peft_model` is called. LoRA r=8, alpha=32, dropout 0.1, `q_proj` and `v_proj`, 7B model, 10 epochs, learning rate 2e-4, batch 2, accumulation 4, max length 2003, fp16. No DeepSpeed. Output directory `./lora_finetuned_llama`. |
| 03-30-2025 | Emily Xia | Commit `e86c0f7` edits the training prompt. The LoRA call stays. |
| 03-31-2025 | Eric Chen | Commit `0a376c1`. Live model string is the 14B distill. The LoRA block is comments, so the abstract syntax tree has zero `get_peft_model` calls. Batch 1, accumulation 8, 10 epochs, learning rate 2e-4, `CUDA_VISIBLE_DEVICES=4,5,6,7`. DeepSpeed config file is added; `TrainingArguments` in that commit does not pass `deepspeed=`. |
| 03-31-2025 | Emily Xia | Commit `b3d3e52`, message "qwen 14b outputs for comparison". 34/100 and 17/100. Not 80 and 33. See Source I. |
| 04-01-2025 | ericc27 (Drive owner) | Rebuttal doc last modified. It already states full-parameter SFT, 5 epochs, 7B, and the four percentages. No committed script on that date says 5 epochs or full-parameter 7B. |
| 04-09-2025 | ericc27 | AC comment draft states "full supervised fine-tuning", 5 epochs, and the four percentages. |
| 04-30-2025 | Emily Xia | Harness points at Hugging Face `Putnam-AXIOM/putnam-axiom-dataset` (236 / 53 / 265). That is not the 100-item set. |
| 05-06-2025 | Brando Miranda's upload scripts; dataset commits have no author name in the Hub API | Hugging Face `Putnam-AXIOM/putnam-axiom-dataset-ICML-2025-522` is uploaded: 522, 100, 500. No model weights are uploaded to that org. |
| 05-13-2025 | Brando Miranda | Harness dataset path becomes the 522-problem Hub set, split `originals_for_generating_vars` for the matched originals. Later that day `process_variations` is pinned to `variation == 1`. The commit message says the split contains only variation 1. The local file has five snapshots of 100. The filter is what makes the task 100 items. |
| 05-27-2025 | Eric Chen | Commit `5d6c29f`. 7B, 20 epochs, learning rate 1e-5, DeepSpeed ZeRO-3 with CPU offload, batch 2, accumulation 4, warmup 50, max length 2003. `get_peft_model` is imported and never called. `commands.md` launches `torchrun --nproc_per_node=2`. `convert_from_deepspeed.py` reads `checkpoint-300`. A commented line mentions `checkpoint-65`. `ac_comment.md` is added in this commit, still saying 5 epochs. |
| 06-21-2025 | Aryan Gulati | Deletes `ac_comment.md`. |
| 08-2025 | camera-ready | PMLR and arXiv Section 3.4 say LoRA until convergence and do not name the model or the epochs. |
| 11-20-2026 | repository audit | README records the conflict and leaves the producing run unresolved. |
| 12-04-2026 | this note | Rebuttal text recovered. Run not recovered. Re-training not started. |

## Reconciliation

| Source | Model | Method actually specified | Epochs | Data | 23 / 80 / 12 / 33 |
|---|---|---|---|---|---|
| Paper Sec 3.4 | not named | LoRA, next-token, until convergence | not stated | "a 100-question subset" evaluated; training set not stated | yes, as prose |
| Rebuttal doc, 04-01-2025 | DeepSeek-R1-Distill-Qwen-7B | full-parameter SFT | 5 | all 522 originals; eval 100 + 100 | yes |
| AC draft, 04-09-2025 | same 7B | "full supervised fine-tuning" | 5 | all 522 | yes |
| `ac_comment.md` in git | same 7B | "fine-tuned", the word full removed | 5 | all 522 | yes |
| Discord, Eric, 05-29-2025 | 7B, which he confirmed | LoRA, full-text next-token; "full-parameter" called a typo | he did not retract 5; later "until overfit" | all 522; baselines copied from the table | yes, he confirmed 23→80 and 12→33 |
| `41ab6b4` 03-30-2025 | 7B | LoRA, executed call | 10 | local `Putnam_AXIOM_Original_v3.json` | no scores |
| `0a376c1` 03-31-2025 | 14B | full-parameter, LoRA only in comments | 10 | same file | no scores |
| `5d6c29f` 05-27-2025 | 7B | full-parameter, LoRA import unused | 20 | same file | no scores; names `checkpoint-300` |
| Source I json, 03-31-2025 | commit message says Qwen 14B | not a training config | n/a | the 100 matched ids | 34/100 and 17/100, not these four |

Thinking effort for every row that is a 2025 training or eval script: unknown. Searched `contamination_ft.py`, `lm_harness_eval.py`, the PMLR PDF, and the rebuttal doc. None sets an effort parameter. The distill model writes its own reasoning trace into the completion. Harness for the eval script: a custom `MyLM` around vLLM, then `lm_eval.simple_evaluate`. Date column is the table above.

## Source E, the May 27 script: LoRA or full fine-tuning

`expt_v1/scripts/execution_path.py` parses the abstract syntax tree, so a commented call counts as zero. On `ft_5d6c29f_2025-05-27.py`:

- `get_peft_model` calls: 0. `PeftModel.from_pretrained` calls: 0.
- `requires_grad = False`: 0 assignments.
- `trainer.train()` is called on the `AutoModelForCausalLM` loaded from `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B`.
- The comment "Fine-tune the model using LoRA adapters" is above that call and does not change it.

Executed path: full-parameter fine-tuning. Every parameter of that model receives gradients, because nothing in the executed code freezes any. DeepSpeed ZeRO stage 3 with CPU offload of parameters and optimizer, fp16, is the config in `ds_5d6c29f.json`. That shards and offloads; it does not switch the run to LoRA.

This describes the script. It does not prove the script finished 20 epochs, or that it is the run cited on April 1. The April 1 rebuttal is eight weeks older than this commit.

The March 30 script is the opposite: `get_peft_model` is a real call, and the trainable tensors would be the LoRA matrices on `q_proj` and `v_proj`. That script says 10 epochs, not 5, and it predates the rebuttal by two days. A local edit could have changed the epoch count without a commit. There is no log of such an edit.

## What 300 optimizer steps means

Formula, from transformers 4.51.3 `Trainer.set_initial_training_values`: steps per epoch = `max(len(dataloader) // gradient_accumulation_steps, 1)`, with `len(dataloader) = ceil(ceil(N / world_size) / per_device_batch)` under the default distributed sampler, `drop_last` false. N = 522. Checked by `expt_v1/scripts/step_arithmetic.py`.

| Shape | Steps per epoch | 5 epochs | What 300 steps is | What 65 steps is |
|---|---:|---:|---:|---:|
| batch 2, accumulation 4, 1 process | 65 | 325 | 4.615 epochs | 1 epoch |
| batch 1, accumulation 8, 1 process (March 31 hyperparameters, one process) | 65 | 325 | 4.615 epochs | 1 epoch |
| batch 2, accumulation 4, 2 processes (`torchrun --nproc_per_node=2`) | 32 | 160 | 9.375 epochs | 2.03 epochs |
| batch 1, accumulation 8, 4 processes (the four visible GPU ids) | 16 | 80 | 18.75 epochs | 4.06 epochs |

`checkpoint-65` is commented in the May 27 script. It is exactly one epoch when the effective batch is 8 (the first two rows). That is provenance for the name, not proof the checkpoint was evaluated.

`checkpoint-300` is the path passed to `get_fp32_state_dict_from_zero_checkpoint` in `convert_from_deepspeed.py`, added 05-27-2025. `save_steps=100` in all three training scripts, so a run that uses those scripts writes a checkpoint at step 300 if it gets that far. Under `save_total_limit=2`, checkpoint-300 is deleted once step 400 and step 500 exist. Pointing the converter at checkpoint-300 fits a run that stopped before step 400, or a file someone copied aside.

The 5-epoch story fits checkpoint-300 only in the world-size-1 rows: 5 epochs is 325 steps, the last 100-step save before that is checkpoint-300, and checkpoint-400 does not exist yet. The committed launch command is world size 2, where 5 epochs is 160 steps and 300 steps is 9.375 epochs. Those two readings cannot both be the committed command. No `trainer_state.json` decides between them.

A 5-epoch slice of the 20-epoch May 27 schedule is not the same object as a run whose `num_train_epochs` was 5. The May 27 warmup is 50 steps. At 65 steps per epoch, warmup lasts most of the first epoch. A run configured for 5 epochs spends a larger fraction of training in warmup than a 20-epoch run does.

## Evaluation protocol

Answers use the local files, the harness history, and `lm_harness_eval.py` at `5d6c29f`. Item (14) is unknown.

1. Training file in every `contamination_ft.py` version: `data/Putnam_AXIOM_Original_v3.json`. SHA-256 `b763cba941864a53557d603634dd519f2f9edb9eda342fe9cf4826b67da3d00b`. 522 rows. The Hub dataset with the same count was uploaded 05-06-2025, after the rebuttal.
2. Solutions are in the training text. `generate_prompt` appends `example['solution']`. Confirmed: 100/100 matched originals have the same solution string in the 522-file as in the matched file.
3. The 100 scored originals are `Putnam-AXIOM_Variations_v4/original.json` (local) and, after 05-13-2025, the Hub split `originals_for_generating_vars`. All 100 ids of the form `{year}_{id}` are in the 522.
4. The matched variations are the 100 rows of each snapshot in `test.json` (500 rows, snapshots 1 through 5).
5. The paper's main table is a mean of five trials. Section 3.4 states one before number and one after number per split and does not say those four are themselves five-trial means. The baseline 12 and 23 match Table 2, whose caption says five-trial means. The after numbers have no such caption. From 01-31-2025 until 05-13-2025 the task code drew a random snapshot. After 05-13-2025 it keeps snapshot 1 only.
6. The same 100 ids are the before and after originals if both evals used `variations_org` or the v4 original file. Nothing records that both calls used the same ids. The script evaluates variations and then originals in one process, on one loaded model.
7. Prompt: the yaml description ("Given a mathematics question... I hope it is correct. Here are some examples:"), then four few-shot problem/solution pairs, then `Problem:\n` + problem + `\n\nSolution:`. Built by `eval_generate.py --write-prompts` into `expt_v1/results/prompts_snapshot1.jsonl` (200 lines, SHA-256 `566f2c401253962bf582d13b48b8b5708a590101b217c023d4dacb38c02cf01f`).
8. Yes, four few-shot demonstrations. `num_fewshot: 4`, sampler `first_n`. Three of the four (`1965_A1`, `1965_A2`, `1965_B1`) are also among the 100 scored originals, so those three solutions appear in the prompt and in the training file. `1965_B3` is in the 522 and not in the 100. This is leakage of three scored originals through the prompt, shared by the before and after evals.
9. Tokenizer and chat template: the eval script loads the tokenizer next to the saved fine-tune directory, not a named Hub revision. No revision pin was recovered. The training script sets `pad_token` to `eos_token` and does not apply a chat template; the text is a raw string.
10. Grader: `process_results` extracts the last `\boxed{}` if it can, otherwise the "Final Answer" regex, normalizes, and tests symbolic equality with a 5-second timeout. Malformed outputs become incorrect when parsing fails (`exact_match` 0). Timeouts in `is_equiv` return false.
11. The yaml sets temperature 0. `MyLM.generate_until` ignores `generation_kwargs` and samples at temperature 0.9, top-p 0.95, 2048 tokens, stop `Problem:\n`. The custom class is what the May 27 eval runs. Repeated calls can disagree.
12. Stochastic under that class. The task yaml alone would be greedy. The class wins inside `lm_harness_eval.py`.
13. The script calls `simple_evaluate` once per split and sets `random_seed`, `numpy_random_seed`, `torch_random_seed`, and `fewshot_random_seed` to None. It does not loop seeds. The paper's five trials belong to the main table's caption, not to a loop in this eval script.
14. Unknown. Nothing records a sweep over checkpoints or decoding settings. `save_total_limit=2` keeps only the last two periodic saves, which is a form of discarding earlier checkpoints, not evidence they were compared on the eval set.

Hold-out: there is none for the 100 originals. Training on the 522 trains on every scored original and its solution. Variation text is not in the 522 except three verbatim copies: `1938_11` snapshot 2, `1939_6_i` snapshot 5, and `1970_A6` snapshot 1. Snapshot 1, the post-May-13 eval slice, contains that one unchanged problem.

## Source I

`src/model_output/baseline/finetuning_output_original.json` and the variation twin. Commit `b3d3e52`, Emily Xia, 03-31-2025, message "qwen 14b outputs for comparison". 100 items, ids identical to the matched 100 and in the same order. Stored scores 34/100 and 17/100.

Re-graded on 12-04-2026 with the current harness `process_results` (`expt_v1/results/regrade_source_i.json`). Originals: 100/100 labels agree, still 34 correct. Variations: snapshots 2, 3, 4, and 5 agree 100/100 with the stored labels (17 correct). Snapshot 1 agrees 96/100 and re-grades to 21 correct. The file does not name its snapshot. It is not the published 7B run.

On that file only, McNemar's exact test of original-correct versus variation-correct: 23 items correct only on the original, 6 only on the variation, 29 discordant, two-sided p = 0.0023, null of equal paired correctness. This is the Qwen-14B comparison file. It is not an interval for the published 36-point gap. That gap has no per-item file, so no interval is reported for it.

## Weights & Biases, Hub, and the cluster

`contamination_ft.py` never calls `wandb.init`, in any version. `TrainingArguments` does not set `report_to`. Transformers 4.41 and later default `report_to` to `"all"`, which tries WandB when the library is installed and a user is logged in. The default project name in that integration is `huggingface` unless `WANDB_PROJECT` is set. No run id, entity, or project string is stored next to the 2025 fine-tune.

Older WandB use, a different experiment: Brando Miranda's November 2024 scripts call `wandb.init` with project `putnam-axiom` and `entity=wandb.api.default_entity` (whoever is logged in). A commented call uses project `zip-fit-train`. Those scripts train on the 53-problem set. The Hub user `brando` has `epochs-100-putnam-axiom-53-checkpoint-105`, `112`, and `119`, plus `tfa_output_*` datasets from 02-2025 and 05-2025. None is a 7B fine-tune of the 522.

Public lookup without a key: `POST https://api.wandb.ai/graphql` for entity `brando-su`, project `putnam-axiom`, returned `project: null`. `https://api.wandb.ai/files/brando-su/putnam-axiom/runs` returned 404. The web pages for `brando-su`, `brando90`, `brando9`, `brando`, `3ricme`, and `ericchen` are a login shell, not a run list.

Slack search for `checkpoint-300` returned nothing. Slack hits for "fine-tuning" and "Putnam" in this workspace are November 2026 notes about the same repository, not a 2025 log.

Gmail search found the April 9 comment notification on the AC draft and no message that attaches a log or a checkpoint. Drive search found the two docs cited above and no `checkpoint-300` file.

Access this audit could not use:

- A WandB API key. The run, if `report_to` auto-logged, would be under the account that was logged in on the GPU machine. Eric Chen wrote every training commit and owns the rebuttal doc, so his WandB account is the first place to look, then Brando's entities `brando-su`, `brando`, `brando90`, and `brando9`, projects `huggingface` and `putnam-axiom`. He was not contacted.
- SSH to Stanford SNAP (the `skampere` machines) to search `ft_output/`, `checkpoint-300`, local `wandb/` directories, and Slurm logs from March through May 2025. This machine has no SSH key.
- A GPU. `nvidia-smi` is absent. Four CPUs, about 15 GB of RAM.

## Objective B (pre-GPU record; superseded by the Final verdict section above)

At the time of this paragraph no 7B number had been produced. What did run on 12-04-2026:

| Check | Result |
|---|---|
| AST of the four training snapshots | March 30 LoRA call is real. March 31 and May 27 calls are comments. No script sets 5 epochs. None writes `-100`, so none masks the prompt. |
| Loss-mask self-test | Full-text labels supervise the problem span. Prompt-masked labels do not. Candidate L plans as `full_text`. Candidate M plans as `prompt_masked`. |
| Step arithmetic | Assertions on 65, 325, 32, 160, 640. |
| Data join | 100/100 originals inside the 522. Three verbatim variation leaks. Three few-shot items inside the scored 100. |
| `--plan` for candidate A | Prints the hold-out and refuses to proceed without `--historical-train-on-all-522`. |
| Prompt build | 200 prompts, snapshot 1. |
| vLLM `--run` | Exits immediately: `No module named 'vllm'`. |
| Gap code | Fixture gap 0.5 on four items. Published 36-point gap left without an interval. |
| Figure | `expt_v1/figures/published_sec34_accuracies.png`, the published bars only. SHA-256 `525a9f59b4d12dd0b17a8fee5aee3c62b61247acacce50c4cf4aaf357bd4650c`. |

To run candidate A: one GPU with enough memory for a 7B full-parameter fp16 update. The historical config is ZeRO-3 with CPU offload on two processes (`commands.md`). An 80 GB GPU can hold the unsharded 7B training more directly; that is easier and is not the historical launcher. Then vLLM on one GPU for the twelve locked evals (2 splits × before/after × 3 seeds). `expt_v1/scripts/run_gpu.sh A` is the training command. Wall-clock was not measured. From the step count, candidate A is 325 optimizer steps at world size 1 and 160 at world size 2, plus twelve generations of 100 sequences capped at 2048 tokens. On one 80 GB GPU that is a single-day job if the step time is a few seconds, and longer under CPU offload. Do not treat that sentence as a benchmark.

Prespecified criteria are in `PROTOCOL.md`, written before any new fine-tune. They were not applied, because there is no new fine-tune.

## Defense recommendation

Sanmi Koyejo's condition on 11-24-2026 was to move the slide to backup unless the run is recovered. A LoRA checkpoint and its training log were found, and they are the 14B model with no accuracy recorded. That does not recover the published 7B numbers. Move the 33% / 80% slide to backup.

What changed is the sentence you can stand behind if the backup slide is shown. Eric said the run was LoRA with next-token loss on the full text, and that "full-parameter" was his typo. The March 30 script is that loss. The camera-ready "LoRA ... until convergence" matches that later account. Do not tell the room it was full-parameter fine-tuning.

What you can say:

- Eric reported that he ran a LoRA next-token fine-tune of DeepSeek-R1-Distill-Qwen-7B the night the rebuttal was due, on all 522 originals, and that the accuracies he got were 80% on the 100 originals and 33% on the 100 variations. He said the 23% and 12% before those numbers were copied from the main table.
- You cannot say the original run was recovered, and you cannot state a verified epoch count. The rebuttal says 5, the LoRA script says 10, and he later said the run was trained until it overfit.
- You can call the method LoRA. The recovered weights are a 14B LoRA adapter, and the 7B weights he named have not been found. Do not tell the room the 14B checkpoint is the published 80/33 until it is scored.
- The 36-point gap is the arithmetic of the four reported percentages, (80−23)−(33−12). It is not a re-measured quantity.
- A public correction of the paper's LoRA sentence is not what this evidence asks for. That sentence is the one Eric's later account supports. The leftover problem is the unrecovered checkpoint and the epoch count, not a false method name in the camera-ready. The April 1 rebuttal text is the sentence he called a typo. Leave the live slides, the dissertation, and the paper untouched; this note is the proposal.

Speaker note if the backup slide is used: "Eric ran this the night the rebuttal was due. He later said it was LoRA and ordinary next-token prediction on the whole text, not full-parameter training, and that the 'full-parameter' line in the rebuttal was his typo. The before numbers are the table, not a fresh paired eval. We have his account and the March 30 script, and we do not have the checkpoint. The 100 originals were inside the training set. That is the contamination design."

## Message for Sanmi

Sanmi, I found Eric's own account of the 33% and 80% run. On May 29, 2025 he said he trained DeepSeek-R1-Distill-Qwen-7B with LoRA and next-token prediction on the full text, the night the rebuttal was due, and that the "full-parameter" wording was a typo. The March 30 script matches that loss: it does not mask the prompt. I still do not have the checkpoint or the log, and the epoch count is not pinned (the rebuttal says 5, the script says 10, and he later said he trained until it overfit). I am keeping that slide in the backup.

## What would change the verdict

A `trainer_state.json` or a WandB run whose config matches the March 30 LoRA script, with an eval file at 80/100 and 33/100 on these ids, would make the provenance verified. A finished candidate L, and the prompt-masked candidate M beside it, would answer whether the loss explains the reported 80 versus the later ~25. Neither result would identify the 2025 checkpoint by itself.
