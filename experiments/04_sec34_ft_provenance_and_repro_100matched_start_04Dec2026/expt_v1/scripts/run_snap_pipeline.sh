#!/usr/bin/env bash
# SNAP 12-04-2026 pipeline for PREREG_snap_run_04Dec2026.md. Usage: run_snap_pipeline.sh <stage>
# stages: base_eval (GPU $GPU_BASE), train_L (GPU $GPU_L), train_M (GPU $GPU_M), eval_L, eval_M
set -euo pipefail
W=${W:-/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026}   # Sherlock: W=$SCRATCH/sec34_ft_recovery_04Dec2026
EXP=$W/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026
RUNS=${RUNS:-$W/runs}            # checkpoints (large, not committed)
EV=${EV:-$EXP/expt_v1/results/snap_eval_04Dec2026}   # per-item graded generations (committed)
unset PYTHONPATH
. $W/venv/bin/activate
export HF_HUB_OFFLINE=1 TOKENIZERS_PARALLELISM=false
mkdir -p $RUNS $EV
stage=$1
ckpt_for_epoch() {  # $1 run dir, $2 epoch -> checkpoint dir whose trainer_state epoch == $2
  python - "$1" "$2" <<'PY'
import json,sys,glob,os
for d in sorted(glob.glob(os.path.join(sys.argv[1],"checkpoint-*")), key=lambda p:int(p.rsplit("-",1)[1])):
    e=json.load(open(os.path.join(d,"trainer_state.json")))["epoch"]
    if abs(e-float(sys.argv[2]))<1e-6: print(d); break
PY
}
case $stage in
  base_eval) CUDA_VISIBLE_DEVICES=$GPU_BASE python $EXP/expt_v1/scripts/eval_run_snap.py --cell base --out-dir $EV ;;
  train_L|train_M)
    C=${stage#train_}
    CUDA_VISIBLE_DEVICES=$([ $C = L ] && echo $GPU_L || echo $GPU_M) python $EXP/expt_v1/scripts/train_sft.py --candidate $C --run \
      --historical-train-on-all-522 --train-file $W/putnam-axiom/data/Putnam_AXIOM_Original_v3.json \
      --matched-originals $W/putnam-axiom/data/Putnam-AXIOM_Variations_v4/original.json --output-dir $RUNS/train_$C ;;
  eval_L)
    E5=$(ckpt_for_epoch $RUNS/train_L 5); echo "L-ep5 checkpoint: $E5" | tee $EV/L-ep5_checkpoint.txt
    CUDA_VISIBLE_DEVICES=$GPU_L python $EXP/expt_v1/scripts/eval_run_snap.py --cell L-ep5 --lora $E5 --out-dir $EV
    CUDA_VISIBLE_DEVICES=$GPU_L python $EXP/expt_v1/scripts/eval_run_snap.py --cell L-ep10 --lora $RUNS/train_L/final --out-dir $EV ;;
  eval_M)
    CUDA_VISIBLE_DEVICES=$GPU_M python $EXP/expt_v1/scripts/eval_run_snap.py --cell M-ep10 --lora $RUNS/train_M/final --out-dir $EV ;;
  eval_E14)   # PREREG_AMENDMENT_01: recovered Mar 31 2025 LoRA (14B base); adapters copied to $W/recovered with sha256 check
    B14=deepseek-ai/DeepSeek-R1-Distill-Qwen-14B; R=$W/recovered/lora_finetuned_llama
    (cd $R && sha256sum -c $R/SHA256SUMS) || { echo "adapter hash mismatch"; exit 7; }
    CUDA_VISIBLE_DEVICES=$GPU_E python $EXP/expt_v1/scripts/eval_run_snap.py --cell E14-base --model $B14 --out-dir $EV
    CUDA_VISIBLE_DEVICES=$GPU_E python $EXP/expt_v1/scripts/eval_run_snap.py --cell E14-ck800 --model $B14 --lora $R/checkpoint-800 --out-dir $EV
    CUDA_VISIBLE_DEVICES=$GPU_E python $EXP/expt_v1/scripts/eval_run_snap.py --cell E14-ck700 --model $B14 --lora $R/checkpoint-700 --out-dir $EV ;;
  train_LC|train_MC)   # PREREG_AMENDMENT_02: train to loss convergence (cap 50 epochs, save every epoch)
    C=${stage#train_}
    CUDA_VISIBLE_DEVICES=$GPU python $EXP/expt_v1/scripts/train_sft.py --candidate $C --run \
      --historical-train-on-all-522 --train-file $W/putnam-axiom/data/Putnam_AXIOM_Original_v3.json \
      --matched-originals $W/putnam-axiom/data/Putnam-AXIOM_Variations_v4/original.json --output-dir $RUNS/train_$C ;;
  eval_LC|eval_MC)     # converged checkpoint (primary) + epoch 5 (secondary); fixed by the stop rule, not by score
    C=${stage#eval_}; R=$RUNS/train_$C
    CONV=$(python -c "import json;print(json.load(open('$R/stop_decision.json'))['decision']['converged_epoch'])" 2>/dev/null || echo cap)
    E5=$(ckpt_for_epoch $R 5); echo "$C converged_epoch=$CONV ep5=$E5 final=$R/final" | tee $EV/${C}_checkpoints.txt
    cp $R/stop_decision.json $EV/${C}_stop_decision.json 2>/dev/null
    CUDA_VISIBLE_DEVICES=$GPU python $EXP/expt_v1/scripts/eval_run_snap.py --cell $C-conv --lora $R/final --out-dir $EV
    CUDA_VISIBLE_DEVICES=$GPU python $EXP/expt_v1/scripts/eval_run_snap.py --cell $C-ep5 --lora $E5 --out-dir $EV ;;
esac
echo "STAGE_DONE $stage $(date)"
