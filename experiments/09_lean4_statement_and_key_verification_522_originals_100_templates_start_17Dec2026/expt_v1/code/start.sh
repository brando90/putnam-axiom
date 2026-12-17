#!/bin/bash
# AT-4240: Putnam-AXIOM Lean verification driver launcher (skampere1). resumable.
export PATH=$HOME/.local/bin:/dfs/scratch0/brando9/.nvm/versions/node/v24.14.0/bin:/dfs/scratch0/brando9/bin:$HOME/.elan/bin:$PATH
BASE=/lfs/skampere1/0/brando9/at4240; mkdir -p $BASE; cd $BASE
[ -f $HOME/at4240_pack.tgz ] && tar xzf $HOME/at4240_pack.tgz -C $BASE
LP=/lfs/skampere1/0/brando9/vb90_grading/lean_project
[ -d $LP ] || LP=$(ls -d /lfs/skampere*/0/brando9/*/lean_project 2>/dev/null | head -1)
echo "lean project: $LP; python $(python3 --version 2>&1); start $(date)" >> driver.log
exec 9>$BASE/lock; flock -n 9 || { echo "already running" >> driver.log; exit 0; }
python3 drv/driver.py --pack pack --out out --lean-project $LP --skip-file skip_mac33.txt --workers 16 --compile-par 6 --hours 11 >> driver.log 2>&1
echo "driver exit $? $(date)" >> driver.log
