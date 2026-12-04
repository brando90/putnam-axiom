# CKPT Section 3.4 fine-tune recovery

Created: 12-04-2026
Last updated: 12-04-2026

## State

- Forensic report written. Provenance PARTIALLY VERIFIED. Eric's 05-29-2025 account: LoRA, full-text next-token loss, "full-parameter" was a typo. March 30 script matches the loss. Checkpoint not recovered.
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

- 12-04-2026: Search finished. Rebuttal doc states full-parameter SFT, 5 epochs, 7B. Discord 05-29-2025: Eric says that full-parameter line was a typo and the run was LoRA full-text next-token. March 30 script has no prompt mask. No checkpoint bytes. Re-run blocked.
