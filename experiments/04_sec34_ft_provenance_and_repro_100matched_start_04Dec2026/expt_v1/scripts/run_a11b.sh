#!/usr/bin/env bash
# PREREG_AMENDMENT_11 runner (copy with the logged v4 near-copy override; run_a11.sh was running when the guard landed). Usage: bash run_a11.sh <gpu> <stages>   stages from: train  evalT_r2 evalT_r1 evalT_base  pipe_r2 pipe_r1
# Each stage is idempotent (skips finished outputs), so stages can be split across free GPUs.
G=$1; shift; W=/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026
X=$W/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1; S=$X/scripts; EV=$X/results/snap_eval_04Dec2026; OUT=$X/results/a11
A=$W/a11; M7=deepseek-ai/DeepSeek-R1-Distill-Qwen-7B; mkdir -p $OUT $A/merged
export TMPDIR=$W/tmp HF_HUB_OFFLINE=1 TOKENIZERS_PARALLELISM=false PYTHONNOUSERSITE=1 WANDB_DISABLED=true WANDB_MODE=disabled; unset PYTHONPATH
cd $W
evalT() { local tag=$1 lora=$2; for k in 1 2 3 4 5; do c=A11T-$tag-v$k; [ -f $EV/${c}_summary.json ] && continue
  CUDA_VISIBLE_DEVICES=$G VARIATION_GUARD_LOG=/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026/dispatch/variation_guard_overrides.log $W/venv/bin/python $S/eval_run_snap.py --allow-near-copies --prompt-format eric_train --variation-snapshot $k --model $M7 $lora --cell $c --out-dir $EV || echo "FAILED $c"; done; }
pipe() { local tag=$1; local m=$A/merged/$tag; grep -q '"Hpre": "done"' $OUT/A11-${tag}__summary.json 2>/dev/null && return
  [ -f $m/config.json ] || CUDA_VISIBLE_DEVICES= $W/venv/bin/python $S/a10_merge.py --base $M7 --adapter $A/${tag}_adapter --dst $m || { echo "FAILED merge $tag"; return; }
  CUDA_VISIBLE_DEVICES=$G $W/venv_a10/bin/python $S/a10_pipeline.py --name A11-$tag --model $m --out $OUT --arms P,Hpost,Hpre && rm -rf $m || echo "FAILED pipe $tag"; }
for st in "$@"; do echo "=== $(date '+%F %T') GPU$G stage $st"
  case $st in
    train)
      [ -f $A/r1_adapter/adapter_config.json ] || CUDA_VISIBLE_DEVICES=$G $W/venv/bin/python $A/r1_train.py > $A/r1_train.log 2>&1 || { echo "FAILED r1"; exit 1; }
      [ -f $A/r2_adapter/adapter_config.json ] || CUDA_VISIBLE_DEVICES=$G $W/venv/bin/python $A/r2_train.py > $A/r2_train.log 2>&1 || { echo "FAILED r2"; exit 1; } ;;
    evalT_r2) evalT r2 "--lora $A/r2_adapter" ;;
    evalT_r1) evalT r1 "--lora $A/r1_adapter" ;;
    evalT_base) evalT base7B "" ;;
    pipe_r2) pipe r2 ;;
    pipe_r1) pipe r1 ;;
  esac
done
echo "STAGES_DONE $G $(date)"
