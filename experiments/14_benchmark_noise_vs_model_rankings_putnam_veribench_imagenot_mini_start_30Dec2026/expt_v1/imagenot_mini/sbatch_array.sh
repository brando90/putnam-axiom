#!/bin/bash
# ImageNot-mini training array. One task = RUNS_PER_TASK consecutive lines of manifest.txt (default 1: one (arch,dataset,seed)).
# Submit (<=54 tasks, 9 archs x 2 datasets x 3 seeds):
#   cd $W/code && sbatch --array=1-54 sbatch_array.sh
# NOTE: sbatch options are on the #SBATCH lines; the Sherlock gpu QOS allows at most 100 submitted jobs/user (arrays count per task).
#SBATCH --job-name=inm_train
#SBATCH --partition=gpu
#SBATCH --gres=gpu:1
#SBATCH --time=01:00:00
#SBATCH --nice=100
#SBATCH -c 4
#SBATCH --mem=24G
#SBATCH --requeue
#SBATCH --output=/scratch/groups/sanmi/brando9/at4594/logs/train_%A_%a.out
W=/scratch/groups/sanmi/brando9/at4594
PY=/home/users/brando9/venvs/main/bin/python
RUNS_PER_TASK=${RUNS_PER_TASK:-1}
cd $W/code
first=$(( (SLURM_ARRAY_TASK_ID - 1) * RUNS_PER_TASK + 1 )); last=$(( first + RUNS_PER_TASK - 1 ))
for ln in $(seq $first $last); do
  read arch ds seed < <(sed -n "${ln}p" manifest.txt) || true
  [ -z "$arch" ] && continue
  if [ -f $W/results/${arch}_${ds}_s${seed}.json ]; then echo "skip done $arch $ds $seed"; continue; fi
  echo "== line $ln $arch $ds seed=$seed host=$(hostname) $(date)"; nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
  $PY train.py --arch $arch --dataset $ds --seed $seed --data_dir $W/data --out $W/results
done
