#!/bin/bash
# ImageNot-mini-CPU fallback array (normal partition, CPU only). One task = one manifest_cpu.txt line = (arch, dataset, seed).
# Submit:  cd $W/code && sbatch --array=1-N sbatch_cpu_array.sh      (N = lines of manifest_cpu.txt, <= 60)
# Reduced recipe (identical for every arch and both datasets) is set by the env defaults below; see CPU_FALLBACK.md.
#SBATCH --job-name=inm_cpu
#SBATCH --partition=normal
#SBATCH --time=03:00:00
#SBATCH --nice=100
#SBATCH -c 8
#SBATCH --mem=16G
#SBATCH --requeue
#SBATCH --constraint=CPU_GEN:SKX|CPU_GEN:SIE|CPU_GEN:MLN|CPU_GEN:RME|CPU_GEN:GEN
# (constraint excludes the slow Broadwell E5-2640v4 nodes, so the measured per-epoch times hold; allowed: Skylake 5118, EPYC 8224P/7543/7502/9384X)
#SBATCH --output=/scratch/groups/sanmi/brando9/at4594/logs/cpu_%A_%a.out
W=/scratch/groups/sanmi/brando9/at4594
PY=/home/users/brando9/venvs/main/bin/python
RES=${RES:-32}; NPC=${NPC:-400}; EPOCHS=${EPOCHS:-16}
cd $W/code
read arch ds seed < <(sed -n "${SLURM_ARRAY_TASK_ID}p" manifest_cpu.txt) || true
[ -z "$arch" ] && { echo "no manifest line $SLURM_ARRAY_TASK_ID"; exit 0; }
if [ -f $W/results_cpu/${arch}_${ds}_s${seed}.json ]; then echo "skip done $arch $ds $seed"; exit 0; fi
echo "== line $SLURM_ARRAY_TASK_ID $arch $ds seed=$seed cpus=$SLURM_CPUS_PER_TASK host=$(hostname) $(date) res=$RES npc=$NPC epochs=$EPOCHS"
lscpu | grep 'Model name'
$PY train_cpu.py --arch $arch --dataset $ds --seed $seed --res $RES --ntrain_per_class $NPC --epochs $EPOCHS --data_dir $W/data --out $W/results_cpu
