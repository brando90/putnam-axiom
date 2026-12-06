#!/usr/bin/env bash
# CPU-only finisher: when the A13 scoring queue is empty and no sec34-disp-a13s-* job runs, run a13_analyze.py once (writes results/A13_FINAL_06Dec2026.md). No GPU, no relaunch.
W=/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026; X=$W/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1
while true; do
  if [ ! -s $W/dispatch/queue.txt ] && ! tmux ls 2>/dev/null | grep -q "^sec34-disp-a13s-"; then break; fi
  sleep 120
done
echo "$(date "+%F %T") A13_QUEUE_DRAINED, running analysis" >> $W/dispatch/log.txt
cd $W && PYTHONNOUSERSITE=1 $W/venv/bin/python $X/scripts/a13_analyze.py > $W/dispatch/a13_analyze_final.log 2>&1
echo "$(date "+%F %T") A13_ANALYSIS_DONE exit=$?" >> $W/dispatch/log.txt
