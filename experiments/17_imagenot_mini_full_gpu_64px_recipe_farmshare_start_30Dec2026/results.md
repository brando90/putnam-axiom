# Experiment 17 results: ImageNot-mini, full 64 px GPU recipe (12-31-2026)

**Status:** COMPLETE for 9 architectures (54/54 runs, all `COMPLETED`, exit 0, no diverged run). Started 12-30-2026 15:21 (Pacific); last run finished 12-31-2026 04:17. Training time was about 4.8 GPU-hours in total (sum of per-run wall times); most of the elapsed time was waiting in the FarmShare queue. Spend $0 (included hardware).

**Headline:** ranking preserved up to two near-ties. Kendall tau-b between the ImageNet-100 ranking and the Places-100 ranking is **0.889 [95% CI 0.722, 0.944]**, Spearman 0.967 [0.867, 0.983], Pearson of accuracies 0.985 (slope 0.86). That equals the seed-to-seed tau of the same dataset (0.889 for ImageNet-100, 0.889 mean and 0.833 minimum for Places-100): changing the dataset moves the ranking no more than retraining does. Mean accuracy over the 9 architectures falls from 51.2% (ImageNet-100) to 47.4% (Places-100), a 3.8 pp drop while the order is kept. The paper's exact tau = 1 is **not** reproduced.

## Setup (identical for every architecture and dataset)
- Data: 100 ImageNet-1k classes vs 100 name-disjoint Places365 classes, 64x64 uint8, 650 train images per class (65,000), 10,000 test images per dataset (ImageNet test = 50 official validation + 50 held-out train images per class; Places test = 100 held-out images per class). Built on FarmShare with the Experiment 14 `prep_data.py`; array hashes equal the Sherlock build ([`expt_v1/slurm/data_hashes.txt`](expt_v1/slurm/data_hashes.txt)).
- Training from scratch, 30 epochs, batch 256, 2 warmup epochs then cosine, label smoothing 0.1, random-resized-crop + flip, SGD (nesterov, momentum 0.9) for the classic CNNs and AdamW for `vit_s8` and `convnext_tiny`, bf16 autocast, seeds 0, 1, 2. Per-architecture learning rate and weight decay as in Experiment 14 `train.py` (`RECIPE`).
- 9 architectures: alexnet, vgg11_bn, resnet18, resnet50, densenet121, mobilenet_v3_large, efficientnet_b0, convnext_tiny, vit_s8 (small-image stems adapted in `train.py`).
- Jobs: prep 2310940; array 2310947 (27 tasks of two runs, at most 4 at once, `gpu` partition, one L40S each, nodes oat-04/05/06). Scripts, `sacct` and per-run logs in `expt_v1/slurm/`.
- Analysis: Experiment 14 `aggregate_rank.py` (bootstrap 2000 draws over test images and seeds; 200 label-noise draws), output in `expt_v1/imagenot_mini/results_gpu/analysis_gpu/`.

## Results table (test accuracy %, mean ± sd over 3 seeds)
| Architecture | ImageNet-100 acc % | rank | Places-100 acc % | rank |
|---|---|---:|---|---:|
| densenet121 | 60.6 ± 0.3 | 1 | 53.7 ± 0.4 | 2 |
| efficientnet_b0 | 58.4 ± 0.2 | 2 | 53.9 ± 0.6 | 1 |
| resnet18 | 58.1 ± 0.3 | 3 | 52.7 ± 0.1 | 3 |
| resnet50 | 57.9 ± 0.4 | 4 | 52.6 ± 0.5 | 4 |
| mobilenet_v3_large | 57.1 ± 0.5 | 5 | 52.2 ± 0.3 | 5 |
| convnext_tiny | 50.4 ± 0.3 | 6 | 47.1 ± 0.1 | 7 |
| vgg11_bn | 49.1 ± 0.2 | 7 | 49.0 ± 0.1 | 6 |
| alexnet | 39.8 ± 0.1 | 8 | 38.3 ± 0.4 | 8 |
| vit_s8 | 29.7 ± 1.1 | 9 | 27.1 ± 3.2 | 9 |

Plot: `expt_v1/plots/e17_imagenot_mini_gpu_rank_and_noise.png`.

## What moved and what did not
- **Which pairs flip (2 of 36):** densenet121/efficientnet_b0 (2.2 pp apart on ImageNet-100, 0.3 pp the other way on Places-100, inside the Places-100 seed sd of 0.4 to 0.6 pp) and convnext_tiny/vgg11_bn (1.3 pp apart on ImageNet-100, 2.0 pp the other way on Places-100; this one is larger than the seed sd of either, so it is a real flip, not a tie). The top group {densenet121, efficientnet_b0, resnet18, resnet50, mobilenet_v3_large} and the bottom pair (alexnet, vit_s8) keep their places.
- **Absolute scores:** every architecture except vgg11_bn loses 1.4 to 7.0 pp on Places-100 (vgg11_bn 0.1 pp). Mean drop 3.8 pp, larger than the 1.2 pp of the reduced CPU run in Experiment 14, still a mild contrast.
- **Seed noise:** `vit_s8` is unstable (Places-100 seeds 25.5, 25.1, 30.8%), so its sd is 3.2 pp; its rank (last) is not affected.
- **Chronological gains (the paper's second analysis):** Pearson of consecutive-architecture accuracy gains between the two datasets 0.987 [0.979, 0.991], Spearman 0.976 [0.929, 1.000].
- **Label-noise add-on (post hoc: predictions fixed, test labels flipped, 200 draws):** symmetric flips up to 50% leave tau against the clean ranking at 0.98 (ImageNet-100) and 0.96 (Places-100); on Places-100 the top model changes in 18.5% of draws at 50%. Flips between confusable class pairs up to 50% leave tau at 0.93 and 0.92 (top model changes in 0% and 48.5% of draws). The confusable pairs are derived from the same test predictions, so that arm is circular by construction.

## Comparison with Experiment 14 (reduced CPU recipe)
- CPU recipe (32 px, 400 per class, 16 epochs, 10 architectures incl. googlenet): tau-b 0.911 [0.822, 1.000], mean accuracy 30.6% vs 29.4%. On the same 9 architectures its tau-b is 0.944. GPU recipe: 0.889 [0.722, 0.944]. The two intervals overlap; the conclusion (ranking kept up to near-ties, at seed-noise level) is the same.
- The recipe changes the ranking more than the dataset does: tau-b between the CPU-recipe and GPU-recipe rankings of the same 9 architectures is 0.833 on ImageNet-100 and 0.778 on Places-100 (`expt_v1/imagenot_mini/results_gpu/cpu_vs_gpu.txt`). So how long and at what resolution models are trained matters more than which of the two datasets they are scored on.

## Paper comparison and limits (stated plainly)
- The paper (arXiv 2404.02112, checked in Experiment 14 against its source) reports identical rankings (tau = 1) on 9 models for ImageNet, ImageNot and CIFAR10, with the ImageNet ranking from pretrained Torch Hub models and the ImageNot ranking from models trained from scratch; its ImageNot images are not released. This experiment is a scaled-down analog, not a reproduction of that setting: 100 classes, 64 px, 650 images per class, 30 epochs, both datasets trained from scratch, Places365 as the contrast set, and architectures with small-image stems. It agrees with the paper in direction (rankings survive a dataset change) and not in exactness (tau 0.889, not 1).
- 3 seeds per cell; with 9 architectures one swapped pair moves tau-b by 0.056, so the interval is coarse. The bootstrap resamples test images and seeds, not training data or architectures.
- Test sets are 10,000 images per dataset; two of nine architectures sit within 0.3 to 0.6 pp of a neighbour.
- Environment differs from Experiment 14's protocol note (PyTorch 2.6): this run used PyTorch 2.13.0+cu130 and L40S GPUs.
- Not done: googlenet (6 runs) is queued as job 2320065 and will be added below; no second dataset pair, no larger architecture set.

## Addendum: googlenet (10th architecture)
Pending (job 2320065, 6 runs). Not part of the numbers above.

## Reproduce
1. `sbatch expt_v1/slurm/prep.sbatch` (edit `W`), then `sbatch --array=1-27%4 expt_v1/slurm/train_array.sbatch` (two manifest lines per task, `manifest_gpu_9arch.txt`).
2. `python expt_v1/imagenot_mini/pack_results.py <W> results bundle_gpu` (Experiment 14 copy), then `python aggregate_rank.py --results bundle_gpu --out analysis_gpu --boot 2000 --noise_draws 200`.

**TLDR-end:** [putnam-axiom: ImageNot GPU] Full 64 px GPU recipe, 9 architectures x 2 datasets x 3 seeds (54 runs, FarmShare, $0): Kendall tau-b 0.889 [0.722, 0.944], Spearman 0.967, absolute accuracy down 3.8 pp, two pairs swap, equal to seed-to-seed tau; paper's tau = 1 not reproduced exactly.
