# PREREG AMENDMENT 01 — evaluate the recovered Mar 31 2025 LoRA checkpoints (12-04-2026)

**As of:** 12-04-2026 ~16:45 PST. Written and committed BEFORE any evaluation of these checkpoints. Amends `PREREG_snap_run_04Dec2026.md` (all its rules still apply).

## What was found (read-only forensic search, SNAP skampere1)

`/lfs/skampere1/0/ericc27/lora_finetuned_llama/` (owner `ericc27`, Eric Chen's SNAP account), dir mtime 2025-04-01 03:17 PDT:
- `checkpoint-700/` (2025-03-31 05:38 PDT), `adapter_model.safetensors` sha256 `d72ea7b61eb54f5638c1b7f2190af11d6cc664e0bb4efc2d13f3cc3dc173b466`
- `checkpoint-800/` (2025-03-31 05:50 PDT), `adapter_model.safetensors` sha256 `b74ef7b20d1b7b8ea76c3005ef8cfd2f0dd90c0b64b688bc177e8359cfd581e1`
- `adapter_config.json`: base `deepseek-ai/DeepSeek-R1-Distill-Qwen-14B` (**14B, not 7B**), LoRA r=8, alpha=32, dropout 0.1, `q_proj`,`v_proj`.
- `trainer_state.json` (ckpt-800): `num_train_epochs` 50, `max_steps` 800, `global_step` 800, final `epoch` 49.98, loss 1.31 (step 10) → 0.021 (step 800); 4 rng_state files (world size 4).
- `training_args.bin` (parsed with `pickletools`, not unpickled): output_dir `./lora_finetuned_llama`, logging_dir `runs/Mar31_04-07-54_skampere1`, per-device batch 1, grad-accum 8, lr 2e-4, `cosine_with_restarts`, warmup 50, save_steps 100, save_total_limit 2, seed 42. Effective batch 32 → ~16.3 steps/epoch on 522 rows → 800 steps ≈ 50 epochs.

This is a candidate for the rebuttal run (date, LoRA settings and "trained until overfit" match), but nothing yet links it to the published numbers; it contradicts the stated 7B model.

## Added cells (fixed list)

| Cell | Base | Adapter |
|---|---|---|
| E14-base | `deepseek-ai/DeepSeek-R1-Distill-Qwen-14B` | none |
| E14-ck800 | same | Eric ckpt-800 (end of training; primary) |
| E14-ck700 | same | Eric ckpt-700 (secondary) |

Same prompts, decoding (T 0.9, top-p 0.95, 2048 tokens, stop `Problem:\n`), seeds 0/1/2, grader and statistics as the PREREG. Gaps for E14-ck* use E14-base as the before-condition. The adapters are evaluated from a byte-identical copy (hashes above checked before use).

## Interpretation rules (fixed now)

- Apply PREREG criteria 1–3 to E14-ck800 vs E14-base, and also report its after-accuracies against the published 80/33.
- "Statistically compatible with the published after-numbers" = published 80 and 33 both inside the 95% CIs of E14-ck800's original and variation accuracies.
- Even if compatible, the provenance verdict is at most PARTIALLY VERIFIED (no eval logs link this checkpoint to the reported table), and the paper's "7B" statement would be CONTRADICTED by the checkpoint if this run is the source.
- E14-base differing from the published 23/12 baselines is expected (those were taken from the 7B row of the main table per Eric, 05-29-2025) and is reported, not used to reject.
