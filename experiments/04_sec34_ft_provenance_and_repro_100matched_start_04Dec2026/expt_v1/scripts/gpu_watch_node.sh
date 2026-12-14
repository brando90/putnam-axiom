#!/bin/bash
# SNAP multi-node GPU watcher (12-04-2026, Grok Bot for Brando). Runs on one node; launches each stage on an idle GPU
# (<1000 MiB, 0% util at two checks 60 s apart). Cross-node dedup: atomic mkdir lock on AFS. Order: E14, LC, MC, base (PREREG_AMENDMENT_02).
# Stop: touch $W/STOP_SNAP_WATCH. Ends after 10 h.
H=$(hostname -s); W=/lfs/$H/0/brando9/sec34_ft_recovery_04Dec2026; export W
LOCK=/afs/cs.stanford.edu/u/brando9/sec34_locks_04Dec2026; mkdir -p $LOCK
S=$W/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/scripts/run_snap_pipeline.sh
unset PYTHONPATH; . $W/venv/bin/activate
declare -A used
idle() { nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader,nounits | awk -F", " "\$2<1000 && \$3==0 {print \$1}"; }
pick() { for g in $(idle); do [ -z "${used[$g]}" ] && { echo $g; return; }; done; }
remaining() { for s in E14 LC MC base; do [ -d $LOCK/$s ] || echo $s; done; }
for i in $(seq 1 600); do
  [ -f $W/STOP_SNAP_WATCH ] && { echo "stop file seen $(date)"; break; }
  st=$(remaining | head -1); [ -z "$st" ] && break
  g=$(pick)
  if [ -n "$g" ]; then sleep 60; if idle | grep -qx "$g"; then
    st=$(remaining | head -1); [ -z "$st" ] && break
    if mkdir $LOCK/$st 2>/dev/null; then
      echo "$H $g $(date)" > $LOCK/$st/owner; used[$g]=1
      echo "$(date) stage $st -> $H GPU $g"; nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader | sed -n "$((g+1))p"
      case $st in
        LC|MC) tmux new-session -d -s sec34-snap-$st "GPU=$g bash $S train_$st > $W/logs/train_$st.log 2>&1 && GPU=$g bash $S eval_$st > $W/logs/eval_$st.log 2>&1" ;;
        base) tmux new-session -d -s sec34-snap-base "GPU_BASE=$g bash $S base_eval > $W/logs/base_eval.log 2>&1" ;;
        E14) tmux new-session -d -s sec34-snap-E14 "GPU_E=$g bash $S eval_E14 > $W/logs/eval_E14.log 2>&1" ;;
      esac
    fi
    continue; fi; fi
  sleep 60
done
echo "watcher end $(date)"
