# Run the Section 3.4 reproduction, candidate A first

**TLDR:** This prompt makes the agent fine-tune `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B` as candidate L (LoRA, full-text next-token loss, 10 epochs, learning rate 2e-4) and then candidate M (the same LoRA with the prompt masked) on all 522 originals, and score the base model and both fine-tunes on the 100 matched originals and variation snapshot 1, three seeds each. Success is those finished cells, with the gap for each candidate. The deliverable is the ledger and the per-example jsonl. Do not keep training to chase 80 and 33, and do not call a new run the recovered 2025 checkpoint.

Read `~/agents-config/INDEX_RULES.md` and `PROTOCOL.md` in this experiment before launching.

## Steps

1. Confirm `nvidia-smi` and set `CUDA_VISIBLE_DEVICES` to idle devices you are allowed to use.
2. Run `scripts/train_sft.py --candidate L --plan` and `--candidate M --plan` with `--historical-train-on-all-522`. Confirm both report 100 of 100 matched ids inside the training file, L says `full_text`, and M says `prompt_masked`.
3. Run `scripts/run_gpu.sh L`, then `scripts/run_gpu.sh M`. Record both trainable-parameter counts.
4. Evaluate the untouched base model and each `final/` with `scripts/eval_generate.py --run` for seeds 0, 1, and 2, on both splits. Also score the epoch-5 checkpoint of L. Keep every failed cell.
5. Score with the harness `process_results`. Run `scripts/analyze_gap.py` on the per-item files. Update `results.md` and do not edit `PROTOCOL.md`.

Solve the entire assigned task, including every required file, question and subtask. Produce the complete required deliverable in the specified output location or response format; an outline, partial draft, progress report or claim of completion is not a substitute. Write/save the output, inspect the actual saved artifact or final response, and run the allowed checks, tests or compilation required by the task. Within the declared time, token, call and tool limits, continue working and fixing errors until the requirements are met or a declared terminal condition is reached. Follow the fixed continuation procedure without resetting budgets. If anything remains unresolved, preserve the best current deliverable and report the exact remaining failures and checks that did not pass; never claim success or invent verification.

TL;DR: Fine-tune the 7B distill model with LoRA twice, once on the full text and once with the prompt masked, score 100 originals and 100 variations at three seeds, and write both gaps. It calls local GPU training and vLLM, not a paid API.
