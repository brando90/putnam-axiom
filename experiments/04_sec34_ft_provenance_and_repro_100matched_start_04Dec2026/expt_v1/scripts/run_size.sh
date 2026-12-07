#!/usr/bin/env bash
# PREREG_AMENDMENT_05 §C size sweep runner. Usage: GPU=<n> bash run_size.sh <model> <tag> <candidate LC|MC> <base_cell_prefix>
set -uo pipefail
MODEL=$1; TAG=$2; C=$3; BP=$4; W=/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026
S=$W/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/scripts
unset PYTHONPATH; . $W/venv/bin/activate; export HF_HUB_OFFLINE=1 TOKENIZERS_PARALLELISM=false
[ -n "$BP" ] && GPU=$GPU bash $S/base_eval_fmt.sh $MODEL $BP
OUT=$W/runs/train_${C}_${TAG}
if [ ! -f $OUT/final/adapter_config.json ]; then
  CUDA_VISIBLE_DEVICES=$GPU python $S/train_sft.py --candidate $C --run --model $MODEL --historical-train-on-all-522 \
    --train-file $W/putnam-axiom/data/Putnam_AXIOM_Original_v3.json \
    --matched-originals $W/putnam-axiom/data/Putnam-AXIOM_Variations_v4/original.json --output-dir $OUT || { echo "TRAIN_FAILED $TAG"; exit 3; }
fi
GPU=$GPU bash $S/sweep_eval.sh $OUT ${C/C/}${TAG} $MODEL "1 2 3 4 5 6 7 8 10 conv"
echo "SIZE_DONE $TAG $C $(date)"
