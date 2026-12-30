# Checkpoint: Experiment 14 — Benchmark noise vs model rankings (Putnam-AXIOM, VeriBench, ImageNot-mini)

- **Created:** 12-30-2026
- **Task owner:** ultimate_brando9 (Brando's assistant), asked by Brando Miranda on 12-30-2026
- **Current state:** `E1, E1c, E3 COMPLETE (CPU, $0). E2 (ImageNot-mini) code built and smoke-tested; runs pending free GPU capacity or the CPU fallback.`
- **Thinking effort:** `n/a (code)` for the analyses; archived model outputs keep the efforts listed in `results.md`.

## Blockers (E2)
- Sherlock `gpu` submit refused: the per-user submit cap (100) is full of Brando's own jobs; those jobs are not touched.
- CS GPU hosts (skampere1, skampere2, snap): Kerberos KDC unreachable from this machine.
- Fallback: CPU path on Sherlock `normal` (`expt_v1/imagenot_mini/CPU_FALLBACK.md`, if present).

## Resume
```bash
cd ~/putnam-axiom/experiments/14_benchmark_noise_vs_model_rankings_putnam_veribench_imagenot_mini_start_30Dec2026/expt_v1
python3 scripts/e1_putnam_noise_rank_sim.py && python3 scripts/e1_plots_tables.py
python3 scripts/e1c_putnam_orig_vs_variation_rank.py && python3 scripts/make_summary_tables.py
python3 scripts/e3_veribench_noise_rank_sim.py && python3 scripts/e3_plots_tables.py
# E2: see imagenot_mini/ (manifest.txt, sbatch_array.sh, collect.sh, aggregate_rank.py)
```
