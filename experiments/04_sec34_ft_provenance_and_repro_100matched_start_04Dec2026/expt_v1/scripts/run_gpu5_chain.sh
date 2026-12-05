#!/usr/bin/env bash
# GPU 5 chain (12-04-2026 ~19:45 PT): the rest of AMENDMENT 06, then AMENDMENT 08 primary, AMENDMENT 07, AMENDMENT 08
# snapshots and secondary, then the L14B size sweep (AMENDMENT 05). Every cell is skipped if its summary already exists.
set -uo pipefail
W=/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026
X=$W/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1
EV=$X/results/snap_eval_04Dec2026; R=$W/recovered/lora_finetuned_llama; B14=deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
G=5
# skampere1 / is 100% full (12-04 19:45 PT); keep temp files on /lfs
export TMPDIR=$W/tmp; mkdir -p $TMPDIR
GPU_E=$G bash $X/scripts/run_a06.sh >> $W/logs/a06.log 2>&1
unset PYTHONPATH; . $W/venv/bin/activate; export HF_HUB_OFFLINE=1 TOKENIZERS_PARALLELISM=false
(cd $R && sha256sum -c --quiet $R/SHA256SUMS) || { echo "adapter hash mismatch"; exit 7; }
GR="python $X/scripts/eval_run_snap.py --prompt-format harness_exact --decoding greedy --dtype float16 --model $B14 --out-dir $EV"
run() { c=$1; shift; [ -f $EV/${c}_summary.json ] || CUDA_VISIBLE_DEVICES=$G "$@" --cell $c; }
{
echo "A08 primary $(date)"
run E14G-ck800 $GR --lora $R/checkpoint-800
run E14G-base $GR
echo "STAGE_DONE A08-primary $(date)"
} >> $W/logs/a08.log 2>&1
{
echo "A07 on GPU $G $(date)"
P="python $X/scripts/eval_run_snap.py --prompt-format harness_exact --model $B14 --out-dir $EV"
run E14H-ck800 $P --lora $R/checkpoint-800
run E14H-base $P
run E14H-ck700 $P --lora $R/checkpoint-700
echo "STAGE_DONE A07 $(date)"
} >> $W/logs/a07.log 2>&1
{
for k in 2 3 4 5; do run E14G-ck800-v$k $GR --seeds 0 --variation-snapshot $k --lora $R/checkpoint-800; done
for k in 2 3 4 5; do run E14G-base-v$k $GR --seeds 0 --variation-snapshot $k; done
echo "STAGE_DONE A08-snapshots $(date)"
run E14G-ck700 $GR --lora $R/checkpoint-700
echo "STAGE_DONE A08-secondary $(date)"
} >> $W/logs/a08.log 2>&1
export GPU=$G; bash $X/scripts/run_size.sh $B14 14B LC "" > $W/logs/size_L14B.log 2>&1
