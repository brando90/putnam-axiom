#!/usr/bin/env bash
# AMENDMENT 05 training-format score of the converged 7B checkpoint (<C>-convT), run on the same GPU right after the
# pipeline's harness-format eval_<C> ends, so the sweep chain does not have to reach 'conv' first. The sweep skips it later.
# Usage: bash convT_after_pipeline.sh <LC|MC> <gpu> <pipeline_pid>
set -uo pipefail
C=$1; G=$2; PID=$3
W=/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026
X=$W/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1
EV=$X/results/snap_eval_04Dec2026
while kill -0 $PID 2>/dev/null; do sleep 30; done
[ -f $W/runs/train_$C/final/adapter_config.json ] || { echo "no final for $C"; exit 3; }
export TMPDIR=$W/tmp; mkdir -p $TMPDIR
unset PYTHONPATH; . $W/venv/bin/activate; export HF_HUB_OFFLINE=1 TOKENIZERS_PARALLELISM=false
[ -f $EV/${C}-convT_summary.json ] || CUDA_VISIBLE_DEVICES=$G python $X/scripts/eval_run_snap.py --cell ${C}-convT --lora $W/runs/train_$C/final --prompt-format eric_train --out-dir $EV
echo "STAGE_DONE ${C}-convT $(date)"
