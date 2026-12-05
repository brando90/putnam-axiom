#!/usr/bin/env bash
# Launch the historical-design reproduction. Review PROTOCOL.md before spending a GPU.
# This script does not pick a device. Export CUDA_VISIBLE_DEVICES yourself.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../../../.." && pwd)"
EXP="$(cd "$(dirname "$0")/.." && pwd)"
CANDIDATE="${1:-L}"
OUT="${2:-$EXP/results/train_${CANDIDATE}}"
if [[ -z "${CUDA_VISIBLE_DEVICES:-}" ]]; then
  echo "Set CUDA_VISIBLE_DEVICES to the GPU ids you are allowed to use, then re-run." >&2
  exit 2
fi
python3 "$EXP/scripts/train_sft.py" \
  --candidate "$CANDIDATE" \
  --run \
  --historical-train-on-all-522 \
  --train-file "$ROOT/data/Putnam_AXIOM_Original_v3.json" \
  --matched-originals "$ROOT/data/Putnam-AXIOM_Variations_v4/original.json" \
  --output-dir "$OUT"
echo "Training returned. Evaluate the base model and $OUT/final with scripts/eval_generate.py --run, three seeds, then scripts/analyze_gap.py."
