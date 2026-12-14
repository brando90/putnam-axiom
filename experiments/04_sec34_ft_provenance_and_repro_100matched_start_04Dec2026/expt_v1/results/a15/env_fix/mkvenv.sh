set -x
cd /lfs/skampere2/0/brando9/sec34_a15
unset PYTHONPATH; export PYTHONNOUSERSITE=1
export UV_CACHE_DIR=/lfs/skampere2/0/brando9/sec34_a15/uvcache TMPDIR=/lfs/skampere2/0/brando9/sec34_a15/tmp
UV=/lfs/skampere2/0/brando9/.local/bin/uv
$UV pip freeze -p /lfs/skampere2/0/brando9/sec34_ft_recovery_04Dec2026/venv/bin/python > freeze_a8_ref.txt
wc -l freeze_a8_ref.txt
rm -rf venv_score
$UV venv --python 3.11 venv_score
$UV pip install -p venv_score/bin/python -r freeze_a8_ref.txt && venv_score/bin/python -c "
import datasets, pyarrow, transformers, vllm, torch, peft
print('OK', datasets.__version__, pyarrow.__version__, transformers.__version__, vllm.__version__, torch.__version__, peft.__version__, torch.cuda.is_available())" && $UV pip freeze -p venv_score/bin/python > freeze_score.txt && diff freeze_a8_ref.txt freeze_score.txt && touch VENV_SCORE_OK
