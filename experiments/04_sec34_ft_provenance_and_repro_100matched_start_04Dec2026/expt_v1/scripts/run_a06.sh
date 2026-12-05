#!/usr/bin/env bash
# PREREG_AMENDMENT_06 runner. Usage: GPU_E=<n> bash run_a06.sh
set -uo pipefail
W=/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026
X=$W/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1
EV=$X/results/snap_eval_04Dec2026; R=$W/recovered/lora_finetuned_llama; B14=deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
unset PYTHONPATH; . $W/venv/bin/activate; export HF_HUB_OFFLINE=1 TOKENIZERS_PARALLELISM=false
(cd $R && sha256sum -c --quiet $R/SHA256SUMS) || { echo "adapter hash mismatch"; exit 7; }
for k in 2 3 4 5; do
  [ -f $EV/E14T-ck800-v${k}_summary.json ] || CUDA_VISIBLE_DEVICES=$GPU_E python $X/scripts/eval_run_snap.py --prompt-format eric_train --variation-snapshot $k --model $B14 --lora $R/checkpoint-800 --cell E14T-ck800-v$k --out-dir $EV
done
for k in 2 3 4 5; do
  [ -f $EV/E14T-base-v${k}_summary.json ] || CUDA_VISIBLE_DEVICES=$GPU_E python $X/scripts/eval_run_snap.py --prompt-format eric_train --variation-snapshot $k --model $B14 --cell E14T-base-v$k --out-dir $EV
done
echo "STAGE_DONE A06 $(date)"
