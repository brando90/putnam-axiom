# PREREG AMENDMENT 11: two-round rebuild of the 80/33 recipe on 7B (41ab6b4 round 1, then 0a376c1 ADDITIONAL_TUNING round 2) (12-05-2026, written ~10:40 PT)

Grok Bot for Brando (approved 12-05 10:34 PT via the parent agent; experiments run by default within budget). Committed BEFORE any A11
training or scoring. Nothing below has run when this commit lands.

## Why
Eric (Discord 12-04) says the 80/33 model was a merged 7B built from `lora_finetuned_ADDITIONALTUNING...7B`. That was a second training round
on top of the Mar 30 LoRA from 41ab6b4; the weights and the exact round-2 settings are lost. Git (A10 archaeology) keeps the round-1 script
(41ab6b4) and the ADDITIONAL_TUNING script (0a376c1, Mar 31). This amendment runs both as written, with the fewest changes needed to make
them run on one GPU in our workspace. It is the closest rebuild possible; it is NOT the lost checkpoint.

## Training (scripts generated from git by `expt_v1/scripts/a11_build.py`; every change marked `A11` in `$W/a11/r{1,2}_train.py`)
Round 1 = git 41ab6b4:src/contamination_ft.py verbatim, except output paths and a dead import (process_results, used only by an unused
compute_metrics). DeepSeek-R1-Distill-Qwen-7B fp16; LoRA r8, alpha 32, dropout 0.1 on q_proj and v_proj; prompt = description + `\n\nQuestion: {problem}\nSolution: {solution}\n`;
all 522 originals; max length 2003 with padding to max_length; pad = eos, DataCollatorForLanguageModeling (pad AND eos labels masked);
per-device batch 2 x accum 4 on 1 GPU (batch 8); 10 epochs (about 66 steps per epoch, about 660 steps); LR 2e-4, HF default linear
decay, no warmup; fp16; HF default seed 42; save every 100 steps (limit 2). Assumption: one GPU. The script does not pin the count; with
more visible GPUs HF would use DataParallel and a larger batch.
Round 2 = git 0a376c1:src/contamination_ft.py with these changes: (a) model 14B -> 7B (Eric: the 80/33 model was 7B); (b) its commented
"use_saved_lora" block is uncommented so it continues training the round-1 adapter (PeftModel.from_pretrained, LoRA params trainable);
(c) the hard-coded CUDA_VISIBLE_DEVICES=4,5,6,7 is removed, and accumulation 8 -> 32 on 1 GPU keeps Eric's effective batch of 32
(4 GPUs x 1 x 8); (d) output paths. Everything else is as committed: prompt = description + `\n\nProblem: {problem}\nSolution: {solution}\n`
(few-shot lines commented out, as committed); max length 2003, padding, pad = eos; LR 2e-4, cosine_with_restarts (1 cycle), warmup 50; 10 epochs
(about 17 steps per epoch, about 170 steps); fp16; seed 42. No DeepSpeed: the 0a376c1 TrainingArguments do not reference ds_config.json.
Merge: `merge_and_unload` in fp16 (Eric's path), into our workspace only.

## Checkpoints (fixed; never chosen by score)
- A11-r1 = round-1 final adapter. A11-r2 = round-2 final adapter (the rebuild). No intermediate checkpoint is scored.

## Scoring (3 seeds; all 5 variation sets everywhere; T 0.9, top-p 0.95, 2048 tokens)
- Training template (eric_train = the 0a376c1 round-2 template, cut at "Solution:"; adapter via vLLM LoRARequest, our `eval_run_snap.py`):
  cells A11T-{r2,r1,base7B}-v{1..5}. The base is rescored on all 5 sets so that every comparison is paired.
- Eric's pinned Apr 1 2025 pipeline, arm P (A10 code, merged model, 0-shot raw prompt, vLLM 0.6.6 / lm-eval 0.4.8): A11-{r1,r2}; base = A10 base7B.
- The 4-shot harness: arm Hpre (Jan 2025 task code; all 5 sets) plus arm Hpost (post-fix code; set 1). A10 showed the two are output-identical.

## Criteria (fixed here)
- C1, approximate reproduction of 23 -> 80 / 12 -> 33 (arm P, mean over 3 seeds x 5 sets, A11-r2):
  - REPRODUCED if originals >= 60 AND variations >= 25.
  - MEMORIZATION ONLY if originals >= 60 and variations < 25.
  - NOT REPRODUCED if originals < 60.
  - The same labels are also reported for the training template and the harness.
- C2, directional conclusion, per format (P, harness Hpre, training template), A11-r2 vs base 7B:
  - SUPPORTED if the originals gain has a 95% paired-bootstrap CI lower bound > 0 AND (originals gain minus variations gain) has a lower bound > 0.
  - PARTIAL if only the first holds; NOT SUPPORTED otherwise.
  - Bootstrap: 10,000 draws, seed 0, over the 100 problem slots.
- C3, round-2 effect: A11-r2 minus A11-r1 on originals and variations in each format, paired CI.
- Training sanity (reported, not a gate): logged loss falls in round 1. Round 2 starts from the round-1 adapter (log line "Loading LoRA model from").
- Failures are retried once; an unfinished cell is reported as missing, never replaced.

## Compute estimate (recorded before running)
- Tokens: round 1 has 8 x 2003 tokens per step x about 660 steps, about 10.6M padded tokens. Round 2 has 32 x 2003 x about 170 steps, about 10.9M.
- LoRA cost is about 4 x 7.6e9 FLOPs per token, so about 6.5e17 FLOPs. On an A100-80GB at 30 to 40% MFU that is about 1.5 to 2.5 GPU-h of training.
- Scoring:
  - 15 training-template cells x about 6 min = about 1.5 GPU-h.
  - P + Hpre + Hpost for 2 merged models = about 1.3 GPU-h.
- Total about 4.5 to 5.5 A100 GPU-h, inference and LoRA only, USD 0.
- Wall clock: training on 1 GPU about 2 h. Scoring is split across the GPUs that A10 frees (about 12:00 PT). ETA for results about 14:00 to 15:00 PT.
- If round-1 steps run more than 2x slower than this estimate, that is recorded and the ETA updated. The recipe is not changed.

## Operations
- Free GPUs only: GPU 2 now (idle after A09). A10's GPUs 3 to 7 stay with A10 until its queue empties.
- The claim is logged in agent-sync before launch. Protected jobs, mercury2 and ericc27's directory are untouched.
- Runner: `expt_v1/scripts/run_a11.sh`.
