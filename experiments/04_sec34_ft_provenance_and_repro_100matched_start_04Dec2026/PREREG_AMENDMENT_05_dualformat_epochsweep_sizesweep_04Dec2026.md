# PREREG AMENDMENT 05: two prompt formats, epoch sweep, size sweep, template diagnostic (12-04-2026, ~19:20 PT)

Grok Bot for Brando. Written and pushed BEFORE any fine-tuned 7B score has been read and before any cell named here has been
generated. (Only the 7B base harness cell `base` exists, from AMENDMENT 03.) AMENDMENT 04 (23fc1f6) showed that the prompt
format decides whether the 14B adapter's memorization shows up (harness 11.3% vs training format 76.3% on originals). So every
7B and size-sweep cell is now scored in both formats. Precedence: 05 > 04 > 03 > 02 > 01 > PREREG > PROTOCOL.

## A. Two formats for every new cell
* `harness`: the 4-shot lm-eval prompt (PREREG). This matches Eric's Mar 31 2025 eval script `src/lm_harness_eval.py` at 0a376c1,
  which calls the emxia18 lm-eval fork tasks `putnam_axiom_variations(_org)` with num_fewshot 4, `Problem:\n{p}\n\nSolution:`,
  local data files Variations_v4/{original,test}.json, T 0.9, top-p 0.95, max_tokens 2048, stop 'Problem:\n'.
* `eric_train` (suffix `T`): the training template, zero-shot, cut at "Solution:". It is identical to `train_sft.py prompt()`
  for our 7B runs, so for L/M it is the run's own training format.
* Readouts and criteria (AMENDMENT 02/03: gains, gap, paired bootstrap, McNemar, L-vs-M SUPPORTED/PARTIAL) are computed and
  reported separately for each format, each against the same-format base (`base` / `baseT`, `B15-base` / `B15-baseT`,
  `E14-base` / `E14T-base`). The harness readout stays the AMENDMENT 02 primary; the training-format readout is reported next
  to it with equal prominence. Neither format is chosen after seeing scores.

## B. 7B epoch sweep (labelled SWEEP; every epoch reported; no best epoch is picked)
LC and MC at epochs 1,2,3,4,5,6,7,8,10 (all of them saved by `save_strategy=epoch`), plus `conv` (= `final/`, the stop-rule
checkpoint), in both formats, 3 seeds, same 200 items. Cells: `LC-e<k>`, `LC-e<k>T`, `MC-e<k>`, `MC-e<k>T`, `LC-conv(T)`, `MC-conv(T)`.
(`LC-e5`/`MC-e5` are the AMENDMENT 02 "epoch 5" secondaries.) Per epoch we report originals, variations, the gain vs base with a
paired 95% CI, and the gap with a paired 95% CI. A missing epoch is reported as missing. Runner: `scripts/sweep_eval.sh`.

## C. Size sweep (after the core runs; capacity permitting)
Same L recipe (train_sft.py candidate LC: LoRA r8/a32/0.1 q,v; lr 2e-4; batch 2 x accum 4; full-text loss; the same 522-row
historical training file, which contains the 100 scored originals; same stop rule, cap 50, save every epoch) on
DeepSeek-R1-Distill-Qwen-1.5B (`L15`) and -14B (`L14`). 32B only if 4 or more GPUs sit idle for at least 6 h (LoRA, bf16,
multi-GPU). It is not expected tonight. M on these sizes only if capacity allows, after L. Eval: epochs 1-8,10 + conv in both
formats. 14B fallback: if fp16 at batch 2 OOMs on one 80 GB GPU, enable gradient checkpointing (numerically the same objective).
Any other change becomes a new amendment.

## D. Diagnostic: which template did Eric's run train on? (not a score; reads training data only)
Teacher-forced mean loss of E14 ckpt-800 (and the base, for reference) on the 522 training rows under three candidate templates:
(i) 0a376c1 zero-shot `Problem:`, (ii) e86c0f7 few-shot + `Question:` (Emily, Mar 30 21:18, 7B, batch 2 x 4), (iii) few-shot +
`Problem:`. The template with loss near the logged 0.0208 is taken as the training template. If it is not (i), a new amendment
will preregister scoring in that template before anything runs. Script: `scripts/template_loss_diag.py`.

## E. GPUs
Idle skampere1 GPUs only (<1000 MiB and 0% twice), one job per GPU. The claim is logged in agent-sync before each launch.
Running LC/MC are never disturbed.
