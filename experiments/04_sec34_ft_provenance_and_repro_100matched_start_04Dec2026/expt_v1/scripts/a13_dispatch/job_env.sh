# Shared env for skampere1 dispatcher jobs (A12/A13/v5). Source from the launcher, not from a login shell.
# Keeps temp and compile caches off the root disk (`/tmp` and `/var/tmp` live on `/`, which fills up).
# HOME is /lfs/skampere1/0/brando9 (LFS, 5.8T free). Do not point HF_HOME elsewhere: the models already live in ~/.cache/huggingface.
# This file must not set CUDA_VISIBLE_DEVICES; the launcher sets it to a GPU in 2-7. We unset the login default (which is 0).
W="${W:-/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026}"
mkdir -p "$W/tmp" "$W/tmp/torchinductor_brando9" "$HOME/.triton/cache" "$HOME/.cache/torch_extensions" "$HOME/.cache/vllm" "$HOME/.nv/ComputeCache" "$HOME/.cache/torch/kernels"
export TMPDIR="$W/tmp" TMP="$W/tmp" TEMP="$W/tmp"
export TORCHINDUCTOR_CACHE_DIR="${TORCHINDUCTOR_CACHE_DIR:-$W/tmp/torchinductor_brando9}"
export TRITON_CACHE_DIR="${TRITON_CACHE_DIR:-$HOME/.triton/cache}"
export TORCH_EXTENSIONS_DIR="${TORCH_EXTENSIONS_DIR:-$HOME/.cache/torch_extensions}"
export VLLM_CACHE_ROOT="${VLLM_CACHE_ROOT:-$HOME/.cache/vllm}"
export CUDA_CACHE_PATH="${CUDA_CACHE_PATH:-$HOME/.nv/ComputeCache}"
export PYTORCH_KERNEL_CACHE_PATH="${PYTORCH_KERNEL_CACHE_PATH:-$HOME/.cache/torch/kernels}"
export HF_HUB_OFFLINE="${HF_HUB_OFFLINE:-1}"
export TOKENIZERS_PARALLELISM=false
export PYTHONNOUSERSITE=1
unset PYTHONPATH
unset CUDA_VISIBLE_DEVICES
