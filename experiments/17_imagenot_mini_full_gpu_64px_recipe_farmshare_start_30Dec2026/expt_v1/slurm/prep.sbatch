#!/bin/bash
#SBATCH --job-name=inm_prep
#SBATCH --partition=normal
#SBATCH --time=04:00:00
#SBATCH -c 8
#SBATCH --mem=48G
#SBATCH --mail-type=END,FAIL
#SBATCH --mail-user=brandojazz@gmail.com,brando.science@gmail.com
#SBATCH --output=/scratch/users/brando9/at4628/logs/prep_%j.out
set -e
W=/scratch/users/brando9/at4628
PY=/home/users/brando9/venvs/fs_hf/bin/python
cd $W/code
$PY prep_data.py --work $W --classes $W/code/meta/classes.json --ntrain 650 --ntest 100 --nproc 8
