# CKPT Section 3.4 fine-tune recovery

Created: 12-04-2026
Last updated: 12-04-2026

## State

- Forensic report updated 12-04-2026 after `590eabf`. Provenance still PARTIALLY VERIFIED. Recovered artifact is 14B LoRA, step 800, loss 0.0208, no accuracy. 7B weights still missing.
- CPU checks passed: AST, step arithmetic, data join, Source I regrade, prompt jsonl, plan gate.
- GPU phase not started. This host has no `nvidia-smi`, no WandB key, no SNAP SSH key.
- Thinking effort of this audit: max (`claude-opus-5-5-max`). Historical model effort: unknown.

## Next command

On a GPU host, from the repo root, after `export CUDA_VISIBLE_DEVICES=<idle ids>`:

```bash
bash experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/scripts/run_gpu.sh L
bash experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/scripts/run_gpu.sh M
```

Then `eval_generate.py --run` for the base model and the fine-tune, seeds 0, 1, and 2.

## Log

- 12-04-2026: Discord account recorded. Then `590eabf` added Eric's SNAP `trainer_state.json`: 14B LoRA, 800 steps, epoch 49.98, loss 0.0208, no eval metric. Eval of that adapter was preregistered and had not run when the amendment was committed.
