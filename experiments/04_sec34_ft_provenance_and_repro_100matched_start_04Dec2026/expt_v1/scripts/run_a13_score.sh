#!/usr/bin/env bash
# PREREG_AMENDMENT_13 scoring of one saved point: training template (5 sets x 3 seeds), Eric's P + 4-shot harness Hpre (merged, 5 sets x 3 seeds), MATH-500 probe.
ARM=$1; K=$2; CK=$3; G=$4; W=/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026
X=$W/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1; S=$X/scripts; M7=deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
EV=$X/results/a13_eval; PR=$X/results/a13_probe; OUT=$X/results/a13; mkdir -p $EV $PR $OUT $W/a13/merged
export TMPDIR=$W/tmp HF_HUB_OFFLINE=1 TOKENIZERS_PARALLELISM=false PYTHONNOUSERSITE=1; unset PYTHONPATH; cd $W
N=A13-$ARM-e$K
for v in 1 2 3 4 5; do c=${N}T-v$v; [ -f $EV/${c}_summary.json ] || CUDA_VISIBLE_DEVICES=$G $W/venv/bin/python $S/eval_run_snap.py --prompt-format eric_train --variation-snapshot $v --model $M7 --lora $CK --cell $c --out-dir $EV || echo "FAILED $c"; done
[ -f $PR/${N}_probe_summary.json ] || CUDA_VISIBLE_DEVICES=$G $W/venv/bin/python $S/math500_probe.py --cell $N --lora $CK --out-dir $PR || echo "FAILED probe $N"
if ! grep -q '"Hpre": "done"' $OUT/${N}__summary.json 2>/dev/null; then
  M=$W/a13/merged/$N
  [ -f $M/config.json ] || CUDA_VISIBLE_DEVICES= $W/venv/bin/python $S/a10_merge.py --base $M7 --adapter $CK --dst $M
  CUDA_VISIBLE_DEVICES=$G $W/venv_a10/bin/python $S/a10_pipeline.py --name $N --model $M --out $OUT --arms P,Hpre && rm -rf $M || echo "FAILED pipe $N"
fi
echo "SCORE_DONE $N $(date)"
