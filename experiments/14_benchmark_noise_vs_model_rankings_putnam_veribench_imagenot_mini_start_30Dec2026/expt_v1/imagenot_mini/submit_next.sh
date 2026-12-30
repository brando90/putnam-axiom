#!/bin/bash
# Runs ON SHERLOCK. Submits the next block of manifest lines as an array, sized to the free slots under the gpu-partition QOS
# submit cap (100 jobs/user, arrays count per task; Brando's own jobs share it). Safe to call repeatedly (state file keeps the next index).
# Hard limits: total ImageNot-mini training tasks <= 54 (manifest length), margin of free slots left for Brando's own submissions.
W=/scratch/groups/sanmi/brando9/at4594; CAP=${CAP:-100}; MARGIN=${MARGIN:-10}; TOTAL=$(wc -l < $W/code/manifest.txt)
state=$W/code/next_index.txt; next=$(cat $state 2>/dev/null || echo 1)
used=$(squeue --me -r -h -p gpu | wc -l); free=$(( CAP - used - MARGIN ))
left=$(( TOTAL - next + 1 ))
n=$(( free < left ? free : left ))
echo "gpu submitted=$used free(after margin $MARGIN)=$free next=$next left=$left -> submitting $n"
[ "$n" -le 0 ] && exit 0
cd $W/code && sbatch --array=${next}-$(( next + n - 1 )) sbatch_array.sh && echo $(( next + n )) > $state
