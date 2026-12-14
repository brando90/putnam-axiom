#!/bin/bash
# A15 FINALIZE (06 Dec 2026). CPU only, no GPU. Waits for the S and C stop scores at 8192 tokens and the three MATH-500 probes,
# then runs a15_analyze.py (unchanged, frozen by PREREG_AMENDMENT_15) on S and C at epochs 1, mid, stop, renders a15_tables.py,
# writes the probe table, and pushes the three result files to PR #8 (create-only, via gh api, no overwrite).
# usage: run_a15_finalize.sh <BASE_DIR>
set -uo pipefail
B=$1
S=$B/repo/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/scripts
EV=$B/eval; OUT=$B/analysis_final; mkdir -p $OUT
PY=$B/venv_score/bin/python
unset PYTHONPATH; export PYTHONNOUSERSITE=1 HF_HUB_OFFLINE=1 CUDA_VISIBLE_DEVICES="" OMP_NUM_THREADS=4
log() { echo "$(date '+%F %T %Z') [a15-final] $*" | tee -a $B/logs/finalize_status.txt; }
need="$EV/S_stop__T8192__summary.json $EV/C_stop__T8192__summary.json $EV/probe_S_stop/DONE $EV/probe_C_stop/DONE $EV/probe_base/DONE"
for i in $(seq 1 1440); do
  ok=1; for f in $need; do [ -e "$f" ] || ok=0; done
  [ $ok = 1 ] && break; sleep 60
done
[ $ok = 1 ] || { log "TIMEOUT waiting for $need"; exit 1; }
log "inputs ready; analysis starts"
nice $PY $S/a15_analyze.py --eval-dir $EV --cells S_e1 S_mid S_stop C_e1 C_mid C_stop --rows-dir $B/rows --T 2048 8192 --out $OUT > $B/logs/analyze_final.log 2>&1 || { log "ANALYZE FAILED"; exit 2; }
$PY $S/a15_tables.py $OUT/analysis.json $OUT/tables.md > /dev/null || { log "TABLES FAILED"; exit 3; }
$PY - <<PYEOF > $OUT/probe.md
import json
print("## MATH-500 forgetting probe (200 fixed MATH-500 problems, zero-shot, the model's own chat template, greedy, max 4096 tokens, never trained on)\n")
print("| model | accuracy | median output tokens | hit the 4096-token limit | contain a boxed answer |\n|---|---|---|---|---|")
for c, n in (("base", "base DeepSeek-R1-Distill-Qwen-7B"), ("S_stop", "S epoch 30"), ("C_stop", "C epoch 30")):
    s = json.load(open("$EV/probe_%s/%s_probe_summary.json" % (c, c)))
    print("| %s | %.1f%% | %d | %.1f%% | %.1f%% |" % (n, s["acc_pct"], s["median_tokens"], s["trunc_pct"], s["boxed_pct"]))
PYEOF
log "analysis, tables, probe table written to $OUT"
P=experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/a15
for f in analysis.md tables.md probe.md analysis.json; do
  $PY -c "import json,base64,sys; json.dump({'message': 'A15 final results (S and C scored with the fixed venv): ' + sys.argv[2], 'branch': 'cursor/sec34-ft-recovery-a3fd', 'content': base64.b64encode(open(sys.argv[1],'rb').read()).decode()}, open(sys.argv[1] + '.push.json','w'))" $OUT/$f $f
  gh api -X PUT repos/brando90/putnam-axiom/contents/$P/final_06Dec2026/$f --input $OUT/$f.push.json --jq .commit.sha >> $B/logs/finalize_status.txt 2>&1 && log "pushed $f" || log "PUSH FAILED $f"
done
log "FINALIZE_DONE"
