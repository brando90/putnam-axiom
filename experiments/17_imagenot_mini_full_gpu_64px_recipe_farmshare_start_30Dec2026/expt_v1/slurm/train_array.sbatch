#!/bin/bash
# ImageNot-mini full GPU recipe on FarmShare (L40S): one task = RUNS_PER_TASK=2 consecutive manifest lines (arch, dataset, seed)
#SBATCH --job-name=inm_gpu
#SBATCH --partition=gpu
#SBATCH --qos=gpu
#SBATCH --gres=gpu:1
#SBATCH --time=08:00:00
#SBATCH -c 8
#SBATCH --mem=32G
#SBATCH --requeue
#SBATCH --mail-type=END,FAIL
#SBATCH --mail-user=brandojazz@gmail.com,brando.science@gmail.com
#SBATCH --output=/scratch/users/brando9/at4628/logs/train_%A_%a.out
W=/scratch/users/brando9/at4628
PY=/home/users/brando9/venvs/fs_hf/bin/python
cd $W/code
for ln in $(( 2*SLURM_ARRAY_TASK_ID-1 )) $(( 2*SLURM_ARRAY_TASK_ID )); do
  read arch ds seed < <(sed -n "${ln}p" manifest.txt)
  [ -z "$arch" ] && continue
  if [ -f $W/results/${arch}_${ds}_s${seed}.json ]; then echo "skip done $arch $ds $seed"; continue; fi
  echo "== line $ln $arch $ds seed=$seed host=$(hostname) $(date)"; nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
  $PY train.py --arch $arch --dataset $ds --seed $seed --data_dir $W/data --out $W/results
done
