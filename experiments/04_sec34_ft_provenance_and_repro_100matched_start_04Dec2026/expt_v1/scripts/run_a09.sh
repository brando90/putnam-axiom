#!/usr/bin/env bash
# PREREG_AMENDMENT_09 runner. Usage: bash run_a09.sh <candidate A09_lr...|A09_lr0|probe_base> <gpu>
# Train (Eric's schedule, effective batch 32, seed 42), then score the fixed epochs in both formats, then the probe.
set -uo pipefail
C=$1; G=$2; W=/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026
X=$W/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1; S=$X/scripts
EV=$X/results/snap_eval_04Dec2026; PR=$X/results/a09_probe; M7=deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
export TMPDIR=$W/tmp HF_HUB_OFFLINE=1 TOKENIZERS_PARALLELISM=false; mkdir -p $TMPDIR $PR; unset PYTHONPATH; . $W/venv/bin/activate
if [ "$C" = probe_base ]; then
  [ -f $PR/A09-base_probe_summary.json ] || CUDA_VISIBLE_DEVICES=$G python $S/math500_probe.py --cell A09-base --out-dir $PR
  echo "STAGE_DONE probe_base $(date)"; exit 0; fi
OUT=$W/runs/train_$C
if [ ! -f $OUT/final/adapter_config.json ]; then
  CUDA_VISIBLE_DEVICES=$G python $S/train_sft.py --candidate $C --run --model $M7 --historical-train-on-all-522 --grad-accum 16 --seed 42 \
    --train-file $W/putnam-axiom/data/Putnam_AXIOM_Original_v3.json \
    --matched-originals $W/putnam-axiom/data/Putnam-AXIOM_Variations_v4/original.json --output-dir $OUT || { echo "TRAIN_FAILED $C"; exit 3; }
fi
ck() { python - "$OUT" "$1" <<'PY'
import json,sys,glob,os
for d in sorted(glob.glob(os.path.join(sys.argv[1],"checkpoint-*")), key=lambda p:int(p.rsplit("-",1)[1])):
    if abs(json.load(open(os.path.join(d,"trainer_state.json")))["epoch"]-float(sys.argv[2]))<1e-3: print(d); break
PY
}
if [ "$C" = A09_lr0 ]; then EPS="1"; else EPS="1 3 10"; fi
for k in $EPS; do
  CK=$(ck $k); [ -n "$CK" ] || { echo "epoch $k not saved in $OUT"; continue; }
  echo "$C-e$k -> $CK" | tee -a $EV/a09_checkpoint_map.txt
  for fmt in harness eric_train; do cell=$C-e$k; [ $fmt = eric_train ] && cell=${cell}T
    [ -f $EV/${cell}_summary.json ] || CUDA_VISIBLE_DEVICES=$G python $S/eval_run_snap.py --cell $cell --model $M7 --lora $CK --prompt-format $fmt --out-dir $EV || echo "FAILED $cell"
  done
  [ -f $PR/$C-e${k}_probe_summary.json ] || CUDA_VISIBLE_DEVICES=$G python $S/math500_probe.py --cell $C-e$k --lora $CK --out-dir $PR || echo "FAILED probe $C-e$k"
done
echo "STAGE_DONE $C $(date)"
