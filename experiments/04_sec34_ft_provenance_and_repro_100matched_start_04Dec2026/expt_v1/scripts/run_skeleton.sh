#!/usr/bin/env bash
# ml-training-recipe skeleton checks gate (G1) for A13. Usage: run_skeleton.sh <gpu>
G=$1; W=/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026; E=$W/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026

# Keep temp and compile caches off the root disk (/tmp lives on /, which fills up).
source "$W/dispatch/job_env.sh" 2>/dev/null || source "$(dirname "$0")/cluster_job_env.sh"
cd $W
CUDA_VISIBLE_DEVICES=$G $W/venv/bin/python $E/expt_v1/scripts/a13_skeleton.py --out $E/expt_v1/results/skeleton_checks \
  --data $W/putnam-axiom/data/Putnam_AXIOM_Original_v3.json --matched $W/putnam-axiom/data/Putnam-AXIOM_Variations_v4/original.json
echo "SKELETON_DONE $(date)"
