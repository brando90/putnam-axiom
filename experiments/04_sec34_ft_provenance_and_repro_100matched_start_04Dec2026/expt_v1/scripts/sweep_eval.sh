#!/usr/bin/env bash
# PREREG_AMENDMENT_05 sweep evaluator (Grok Bot 12-04-2026). Idempotent: skips cells whose <cell>_summary.json exists.
# Usage: GPU=<n> bash sweep_eval.sh <run_dir> <prefix> <model> "<epochs>"   (epochs may include 'conv' = <run_dir>/final)
# Every cell is scored in BOTH formats: harness (4-shot lm-eval prompt) -> <prefix>-e<k>, eric_train -> <prefix>-e<k>T.
set -uo pipefail
RUN=$1; PFX=$2; MODEL=$3; EPOCHS=$4
W=/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026
X=$W/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1
EV=${EV:-$X/results/snap_eval_04Dec2026}
unset PYTHONPATH; . $W/venv/bin/activate; export HF_HUB_OFFLINE=1 TOKENIZERS_PARALLELISM=false
ck() { python - "$RUN" "$1" <<'PY'
import json,sys,glob,os
for d in sorted(glob.glob(os.path.join(sys.argv[1],"checkpoint-*")), key=lambda p:int(p.rsplit("-",1)[1])):
    if abs(json.load(open(os.path.join(d,"trainer_state.json")))["epoch"]-float(sys.argv[2]))<1e-3: print(d); break
PY
}
for k in $EPOCHS; do
  if [ "$k" = conv ]; then C=$RUN/final; name=$PFX-conv; [ -f $C/adapter_config.json ] || { echo "no final yet for $RUN"; continue; }
  else C=$(ck $k); name=$PFX-e$k; [ -n "$C" ] || { echo "epoch $k not saved in $RUN (skip, reported as missing)"; continue; }; fi
  echo "$name -> $C" | tee -a $EV/sweep_checkpoint_map.txt
  for fmt in harness eric_train; do
    cell=$name; [ $fmt = eric_train ] && cell=${name}T
    [ -f $EV/${cell}_summary.json ] && { echo "skip $cell (done)"; continue; }
    CUDA_VISIBLE_DEVICES=$GPU python $X/scripts/eval_run_snap.py --cell $cell --model $MODEL --lora $C --prompt-format $fmt --out-dir $EV || echo "FAILED $cell"
  done
done
echo "SWEEP_DONE $PFX $(date)"
