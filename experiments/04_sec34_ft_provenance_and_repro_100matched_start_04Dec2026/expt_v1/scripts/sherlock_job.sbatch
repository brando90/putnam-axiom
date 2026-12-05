#!/bin/bash
#SBATCH --job-name=sec34-JOBROLE
#SBATCH --partition=gpu
#SBATCH --gpus=1
#SBATCH --constraint=GPU_MEM:80GB
#SBATCH --cpus-per-task=8
#SBATCH --mem=96G
#SBATCH --time=10:00:00
#SBATCH --output=/scratch/users/brando9/sec34_ft_recovery_04Dec2026/logs/%x_%j.out
# Putnam-AXIOM Sec 3.4 L/M reproduction (PREREG_snap_run_04Dec2026.md). Grok Bot for Brando, 12-04-2026.
# ROLE=A: setup env + model, base eval, train/eval LC.  ROLE=B: wait for setup, train/eval MC (PREREG_AMENDMENT_02).
set -uo pipefail
ROLE=${ROLE:?}
export W=/scratch/users/brando9/sec34_ft_recovery_04Dec2026
export HF_HOME=$W/hf PATH=$HOME/.local/bin:$PATH
unset PYTHONPATH
cd $W
echo "host=$(hostname) job=$SLURM_JOB_ID role=$ROLE start=$(date)"; nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
if [ "$ROLE" = A ]; then
  if [ ! -f $W/SETUP_OK ]; then
    [ -d putnam-axiom ] || git clone -q -b cursor/sec34-ft-recovery-a3fd https://github.com/brando90/putnam-axiom.git
    (cd putnam-axiom && git pull -q --ff-only)
    uv venv --python 3.11 venv && . venv/bin/activate
    uv pip install "vllm==0.8.5" "transformers==4.51.3" "peft==0.15.2" "datasets==3.6.0" accelerate sympy "antlr4-python3-runtime==4.11.1" "huggingface_hub[hf_transfer]" || exit 3
    python -c "import torch,vllm,transformers,peft,datasets;print(torch.__version__,vllm.__version__,transformers.__version__,peft.__version__,datasets.__version__)" || exit 4
    uv pip freeze > pip_freeze.txt
    HF_HUB_ENABLE_HF_TRANSFER=1 huggingface-cli download deepseek-ai/DeepSeek-R1-Distill-Qwen-7B --exclude "*.pth" >/dev/null || exit 5
    touch $W/SETUP_OK
  fi
  S=$W/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/scripts/run_snap_pipeline.sh
  export GPU_BASE=0 GPU=0
  bash $S base_eval > $W/logs/base_eval.log 2>&1; echo "base_eval exit=$?"
  bash $S train_LC > $W/logs/train_LC.log 2>&1 && bash $S eval_LC > $W/logs/eval_LC.log 2>&1; echo "LC exit=$?"
else
  for i in $(seq 1 180); do [ -f $W/SETUP_OK ] && break; sleep 60; done
  [ -f $W/SETUP_OK ] || { echo "setup never finished"; exit 6; }
  S=$W/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/scripts/run_snap_pipeline.sh
  export GPU=0
  bash $S train_MC > $W/logs/train_MC.log 2>&1 && bash $S eval_MC > $W/logs/eval_MC.log 2>&1; echo "MC exit=$?"
fi
echo "end=$(date)"
