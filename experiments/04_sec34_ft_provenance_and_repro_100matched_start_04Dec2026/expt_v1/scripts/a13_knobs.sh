#!/usr/bin/env bash
# PREREG_AMENDMENT_13 knob stage (no GPU while waiting). After all 7 grid arms finish training, pick the best-behaved LR by PA curves only:
# lowest minimum val loss among arms that did not diverge. Queue batch {8,32} x warmup {0,50} at that LR (batch 32 / warmup 50 = the grid arm).
W=/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026; S=$W/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/scripts
ARMS="lr1e-6 lr3e-6 lr1e-5 lr3e-5 lr1e-4 lr3e-4 lr1e-3"
while true; do n=0; for a in $ARMS; do [ -f $W/runs/train_A13_$a/a13_points.txt ] && n=$((n+1)); done; [ $n -eq 7 ] && break; sleep 300; done
BEST=$(python3 - <<'PY'
import json, os
W="/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026"; best=None
for a in "lr1e-6 lr3e-6 lr1e-5 lr3e-5 lr1e-4 lr3e-4 lr1e-3".split():
    d=f"{W}/runs/train_A13_{a}"
    try: dec=json.load(open(f"{d}/stop_decision.json")).get("decision")
    except Exception: dec=None
    if dec and dec["reason"].startswith("DIVERGED"): continue
    ev=json.load(open(f"{d}/val_curve.json"))["epoch_eval_loss"]; v=[x for x in ev.values() if x==x]
    if v and (best is None or min(v)<best[1]): best=(a,min(v))
print(best[0])
PY
)
LR=${BEST#lr}; echo "$(date '+%F %T') best-behaved LR by PA val curves: $LR" | tee $W/dispatch/a13_best_lr.txt
( flock 9
  echo "a13t-$BEST-b8w50|bash $S/run_a13_arm.sh $BEST-b8w50 {GPU} $LR 4 50" >> $W/dispatch/queue.txt
  echo "a13t-$BEST-b32w0|bash $S/run_a13_arm.sh $BEST-b32w0 {GPU} $LR 16 0" >> $W/dispatch/queue.txt
  echo "a13t-$BEST-b8w0|bash $S/run_a13_arm.sh $BEST-b8w0 {GPU} $LR 4 0" >> $W/dispatch/queue.txt ) 9>$W/dispatch/queue.txt.lock
