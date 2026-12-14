#!/bin/bash
# A15 RESCORE (06 Dec 2026). The 05 Dec chain scored nothing: its venv had datasets 2.14.4 with pyarrow 26.0.1, so `import datasets` failed,
# a15_common.utils() put a spec-less stub in sys.modules, and `import transformers` raised "ValueError: datasets.__spec__ is None".
# Fix: a fresh venv (venv_score) = the exact pip freeze of the A7/A8 scoring venv (datasets 3.6.0, vLLM 0.8.5, transformers 4.51.3, peft 0.15.2).
# Scoring is exactly run_a15_chain.sh's eval_arm/eval_cell (same scripts, formats, seeds, max tokens, stop epochs); the only code change is that
# the vLLM memory fraction is read from A15_GPU_UTIL (default 0.85) so the run can share a GPU with other users' jobs.
# usage: run_a15_rescore.sh <BASE_DIR> <GPU> <UTIL> <LANE: a|b>   (idempotent; every step skips if its output exists)
set -uo pipefail
B=$1; G=$2; export A15_GPU_UTIL=$3; LANE=$4
export A15_MAX_BATCHED=${A15_MAX_BATCHED:-}
S=$B/repo/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/scripts
unset PYTHONPATH; export PYTHONNOUSERSITE=1 HF_HUB_OFFLINE=1 TOKENIZERS_PARALLELISM=false TMPDIR=$B/tmp VLLM_WORKER_MULTIPROC_METHOD=spawn CUDA_VISIBLE_DEVICES=$G
[ "$G" = 0 ] || [ "$G" = 1 ] && { echo "GPUs 0 and 1 are never used"; exit 9; }
PY=$B/venv_score/bin/python; RUNS=$B/runs; EV=$B/eval; mkdir -p $EV $B/tmp $B/logs
log() { echo "$(date '+%F %T %Z') [rescore-$LANE gpu$G util$A15_GPU_UTIL] $*" | tee -a $B/logs/rescore_status.txt; }
step() { local done=$1; shift; [ -e "$done" ] && { log "SKIP $done"; return 0; }; log "START $*"; "$@" || { log "FAIL($?) $*"; return 1; }; log "DONE $*"; }
ck() { $PY -c "import json;d=json.load(open('$RUNS/$1_final/stop_decision.json'));print(d['$2'])"; }
eval_cell() {  # cell lora T formats...
  local c=$1 l=$2 T=$3; shift 3
  local la=(); [ "$l" != none ] && la=(--lora $l)
  step $EV/${c}__T${T}__summary.json $PY $S/a15_eval.py --cell $c "${la[@]}" --formats "$@" --max-tokens $T --seeds ${SEEDS:-0 1 2 3 4} --out-dir $EV
}
probe() {  # cell lora|none
  local c=$1 l=$2; local la=(); [ "$l" != none ] && la=(--lora $l)
  step $EV/probe_$c/DONE bash -c "$PY $S/math500_probe.py --cell $c ${la[*]} --out-dir $EV/probe_$c && touch $EV/probe_$c/DONE"
}
eval_arm() {  # arm: epoch 1, mid, stop at 2048 in 3 formats; stop also at 8192 in the decision formats; MATH-500 probe at stop
  local K=$1 st md; st=$(ck $K stop_epoch); md=$(ck $K mid_epoch)
  eval_cell ${K}_stop $RUNS/${K}_final/epoch-$st 2048 eric_train p_raw harness
  eval_cell ${K}_e1 $RUNS/${K}_final/epoch-1 2048 eric_train p_raw harness
  [ "$md" != 1 ] && [ "$md" != "$st" ] && eval_cell ${K}_mid $RUNS/${K}_final/epoch-$md 2048 eric_train p_raw harness
  eval_cell ${K}_stop $RUNS/${K}_final/epoch-$st 8192 eric_train harness
  probe ${K}_stop $RUNS/${K}_final/epoch-$st
}
if [ "$LANE" = a ]; then
  eval_cell base none 2048 eric_train p_raw harness
  eval_arm S
  log "LANE_A_DONE"
else
  eval_cell base none 8192 eric_train harness
  eval_arm C
  probe base none
  # P0 (descriptive, prereg section Evaluation): existing stop-rule 7B adapter and base in the R1 chat template, 2 seeds, 8192
  SEEDS="0 1" eval_cell P0_LC $B/ckpt_train_LC_final 8192 chat_r1
  SEEDS="0 1" eval_cell P0_base none 8192 chat_r1
  log "LANE_B_DONE"
fi
