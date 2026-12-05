#!/usr/bin/env bash
# PREREG_AMENDMENT_13 arm. Usage: run_a13_arm.sh <arm> <gpu> <lr> <grad_accum> <warmup>
# 7B L (LoRA r8/a32 q,v, full-text loss, cosine over the 50-epoch cap, seed 42) on 470 PA rows; 52-row PA val slice (seed 0, never an eval
# problem); stop rule (loss <= 0.03 or <1% for 2 epochs; cap 50) + divergence rule. Then queues scoring of epochs 1,3,10,20,50 (if saved),
# the train-loss-converged epoch ("conv") and the val-loss-optimal epoch ("valopt").
ARM=$1; G=$2; LR=$3; GA=$4; WU=$5; W=/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026
X=$W/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1; S=$X/scripts; M7=deepseek-ai/DeepSeek-R1-Distill-Qwen-7B

# Keep temp and compile caches off the root disk (/tmp lives on /, which fills up).
source "$W/dispatch/job_env.sh" 2>/dev/null || source "$(dirname "$0")/cluster_job_env.sh"
export WANDB_DISABLED=true
OUT=$W/runs/train_A13_$ARM; cd $W
if [ ! -f $OUT/final/adapter_config.json ]; then
  CUDA_VISIBLE_DEVICES=$G $W/venv/bin/python $S/train_sft.py --candidate A13_lr1e-4 --lr-override $LR --warmup-override $WU --run --model $M7 \
    --historical-train-on-all-522 --grad-accum $GA --seed 42 --val-frac 0.1 --val-seed 0 \
    --train-file $W/putnam-axiom/data/Putnam_AXIOM_Original_v3.json --matched-originals $W/putnam-axiom/data/Putnam-AXIOM_Variations_v4/original.json \
    --output-dir $OUT > $OUT.trainlog 2>&1 || echo "TRAIN_FAILED $ARM"
fi
$W/venv/bin/python - "$OUT" <<'PY' > $OUT/a13_points.txt
import json, glob, os, sys
out = sys.argv[1]; cks = {}; hist = []
for d in glob.glob(os.path.join(out, "checkpoint-*")):
    st = json.load(open(os.path.join(d, "trainer_state.json"))); e = st["epoch"]
    if abs(e - round(e)) < 1e-3: cks[round(e)] = d
    if len(st["log_history"]) > len(hist): hist = st["log_history"]
ev = {round(h["epoch"]): h["eval_loss"] for h in hist if "eval_loss" in h}
json.dump({"epoch_eval_loss": ev}, open(os.path.join(out, "val_curve.json"), "w"), indent=1)
try: dec = json.load(open(os.path.join(out, "stop_decision.json"))).get("decision")
except Exception: dec = None
last = max(cks) if cks else None
conv = dec["converged_epoch"] if dec else last
ctag = "conv" if (dec and not dec["reason"].startswith("DIVERGED")) else ("div" if dec else "cap")
valopt = min((k for k in ev if k in cks and ev[k] == ev[k]), key=lambda k: ev[k], default=None)
pts = {k: "fixed" for k in (1, 3, 10, 20, 50) if k in cks}
for k in range(10, 50, 5):  # PREREG_AMENDMENT_14 (d): intermediate checkpoints, training template set 1 only
    if k in cks and k not in pts: pts[k] = "mid"
if conv in cks: pts[conv] = (pts.get(conv, "") + "+" + ctag).strip("+")
if valopt is not None: pts[valopt] = (pts.get(valopt, "") + "+valopt").strip("+")
for k in sorted(pts): print(k, cks[k], pts[k])
PY
cat $OUT/a13_points.txt
: > $W/dispatch/new_$ARM.txt
while read k ck kind; do
  case $kind in *conv*|*valopt*|*div*|*cap*) KD=full;; *fixed*) KD=fixed;; *) KD=mid;; esac
  echo "a13s-$ARM-e$k|bash $S/run_a13_score.sh $ARM $k $ck {GPU} $KD" >> $W/dispatch/new_$ARM.txt; done < $OUT/a13_points.txt
( flock 9; cat $W/dispatch/new_$ARM.txt >> $W/dispatch/queue.txt ) 9>$W/dispatch/queue.txt.lock
echo "ARM_DONE $ARM $(date)"
