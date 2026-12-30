#!/bin/bash
#SBATCH --job-name=inm_prep
#SBATCH --partition=normal
#SBATCH --time=02:00:00
#SBATCH -c 8
#SBATCH --mem=48G
#SBATCH --output=/scratch/groups/sanmi/brando9/at4594/logs/prep_%j.out
set -e
W=/scratch/groups/sanmi/brando9/at4594
PY=/home/users/brando9/venvs/main/bin/python
export TMPDIR=${TMPDIR:-/tmp}
cd $W/code
$PY prep_data.py --work $W --classes $W/code/meta/classes.json --ntrain 650 --ntest 100 --nproc 8
