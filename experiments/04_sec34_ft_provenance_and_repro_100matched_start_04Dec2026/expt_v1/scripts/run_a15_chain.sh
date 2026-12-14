#!/bin/bash
# PREREG_AMENDMENT_15 (A15; requested as "A14", renumbered because AMENDMENT 14 already exists on PR #8): the whole A15 chain on ONE GPU,
# sequential, idempotent (each step skips if its output exists). Primary (arm L + base) first, then the controls (P, S, C).
# usage: run_a15_chain.sh <BASE_DIR> <GPU>
set -uo pipefail
B=$1; G=$2
S=$B/repo/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/scripts
unset PYTHONPATH; export PYTHONNOUSERSITE=1 HF_HUB_OFFLINE=1 TOKENIZERS_PARALLELISM=false TMPDIR=$B/tmp VLLM_WORKER_MULTIPROC_METHOD=spawn CUDA_VISIBLE_DEVICES=$G
PY=$B/venv/bin/python; GEN=$B/gen; ROWS=$B/rows; RUNS=$B/runs; EV=$B/eval; mkdir -p $GEN $ROWS $RUNS $EV $B/tmp $B/logs
log() { echo "$(date '+%F %T %Z') $*" | tee -a $B/logs/chain_status.txt; }
step() { local done=$1; shift; [ -e "$done" ] && { log "SKIP $done"; return 0; }; log "START $*"; "$@" || { log "FAIL($?) $*"; return 1; }; log "DONE $*"; }

# 1. traces: k=8 unaided; k=8 top-up (unaided, indices 8-15) only for problems with no eligible trace; 4 rationalization tries for the rest
step $GEN/sample_k8.jsonl $PY $S/a15_gen.py --mode sample --k 8 --max-tokens 8192 --out $GEN/sample_k8.jsonl || exit 1
step $GEN/topup_k16.jsonl $PY $S/a15_gen.py --mode sample --k 8 --k-offset 8 --only-uncovered --prior $GEN/sample_k8.jsonl --max-tokens 8192 --out $GEN/topup_k16.jsonl || exit 1
step $GEN/rational_k4.jsonl $PY $S/a15_gen.py --mode rationalize --k 4 --prior $GEN/sample_k8.jsonl $GEN/topup_k16.jsonl --max-tokens 8192 --out $GEN/rational_k4.jsonl || exit 1
# 2. rows for all four arms + coverage gate (>= 80% of 522 and >= 80% of the 100 scored); a failed gate STOPS the L/P arms (no further changes)
step $ROWS/build_report.json $PY $S/a15_build.py --gen $GEN/sample_k8.jsonl $GEN/topup_k16.jsonl $GEN/rational_k4.jsonl --out-dir $ROWS || exit 1
COV=$($PY -c "import json;print(json.load(open('$ROWS/build_report.json'))['L_coverage']['gate_pass'])")
log "L coverage gate_pass=$COV"

train_arm() {  # arm epochs: gate at dropout 0.1; on gate failure retry once at dropout 0 (labelled deviation); then the run
  local K=$1 E=$2 OUT=$RUNS/$1 D=0.1
  if [ ! -e $OUT/gate.json ] || ! grep -q '"GATE_PASS": true' $OUT/gate.json; then
    $PY $S/a15_train.py --gate --rows $ROWS/arm${K}_rows.jsonl --build-report $ROWS/build_report.json --out $OUT --epochs $E --lora-dropout 0.1 >> $B/logs/train_$K.log 2>&1
    if [ $? -ne 0 ]; then
      log "GATE FAIL arm $K at dropout 0.1 -> retry dropout 0 (deviation)"; OUT=$RUNS/${K}_d0; D=0
      $PY $S/a15_train.py --gate --rows $ROWS/arm${K}_rows.jsonl --build-report $ROWS/build_report.json --out $OUT --epochs $E --lora-dropout 0 >> $B/logs/train_$K.log 2>&1 \
        || { log "GATE FAIL arm $K at dropout 0: arm stopped"; return 1; }
    fi
  fi
  [ -d $RUNS/${K}_d0 ] && { OUT=$RUNS/${K}_d0; D=0; }
  step $OUT/stop_decision.json $PY $S/a15_train.py --run --rows $ROWS/arm${K}_rows.jsonl --build-report $ROWS/build_report.json --out $OUT --epochs $E --lora-dropout $D || return 1
  ln -sfn $OUT $RUNS/${K}_final
}
ck() { $PY -c "import json;d=json.load(open('$RUNS/$1_final/stop_decision.json'));print(d['$2'])"; }
eval_cell() {  # cell lora T formats...
  local c=$1 l=$2 T=$3; shift 3
  local la=(); [ "$l" != none ] && la=(--lora $l)
  step $EV/${c}__T${T}__summary.json $PY $S/a15_eval.py --cell $c "${la[@]}" --formats "$@" --max-tokens $T --seeds ${SEEDS:-0 1 2 3 4} --out-dir $EV
}
eval_arm() {  # arm: epoch 1, mid, stop at 2048 in 3 formats; stop also at 8192 in the decision formats; MATH-500 probe at stop
  local K=$1 st md; st=$(ck $K stop_epoch); md=$(ck $K mid_epoch)
  eval_cell ${K}_stop $RUNS/${K}_final/epoch-$st 2048 eric_train p_raw harness
  eval_cell ${K}_e1 $RUNS/${K}_final/epoch-1 2048 eric_train p_raw harness
  [ "$md" != 1 ] && [ "$md" != "$st" ] && eval_cell ${K}_mid $RUNS/${K}_final/epoch-$md 2048 eric_train p_raw harness
  eval_cell ${K}_stop $RUNS/${K}_final/epoch-$st 8192 eric_train harness
  step $EV/probe_${K}_stop/DONE bash -c "$PY $S/math500_probe.py --cell ${K}_stop --lora $RUNS/${K}_final/epoch-$st --out-dir $EV/probe_${K}_stop && touch $EV/probe_${K}_stop/DONE"
}

# 3. P0 (descriptive): existing stop-rule 7B (runs/train_LC/final) and base in the R1 chat template, 2 seeds, 8192
SEEDS="0 1" eval_cell P0_LC $B/ckpt_train_LC_final 8192 chat_r1
SEEDS="0 1" eval_cell P0_base none 8192 chat_r1
# 4. base, all formats (2048) + decision formats (8192)
eval_cell base none 2048 eric_train p_raw harness
eval_cell base none 8192 eric_train harness
# 5. PRIMARY: arm L
if [ "$COV" = True ]; then
  train_arm L 20 && eval_arm L
  step $EV/analysis_primary/analysis.json $PY $S/a15_analyze.py --eval-dir $EV --cells L_e1 L_mid L_stop --rows-dir $ROWS --out $EV/analysis_primary
  train_arm P 20 && eval_arm P
fi
# 6. controls
train_arm S 30 && eval_arm S
train_arm C 30 && eval_arm C
CELLS=$(ls $EV | sed -n 's/^\([LPSC]_[a-z0-9]*\)__T2048__summary.json$/\1/p' | sort -u | tr '\n' ' ')
$PY $S/a15_analyze.py --eval-dir $EV --cells $CELLS --rows-dir $ROWS --out $EV/analysis_all
log "CHAIN_DONE"
