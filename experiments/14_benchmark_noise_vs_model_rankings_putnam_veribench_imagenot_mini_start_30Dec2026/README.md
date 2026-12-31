# Experiment 14: Does systematic benchmark noise change model rankings? ImageNot-style test on Putnam-AXIOM, VeriBench and a scaled-down ImageNot (12-30-2026)

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/14_benchmark_noise_vs_model_rankings_putnam_veribench_imagenot_mini_start_30Dec2026/README.md>

**TLDR:** Tests the claim of "ImageNot: A contrast with ImageNet preserves model rankings" (Olawale Salaudeen and Moritz Hardt, arXiv 2404.02112) on our own benchmarks: when noise or key errors hit every model, do rankings stay put while absolute scores drop? Status: E1 (Putnam-AXIOM) and E3 (VeriBench) are complete on archived per-item scores at $0; E2 (scaled-down ImageNot reproduction, train from scratch) ran as a reduced CPU recipe (60 runs): ranking tau 0.911, equal to seed noise; the full GPU recipe did not run. See [`results.md`](results.md).

## Hypothesis and decision criterion
- **Question (Brando Miranda, 12-30-2026):** if the noise or penalty is systematic enough that all models are penalized the same way, only absolute values change and the ranking does not.
- **Decision criterion:** Kendall tau-b with a 95% bootstrap interval against a sampling floor, plus the absolute-score shift (full definition in [`PROTOCOL.md`](PROTOCOL.md)). We also report where rankings DO change, so the answer is not one-sided.

## Dependencies
- E1: Experiment 11 `expt_v1/results/slot_scores.csv` (archived outputs of 15 models, released keys vs draft keys). Draft keys are unreviewed.
- E3: brando90/veribench `experiments/116_*/expt_v10_*/data/` (copied to `expt_v1/inputs/`).
- E2: public Hugging Face datasets (ImageNet-1k 64 px, Places365), Sherlock (Stanford) GPU or CPU partitions, PyTorch 2.6 and torchvision 0.21.

## Structure
`expt_v1/scripts/` (E1, E1c, E3 analyses and tables), `expt_v1/results/` (JSON, tables, logs), `expt_v1/plots/`, `expt_v1/inputs/` (VeriBench matrices), `expt_v1/imagenot_mini/` (E2 code, class lists, manifest, aggregation), [`results.md`](results.md), [`CKPT_exp14_ranking_noise.md`](CKPT_exp14_ranking_noise.md).

## Status (12-30-2026)
E1, E1c, E3 complete. E2 complete in its reduced CPU form (see `results.md`); the full GPU recipe ran afterwards as [Experiment 17](../17_imagenot_mini_full_gpu_64px_recipe_farmshare_start_30Dec2026/results.md) (tau-b 0.889 [0.722, 0.944]).

**TLDR-end:** [putnam-axiom: ranking-vs-noise] Systematic key errors on Putnam-AXIOM and VeriBench leave model rankings essentially unchanged while simulated absolute scores move about 8 to 39 pp (the real key change moves them up to 12 pp), but independent per-cell noise and errors that favour weaker models do reorder them.
