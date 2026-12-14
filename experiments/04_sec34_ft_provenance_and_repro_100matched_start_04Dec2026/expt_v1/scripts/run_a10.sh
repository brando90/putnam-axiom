#!/usr/bin/env bash
# PREREG_AMENDMENT_10 worker. Usage: bash run_a10.sh <gpu>. Pops jobs from $W/a10/queue.txt (flock). Job line: name|base|adapter(or none)|arms
# Merges the adapter (fp16, our workspace only) -> scores through a10_pipeline.py (pinned venv_a10) -> deletes the merged dir. Retries a job once.
G=$1; W=/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026
X=$W/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1; S=$X/scripts; OUT=$X/results/a10
Q=$W/a10/queue.txt; mkdir -p $OUT $W/a10/merged $W/a10/logs
export TMPDIR=$W/tmp HF_HUB_OFFLINE=1 TOKENIZERS_PARALLELISM=false PYTHONNOUSERSITE=1; unset PYTHONPATH
cd $W
run_job() {
  IFS='|' read -r NAME BASE AD ARMS <<< "$1"
  [ -f $OUT/${NAME}__summary.json ] && grep -q "\"$(echo $ARMS | awk -F, '{print $NF}')\": \"done\"" $OUT/${NAME}__summary.json && { echo "skip $NAME"; return 0; }
  MODEL=$BASE
  if [ "$AD" != none ]; then
    MODEL=$W/a10/merged/$NAME
    [ -f $MODEL/config.json ] || CUDA_VISIBLE_DEVICES= $W/venv/bin/python $S/a10_merge.py --base $BASE --adapter $AD --dst $MODEL || return 1
  fi
  CUDA_VISIBLE_DEVICES=$G $W/venv_a10/bin/python $S/a10_pipeline.py --name $NAME --model $MODEL --out $OUT --arms $ARMS || return 1
  [ "$AD" != none ] && rm -rf $W/a10/merged/$NAME
  return 0
}
while true; do
  JOB=$(flock $Q.lock bash -c "head -n1 $Q; sed -i '1d' $Q")
  [ -z "$JOB" ] && break
  echo "=== $(date '+%F %T') GPU$G JOB $JOB"
  run_job "$JOB" || { echo "RETRY $JOB"; run_job "$JOB" || echo "FAILED $JOB"; }
done
echo "WORKER_DONE $G $(date)"
