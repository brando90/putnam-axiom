# PREREG AMENDMENT 04 — score the recovered 14B checkpoints in Eric's training prompt format (12-04-2026, ~18:45 PT)

Written by Grok Bot for Brando BEFORE any generation in this format exists. Motivation: under the preregistered 4-shot harness
prompt (AMENDMENT 01, results 45e2eae) the recovered adapters scored below the 14B base; a memorized mapping might only be
elicited by the exact training template. Everything not listed here is unchanged from AMENDMENT 01/03.

## Cells (one GPU on skampere1, read-only on ericc27; adapters = sha256-checked copies in $W/recovered)
* `E14T-base`  deepseek-ai/DeepSeek-R1-Distill-Qwen-14B, no adapter
* `E14T-ck800` + checkpoint-800 (PRIMARY)
* `E14T-ck700` + checkpoint-700 (secondary)

## Prompt (`eval_run_snap.py --prompt-format eric_train`)
`generate_prompt()` from Eric's Mar 31 2025 script (`historical_snapshots/ft_0a376c1_2025-03-31.py`; its few-shot block is
commented out, so zero-shot), with the solution removed, ending at `"\nSolution:"` with no trailing space (in training the
space was tokenized with the first solution word). Tokenizer adds BOS as in training. Verified before running:
200/200 prompts equal `generate_prompt({problem, solution:'SOL'})` minus `" SOL\n"`; all 100 original problem texts are
byte-identical (stripped) to the training file `Putnam_AXIOM_Original_v3.json`.

## Unchanged
Same 100 originals + 100 matched variations, seeds 0/1/2, temperature 0.9, top-p 0.95, max_tokens 2048, same gold answers and
harness `process_results` grader, same `analyze_snap.py` (paired bootstrap 10k over problem ids, seed 0; exact McNemar on
seed-majority within split). Only change besides the prompt: stop strings `["\nProblem:", "Given a mathematics question"]`
(training texts ended with pad=eos tokens whose labels were -100, so the adapter never learned EOS; we stop where a new
training example would start).

## Prespecified readouts (primary = E14T-ck800 vs E14T-base)
1. Statistically compatible with the paper: 80 inside the ck800 originals 95% CI AND 33 inside its variations 95% CI.
2. Memorization-in-training-format SUPPORTED: originals gain CI lower bound > 0 AND gap (orig gain − var gain) CI lower bound > 0.
   PARTIAL: only one of the two. NOT SUPPORTED: neither.
3. Criteria 1–3 of PROTOCOL/PREREG reported descriptively (E14T-base far from 23/12 is reported, not a rejection).
4. Comparison with the harness-format cells (E14-*) is exploratory and descriptive only.
No checkpoint is chosen by score; ck800 stays primary whatever ck700 shows. Provenance stays at most PARTIALLY VERIFIED.
