#!/usr/bin/env bash
# PREREG_AMENDMENT_13 + 14 scoring of one saved point. Usage: run_a13_score.sh <arm> <epoch> <ckpt> <gpu> <full|fixed|mid>
#  full  (conv / valopt / div / cap): training template 5 sets x 5 seeds (A14 per-request seeds) + P and Hpre (merged; A10 pipeline,
#        per-request seeds, 5 sets x 3 seeds) + MATH-500 probe
#  fixed (epochs 1,3,10,20,50): the same minus Hpre (A14 budget trade)
#  mid   (epochs 15,25,...,45 that are not already points): training template, variation set 1, 5 seeds
ARM=$1; K=$2; CK=$3; G=$4; KD=${5:-full}; W=/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026
X=$W/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1; S=$X/scripts; M7=deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
EV=$X/results/a13_eval; PR=$X/results/a13_probe; OUT=$X/results/a13; mkdir -p $EV $PR $OUT $W/a13/merged
source "$W/dispatch/job_env.sh" 2>/dev/null || source "$(dirname "$0")/cluster_job_env.sh"
export TMPDIR=$W/tmp HF_HUB_OFFLINE=1 TOKENIZERS_PARALLELISM=false PYTHONNOUSERSITE=1; unset PYTHONPATH; cd $W
N=A13-$ARM-e$K
SETS="1 2 3 4 5"; [ $KD = mid ] && SETS="1"
for v in $SETS; do c=${N}T-v$v; [ -f $EV/${c}_summary.json ] || CUDA_VISIBLE_DEVICES=$G VARIATION_GUARD_LOG=/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026/dispatch/variation_guard_overrides.log $W/venv/bin/python $S/eval_run_snap.py --allow-near-copies --prompt-format eric_train --variation-snapshot $v --model $M7 --lora $CK --cell $c --out-dir $EV || echo "FAILED $c"; done
[ $KD = mid ] && { echo "SCORE_DONE $N mid $(date)"; exit 0; }
[ -f $PR/${N}_probe_summary.json ] || CUDA_VISIBLE_DEVICES=$G $W/venv/bin/python $S/math500_probe.py --cell $N --lora $CK --out-dir $PR || echo "FAILED probe $N"
ARMS=P; [ $KD = full ] && ARMS=P,Hpre
if ! grep -q "\"P\": \"done\"" $OUT/${N}__summary.json 2>/dev/null || { [ $KD = full ] && ! grep -q '"Hpre": "done"' $OUT/${N}__summary.json; }; then
  M=$W/a13/merged/$N
  [ -f $M/config.json ] || CUDA_VISIBLE_DEVICES= $W/venv/bin/python $S/a10_merge.py --base $M7 --adapter $CK --dst $M
  CUDA_VISIBLE_DEVICES=$G $W/venv_a10/bin/python $S/a10_pipeline.py --name $N --model $M --out $OUT --arms $ARMS && rm -rf $M || echo "FAILED pipe $N"
fi
echo "SCORE_DONE $N $KD $(date)"
