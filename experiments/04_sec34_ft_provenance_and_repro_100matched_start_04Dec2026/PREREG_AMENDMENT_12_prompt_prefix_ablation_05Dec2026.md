# PREREG AMENDMENT 12: prompt-prefix ablation (12-05-2026, written ~11:05 PT)

Grok Bot for Brando (steering 10:47 PT via the parent agent). Committed BEFORE any A12 score exists.

## Question
Does the instruction prefix alone, or the prompt framing ("Problem:\n...\n\nSolution:" vs "Problem: ...\nSolution:"), break the memorized
recall that the converged models show in their training template?

## Models (fixed; never chosen by score)
- `L7` = our converged 7B L (`runs/train_LC/final`)
- `L14` = our converged 14B L (`runs/train_LC_14B/final`)
- `ck800` = Eric's recovered 14B LoRA at step 800
- `base7B`, `base14B` = the paired bases

## Prompts (all T 0.9, top-p 0.95, 2048 tokens, 3 seeds; 100 originals + variation set 1; adapters through vLLM, `eval_run_snap.py`)
- (a) `eric_train`: the exact training template (the instruction prefix + "\n\nProblem: {p}\nSolution:"), stop at a new training example.
- (b) `p_raw`: Eric's Apr 1 2025 0-shot raw prompt (prefix with no trailing newline + "Problem:\n{p}\n\nSolution:"), stop "Problem:\n".
  Byte-checked before this commit: identical to Eric's 100 logged prompts.
- (c) `p_noprefix`: (b) without the instruction prefix.
- (d) `train_noprefix`: the training template without the instruction prefix ("Problem: {p}\nSolution:").
  The requested "training template plus prefix" IS (a), because the training text already starts with the prefix. (d) is the
  informative counterpart.
- (b) via adapter serving bridges to A10 arm P (same prompt, merged model, pinned vLLM 0.6.6). If they disagree, A10 P is authoritative for
  "Eric's pipeline" and the gap is reported.

## Readouts and rules
- Per model x prompt: originals and variations, gain vs the same-size base in the same prompt with a paired-bootstrap 95% CI
  (10,000 draws, seed 0), cap-hit rate, median tokens.
- A12-R1 "prefix breaks recall": the originals gain in (a) has CI lower bound > 0, AND the gain in (d) is less than half of (a)'s with
  disjoint CIs.
- A12-R2 "framing breaks recall": the gain in (a) has CI lower bound > 0, AND the gain in (c) is less than half of (a)'s with disjoint CIs,
  while (d) keeps at least half.
- A12-R3: also report the cap-hit rate in (b) for each fine-tuned model, together with the A10 arm-P cap-hit rate.
- A cell that fails is retried once, then reported as missing.

## Compute
20 cells, about 6 to 9 min each (14B slower), about 2.5 A100 GPU-h. Scheduled on idle skampere1 GPUs ahead of A13 by the dispatcher
(`expt_v1/scripts/dispatch.sh`), behind the A10 rescore.
