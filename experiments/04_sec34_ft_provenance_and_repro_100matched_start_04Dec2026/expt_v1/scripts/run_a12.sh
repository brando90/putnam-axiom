#!/usr/bin/env bash
# PREREG_AMENDMENT_12 cell. Usage: run_a12.sh <cell> <base_model> <lora_dir|none> <prompt_format> <gpu>
C=$1; M=$2; LO=$3; F=$4; G=$5; W=/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026
X=$W/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1; EV=$X/results/a12_eval; mkdir -p $EV

# Keep temp and compile caches off the root disk (/tmp lives on /, which fills up).
source "$W/dispatch/job_env.sh" 2>/dev/null || source "$(dirname "$0")/cluster_job_env.sh"
cd $W
L=""; [ "$LO" != none ] && L="--lora $LO"
[ -f $EV/${C}_summary.json ] || CUDA_VISIBLE_DEVICES=$G VARIATION_GUARD_LOG=/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026/dispatch/variation_guard_overrides.log $W/venv/bin/python $X/scripts/eval_run_snap.py --allow-near-copies --prompt-format $F --variation-snapshot 1 --model $M $L --cell $C --out-dir $EV || echo "FAILED $C"
echo "CELL_DONE $C $(date)"
