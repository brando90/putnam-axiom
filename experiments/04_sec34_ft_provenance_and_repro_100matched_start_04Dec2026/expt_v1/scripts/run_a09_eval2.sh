#!/usr/bin/env bash
# A09 scoring follower v2 (12-05 09:19 PT fix): 17 optimizer steps per epoch (522 rows / batch 32), max_steps=160 = 9.41 epochs. Epoch 1 = checkpoint-17, epoch 3 = checkpoint-51, "epoch 10" = checkpoint-160 (end of the 10x16-step cosine schedule, 9.41 epochs; no checkpoint at 170).
# steps over 512 of 522 rows, so HF logs epoch 0.98 per epoch and run_a09.sh's epoch==k match finds no checkpoint.
# The end-of-epoch-k save is checkpoint-(16*k). This script waits for the arm's training session to end, then scores
# epochs 1/3/10 (no-op: 1) in both formats plus the probe. Same cells and settings as the amendment.
# Usage: bash run_a09_eval.sh <candidate> <gpu>
set -uo pipefail
C=$1; G=$2; W=/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026
X=$W/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1; S=$X/scripts
EV=$X/results/snap_eval_04Dec2026; PR=$X/results/a09_probe; M7=deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
export TMPDIR=$W/tmp HF_HUB_OFFLINE=1 TOKENIZERS_PARALLELISM=false; mkdir -p $TMPDIR $PR; unset PYTHONPATH; . $W/venv/bin/activate
OUT=$W/runs/train_$C; n=${C#A09_}
while tmux has-session -t sec34-a09-$n 2>/dev/null; do sleep 30; done
[ -f $OUT/final/adapter_config.json ] || { echo "no final for $C"; exit 3; }
if [ "$C" = A09_lr0 ]; then EPS="1"; else EPS="1 3 10"; fi
for k in $EPS; do
  case $k in 1) st=17;; 3) st=51;; 10) st=160;; esac; CK=$OUT/checkpoint-$st; [ -f $CK/adapter_config.json ] || { echo "missing $CK"; continue; }
  echo "$C-e$k -> $CK (epoch $(python -c "import json;print(json.load(open('$CK/trainer_state.json'))['epoch'])"))" | tee -a $EV/a09_checkpoint_map.txt
  for fmt in harness eric_train; do cell=$C-e$k; [ $fmt = eric_train ] && cell=${cell}T
    [ -f $EV/${cell}_summary.json ] || CUDA_VISIBLE_DEVICES=$G python $S/eval_run_snap.py --cell $cell --model $M7 --lora $CK --prompt-format $fmt --out-dir $EV || echo "FAILED $cell"
  done
  [ -f $PR/$C-e${k}_probe_summary.json ] || CUDA_VISIBLE_DEVICES=$G python $S/math500_probe.py --cell $C-e$k --lora $CK --out-dir $PR || echo "FAILED probe $C-e$k"
done
echo "STAGE_DONE eval $C $(date)"
