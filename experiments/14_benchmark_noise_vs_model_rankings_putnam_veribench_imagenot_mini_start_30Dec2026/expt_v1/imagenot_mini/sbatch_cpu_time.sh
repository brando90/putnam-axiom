#!/bin/bash
# ImageNot-mini-CPU timing: 1 epoch (full reduced epoch) of one arch on imagenet100. Submit with e.g.
#   sbatch -c 8 --array=1-10 sbatch_cpu_time.sh      (ARCHS list below; array index = arch index)
#SBATCH --job-name=inm_cpu_time
#SBATCH --partition=normal
#SBATCH --time=00:50:00
#SBATCH --nice=100
#SBATCH --mem=16G
#SBATCH --output=/scratch/groups/sanmi/brando9/at4594/logs/cputime_%A_%a.out
W=/scratch/groups/sanmi/brando9/at4594; PY=/home/users/brando9/venvs/main/bin/python
ARCHS=(alexnet vgg11_bn resnet18 resnet50 densenet121 googlenet mobilenet_v3_large efficientnet_b0 convnext_tiny vit_s8)
arch=${ARCHS[$((SLURM_ARRAY_TASK_ID-1))]}
cd $W/code
echo "== $arch cpus=$SLURM_CPUS_PER_TASK host=$(hostname) $(lscpu | grep 'Model name' | sed 's/  */ /g')"
$PY train_cpu.py --arch $arch --dataset imagenet100 --seed 0 --epochs 1 --res ${RES:-32} --ntrain_per_class ${NPC:-300} --ntest_cap 2000 --data_dir $W/data --out $W/timing_cpu/c${SLURM_CPUS_PER_TASK}
