#!/usr/bin/env bash
# A12/A13 GPU dispatcher (PREREG_AMENDMENT_12/13). Pops "name|command" lines from $Q (command uses {GPU}) onto idle skampere1 GPUs 2-7.
# A GPU is used only if: no A10/A11 worker session owns it, no dispatched job runs on it, and memory.used < 1000 MiB on 2 polls 60 s apart.
# GPUs 0 and 1 (other users) are never considered.
W=/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026; Q=$W/dispatch/queue.txt; L=$W/dispatch/log.txt; mkdir -p $W/dispatch; touch $Q
declare -A seen
idle_since_empty=0
while true; do
  for g in 2 3 4 5 6 7; do
    tmux ls 2>/dev/null | grep -qE "^sec34-(a10|a11)-gpu$g:|^sec34-disp-.*-g$g:" && { seen[$g]=0; continue; }
    mem=$(nvidia-smi -i $g --query-gpu=memory.used --format=csv,noheader,nounits | tr -d ' ')
    if [ "$mem" -lt 1000 ]; then seen[$g]=$(( ${seen[$g]:-0} + 1 )); else seen[$g]=0; fi
    [ "${seen[$g]}" -ge 2 ] || continue
    JOB=$(flock $Q.lock bash -c "head -n1 $Q; sed -i '1d' $Q")
    [ -z "$JOB" ] && continue
    N=${JOB%%|*}; C=${JOB#*|}; C=${C//\{GPU\}/$g}
    tmux new-session -d -s "sec34-disp-$N-g$g" "source $W/dispatch/job_env.sh 2>/dev/null || source $W/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/scripts/cluster_job_env.sh; $C >> $W/dispatch/$N.log 2>&1"
    echo "$(date '+%F %T') GPU$g START $N" >> $L; seen[$g]=0
  done
  if [ ! -s $Q ] && ! tmux ls 2>/dev/null | grep -q '^sec34-disp-'; then idle_since_empty=$((idle_since_empty+1)); else idle_since_empty=0; fi
  [ $idle_since_empty -ge 30 ] && { echo "$(date '+%F %T') DISPATCH_DONE" >> $L; exit 0; }
  sleep 60
done
