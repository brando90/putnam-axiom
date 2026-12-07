#!/usr/bin/env bash
# PREREG_AMENDMENT_07 runner: waits for an idle skampere1 GPU (<1000 MiB & 0% twice, 60 s apart), then scores E14H cells.
set -uo pipefail
W=/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026
X=$W/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1
EV=$X/results/snap_eval_04Dec2026; R=$W/recovered/lora_finetuned_llama; B14=deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
mine() { ex=""; tmux has-session -t sec34-snap-LC 2>/dev/null && ex="$ex 2"; tmux has-session -t sec34-snap-MC 2>/dev/null && ex="$ex 6"
  tmux has-session -t sec34-sweep-LC 2>/dev/null && ex="$ex 3"; tmux has-session -t sec34-sweep-MC 2>/dev/null && ex="$ex 4"
  tmux has-session -t sec34-a06-L14 2>/dev/null && ex="$ex 5"; tmux has-session -t sec34-size-L15 2>/dev/null && ex="$ex 7"; echo $ex; }
# never take a GPU that one of my own chains is cycling through between cells
idle() { ex=" $(mine) "; nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader,nounits | awk -F', ' '$2<1000 && $3==0 {print $1}' | while read g; do case "$ex" in *" $g "*) ;; *) echo $g;; esac; done; }
G=""; while [ -z "$G" ]; do a=$(idle); sleep 60; b=$(idle); for g in $a; do echo "$b" | grep -qx "$g" && { G=$g; break; }; done; done
echo "A07 on GPU $G $(date)"
unset PYTHONPATH; . $W/venv/bin/activate; export HF_HUB_OFFLINE=1 TOKENIZERS_PARALLELISM=false
(cd $R && sha256sum -c --quiet $R/SHA256SUMS) || { echo "adapter hash mismatch"; exit 7; }
P="python $X/scripts/eval_run_snap.py --prompt-format harness_exact --model $B14 --out-dir $EV"
[ -f $EV/E14H-ck800_summary.json ] || CUDA_VISIBLE_DEVICES=$G $P --cell E14H-ck800 --lora $R/checkpoint-800
[ -f $EV/E14H-base_summary.json ] || CUDA_VISIBLE_DEVICES=$G $P --cell E14H-base
[ -f $EV/E14H-ck700_summary.json ] || CUDA_VISIBLE_DEVICES=$G $P --cell E14H-ck700 --lora $R/checkpoint-700
echo "STAGE_DONE A07 $(date)"
