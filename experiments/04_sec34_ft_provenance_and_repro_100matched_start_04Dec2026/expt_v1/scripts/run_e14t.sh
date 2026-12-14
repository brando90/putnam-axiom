#!/usr/bin/env bash
# PREREG_AMENDMENT_04 runner (Grok Bot, 12-04-2026). Usage: GPU_E=<n> bash run_e14t.sh
set -euo pipefail
W=/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026
X=$W/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1
EV=$X/results/snap_eval_04Dec2026; R=$W/recovered/lora_finetuned_llama; B14=deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
unset PYTHONPATH; . $W/venv/bin/activate; export HF_HUB_OFFLINE=1 TOKENIZERS_PARALLELISM=false
(cd $R && sha256sum -c $R/SHA256SUMS) || { echo "adapter hash mismatch"; exit 7; }
P="python $X/scripts/eval_run_snap.py --prompt-format eric_train --model $B14 --out-dir $EV"
CUDA_VISIBLE_DEVICES=$GPU_E $P --cell E14T-base
CUDA_VISIBLE_DEVICES=$GPU_E $P --cell E14T-ck800 --lora $R/checkpoint-800
CUDA_VISIBLE_DEVICES=$GPU_E $P --cell E14T-ck700 --lora $R/checkpoint-700
echo "STAGE_DONE E14T $(date)"
