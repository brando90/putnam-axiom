#!/usr/bin/env bash
# PREREG_AMENDMENT_05: base model cells in both formats. Usage: GPU=<n> bash base_eval_fmt.sh <model> <cell_prefix>
set -uo pipefail
MODEL=$1; P=$2; W=/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026
X=$W/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1; EV=${EV:-$X/results/snap_eval_04Dec2026}
unset PYTHONPATH; . $W/venv/bin/activate; export HF_HUB_OFFLINE=1 TOKENIZERS_PARALLELISM=false
[ -f $EV/${P}_summary.json ] || CUDA_VISIBLE_DEVICES=$GPU python $X/scripts/eval_run_snap.py --cell $P --model $MODEL --out-dir $EV
[ -f $EV/${P}T_summary.json ] || CUDA_VISIBLE_DEVICES=$GPU python $X/scripts/eval_run_snap.py --cell ${P}T --model $MODEL --prompt-format eric_train --out-dir $EV
echo "BASE_DONE $P $(date)"
