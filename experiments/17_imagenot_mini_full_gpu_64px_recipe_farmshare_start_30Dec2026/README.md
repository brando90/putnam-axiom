# Experiment 17: ImageNot-mini, full 64 px GPU recipe on FarmShare (12-30-2026)

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/17_imagenot_mini_full_gpu_64px_recipe_farmshare_start_30Dec2026/README.md>

**TLDR:** Experiment 14 ran a reduced CPU version of the ImageNot-style test (32 px, 16 epochs). This experiment runs the planned full recipe on GPUs: 64 px, 650 train images per class, 30 epochs, 9 architectures, ImageNet-100 vs name-disjoint Places-100, 3 seeds, 54 runs trained from scratch on FarmShare L40S GPUs ($0, no Sherlock jobs held or cancelled). Result: ranking preserved up to two near-ties, Kendall tau-b 0.889 [95% CI 0.722, 0.944] (the paper reports tau = 1; not matched exactly), equal to the seed-to-seed tau (0.889 and 0.889). See [`results.md`](results.md).

## Hypothesis and decision criterion
- **Question (Brando Miranda, 12-30-2026):** does a systematic change of benchmark (here a contrast set) change model rankings, as the ImageNot paper (Salaudeen and Hardt, arXiv 2404.02112) says it does not?
- **Decision criterion:** same as [Experiment 14](../14_benchmark_noise_vs_model_rankings_putnam_veribench_imagenot_mini_start_30Dec2026/PROTOCOL.md): Kendall tau-b with a 95% bootstrap interval, compared with the seed-to-seed tau of the same dataset (the sampling floor).

## Dependencies
- Code: Experiment 14 `expt_v1/imagenot_mini/` (`prep_data.py`, `meta/classes.json`, `train.py`, `pack_results.py`, `aggregate_rank.py`), unchanged (train.py md5 `e492b40e5736a4eb842e21e15d2141be`, the same file as on Sherlock).
- Data: public Hugging Face datasets `benjamin-paine/imagenet-1k-64x64` and `ljnlonoljpiljm/places365-256px`, rebuilt on FarmShare with the same `prep_data.py`; array hashes equal those of the Sherlock build (`expt_v1/slurm/data_hashes.txt`).
- Hardware: Stanford FarmShare `gpu` partition (NVIDIA L40S 46 GB), PyTorch 2.13.0+cu130, torchvision 0.28.0, NumPy 2.3.5; analysis with SciPy on the agent machine.

## Structure
`expt_v1/slurm/` (prep and array scripts as submitted, `sacct`, per-run logs), `expt_v1/imagenot_mini/` (manifest, `results_gpu/bundle_gpu` raw runs and per-run test predictions, `results_gpu/analysis_gpu` tables and summary), `expt_v1/plots/`, [`results.md`](results.md), [`CKPT_exp17_imagenot_gpu.md`](CKPT_exp17_imagenot_gpu.md).

## Status (12-31-2026)
9-architecture GPU run COMPLETE (54/54). Addendum DONE (12-31-2026): googlenet (6 more runs, the tenth architecture of Experiment 14, job 2320065) gives 10-architecture Kendall tau-b 0.911 [0.778, 0.956], Spearman 0.976, 2 of 45 pairs flip, googlenet first on both datasets; see `results.md`.

**TLDR-end:** [putnam-axiom: ImageNot GPU] The full 64 px GPU ImageNot-mini run (9 architectures, 3 seeds, 54 runs, FarmShare, $0) keeps the ranking up to two near-ties, Kendall tau-b 0.889 [0.722, 0.944], the same as seed-to-seed tau, so the paper's exact tau = 1 is not reproduced.
