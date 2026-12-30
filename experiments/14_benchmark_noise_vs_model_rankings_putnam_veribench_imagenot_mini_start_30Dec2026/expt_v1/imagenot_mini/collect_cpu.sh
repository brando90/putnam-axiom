#!/bin/bash
# ImageNot-mini-CPU: fetch finished results from results_cpu/ on Sherlock via the bridge into $1 (default ./collected_cpu).
# Then:  /home/agent/.venvs/exp/bin/python aggregate_rank.py --results $OUT/bundle_cpu --out $OUT/analysis_cpu
set -e
HERE=$(cd "$(dirname "$0")" && pwd); OUT=${1:-$HERE/collected_cpu}; mkdir -p "$OUT"; rm -f "$OUT"/bundlecpu_part_*
B="python3 /var/lib/agent/notes/tools/sherlock_bridge.py"; W=/scratch/groups/sanmi/brando9/at4594
$B put --overwrite $HERE/pack_results.py $W/code/pack_results.py | tail -1
$B exec "cd $W && /home/users/brando9/venvs/main/bin/python code/pack_results.py $W results_cpu bundle_cpu && rm -f bundlecpu_part_* bundle_cpu.tgz && tar -czf bundle_cpu.tgz bundle_cpu && split -b 900000 -d bundle_cpu.tgz bundlecpu_part_ && ls -l bundlecpu_part_* && sha256sum bundle_cpu.tgz && squeue --me -n inm_cpu -h | wc -l"
for p in $($B exec "ls $W/bundlecpu_part_*" | grep bundlecpu_part_); do
  $B get --max-bytes 1048576 $p "$OUT/$(basename $p)"
done
cat "$OUT"/bundlecpu_part_* > "$OUT/bundle_cpu.tgz"; sha256sum "$OUT/bundle_cpu.tgz"; tar -xzf "$OUT/bundle_cpu.tgz" -C "$OUT"; ls "$OUT/bundle_cpu" | head
