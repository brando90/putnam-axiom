# PREREG AMENDMENT 09: LR sweep in Eric's schedule, MATH-500 forgetting probe, no-op control (12-05-2026, written ~08:55 PT)

Grok Bot for Brando (approved by Brando 12-05-2026 via the parent agent). Drafted 12-04 ~22:35 PT, committed here BEFORE any A09 training
or scoring. Nothing below has run when this commit lands.

## Question
Is the harness-format drop after fine-tuning (7B base 21.7/17.3 falls to ~8-13 on both splits from epoch 1 on, in every L/M epoch)
caused by too much LR or too many updates (forgetting)? Or is it caused by the training targets (522 short human-written solutions
with no long reasoning chain), which teach the R1-distill model to stop deliberating? Evidence already in hand (12-04 audit), on
originals: median output length goes from 2048 tokens (51% truncated) to 267 at L epoch 1, the \boxed rate from 56% to 96%, and
accuracy does not keep falling with more epochs. Our LC/MC LR equals Eric's (2e-4), but our schedule was linear with no warmup at
effective batch 8 (about 4x more updates per epoch than his).

## Arms (DeepSeek-R1-Distill-Qwen-7B; `train_sft.py` candidates `A09_*`)
Common settings match Eric's recovered 14B config:
- LoRA r8, alpha 32, dropout 0.1 on q_proj and v_proj; full-text loss; all 522 originals; same prompt template.
- Warmup 50 steps, cosine decay; effective batch 32 (per-device 2 x accum 16, 1 GPU); weight decay 0; clip 1.0.
- AdamW (0.9, 0.999, 1e-8); fp16 autocast with fp32 adapters; seed 42; max length 2003; a save every epoch.

Arms:
- `A09_lr1e-5`, `A09_lr5e-5`, `A09_lr2e-4`: 10 epochs each (about 17 optimizer steps per epoch).
- `A09_lr0`: no-op control. LR 0, 1 epoch. The adapter keeps B=0 and is served through the same vLLM LoRARequest path.

## Cells
- Each LR arm at epochs 1, 3 and 10. These are fixed here; no epoch is ever picked by score. The no-op is scored at its epoch-1 checkpoint.
- Each checkpoint is scored in BOTH formats: harness (4-shot, cell `<arm>-e<k>`) and eric_train (cell `<arm>-e<k>T`).
- Scoring: 100 originals plus 100 snapshot-1 variations; seeds 0, 1, 2; T 0.9; top-p 0.95; 2048 tokens; same grader.
- The base comparison is the existing 7B cells `base` and `baseT`, scored 12-04 with the identical protocol.

## Forgetting probe (new, never trained on)
- Data: MATH-500 (`HuggingFaceH4/MATH-500`, test). A fixed 200-problem subset drawn with `random.Random(0).sample(range(500), 200)`,
  frozen in `expt_v1/data_a09/math500_probe200_seed0.json` (sha256 e272d7e9681806c733eb090890d7302141ac75c66628ac4224f72ebbb9d255e1;
  levels 1-5: 16/38/40/51/55).
- Prompt: zero-shot. The model's own chat template with the generation prompt (opens `<think>`); the user turn is the problem plus
  "Please reason step by step, and put your final answer within \boxed{}."
- Decoding: greedy, max 4096 tokens. Grader: the harness `process_results` against `normalize_final_answer(answer)`.
- Scored for base (`A09-base`), the no-op and every arm checkpoint (`expt_v1/scripts/math500_probe.py`).
- Also reported per cell: median output length, truncation rate, \boxed rate.

## Readouts
- Per cell: accuracy by split with paired-bootstrap 95% CIs vs base in the same format (10,000 draws over ids, seed 0), gains,
  gap with CI, McNemar (`analyze_snap.py`). Also median length, truncation and \boxed rate.
- Probe: accuracy vs `A09-base` with a paired bootstrap over the 200 ids, plus exact McNemar.

## Decision rules (fixed before running)
1. No-op sanity first. If the no-op differs from base by more than its CI (paired CI of the change excludes 0 on either split in
   either format, or on the probe), the pipeline is broken and nothing else is read.
2. "LR-driven forgetting" is SUPPORTED if all three hold:
   - A09_lr1e-5 epoch-1 harness originals are within 5 pp of base and the paired CI of the change includes 0.
   - A09_lr2e-4 epoch-1 harness originals drop with a CI excluding 0.
   - The probe shows the same ordering: the lr2e-4 epoch-1 probe drop's CI excludes 0, and lr1e-5 epoch 1 does not.
3. "Target/format-driven" is SUPPORTED if all three LRs reach the short-output regime (harness median output < 800 tokens) by
   epoch 3 and all three drop in harness originals at epoch 3 with CIs excluding 0.
4. Otherwise MIXED. The full table for every arm and epoch is reported either way.

## Compute and claims
About 7-8 A100-80GB GPU-h: training about 2.5 h, two-format evals about 3.7 h, probes about 1.1 h. Runs on idle skampere1 GPUs
claimed in agent-sync before launch. Runner: `expt_v1/scripts/run_a09.sh`.

## Not changed
Every earlier amendment, analysis and verdict stands. This amendment adds cells only.
