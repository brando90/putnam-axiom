#!/bin/bash
# Fetch finished results from Sherlock through the bridge into $1 (default ./collected). Needs: gh signed in, python3.
# Steps: (1) pack on Sherlock, (2) tar.gz + split into 900 kB parts (bridge get hard limit is 1 MiB/file), (3) get each part, (4) cat + untar.
# Then:  /home/agent/.venvs/exp/bin/python aggregate_rank.py --results $OUT/bundle --out $OUT/analysis
set -e
HERE=$(cd "$(dirname "$0")" && pwd); OUT=${1:-$HERE/collected}; mkdir -p "$OUT"
B="python3 /var/lib/agent/notes/tools/sherlock_bridge.py"; W=/scratch/groups/sanmi/brando9/at4594
$B put --overwrite $HERE/pack_results.py $W/code/pack_results.py | tail -1
$B exec "cd $W && /home/users/brando9/venvs/main/bin/python code/pack_results.py $W && rm -f bundle_part_* bundle.tgz && tar -czf bundle.tgz bundle && split -b 900000 -d bundle.tgz bundle_part_ && ls -l bundle_part_* && sha256sum bundle.tgz && squeue --me -n inm_train -h | wc -l"
for p in $($B exec "ls $W/bundle_part_*" | grep bundle_part_); do
  $B get --max-bytes 1048576 $p "$OUT/$(basename $p)"
done
cat "$OUT"/bundle_part_* > "$OUT/bundle.tgz"; sha256sum "$OUT/bundle.tgz"; tar -xzf "$OUT/bundle.tgz" -C "$OUT"; ls "$OUT/bundle" | head
