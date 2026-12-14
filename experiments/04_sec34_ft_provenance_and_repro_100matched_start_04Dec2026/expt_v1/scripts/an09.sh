W=/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026; X=$W/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1; EV=$X/results/snap_eval_04Dec2026
unset PYTHONPATH; . $W/venv/bin/activate; cd $X
H=""; T=""; for c in A09_lr0-e1 A09_lr1e-5-e1 A09_lr1e-5-e3 A09_lr1e-5-e10 A09_lr5e-5-e1 A09_lr5e-5-e3 A09_lr5e-5-e10 A09_lr2e-4-e1 A09_lr2e-4-e3 A09_lr2e-4-e10; do [ -f $EV/${c}_summary.json ] && H="$H $c"; [ -f $EV/${c}T_summary.json ] && T="$T ${c}T"; done
python scripts/analyze_snap.py --dir $EV --base base --after $H --out $EV/ANALYSIS_A09_harness.json >/dev/null 2>&1
python scripts/analyze_snap.py --dir $EV --base baseT --after $T --out $EV/ANALYSIS_A09_train.json >/dev/null 2>&1
python $W/summ.py $EV/ANALYSIS_A09_harness.json $EV/ANALYSIS_A09_train.json | grep -v L_vs_M | sed -E 's/ \| McN.*//'
