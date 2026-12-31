# Experiment 14 Live Results: does systematic benchmark noise change model rankings? (12-30-2026)

**Google Doc:** <https://docs.google.com/document/d/1czhzVRRZHbSRtEuRebbA4tcyV6JzHnXavW0mk8Xic7A/edit>

**Status:** E1, E1c, E3 COMPLETE (CPU, $0, no model calls). E2 (ImageNot-mini-CPU, 60 runs trained from scratch, reduced recipe) COMPLETE; the full GPU recipe did not run.
**Thinking effort:** `n/a (code)` for every analysis here. The archived model outputs scored in E1 were produced at the per-model efforts in the table below.

## Headline
- **Putnam-AXIOM, real key change (released keys to draft keys):** rankings preserved. Kendall tau 1.000 on originals and 0.995 [0.948, 1.000] on the 15-model matched variation split, while mean accuracy on variations moves +9.9 pp (originals +0.0 pp). The shift is **not uniform**: strong models gain about 12 pp, weak ones about 3 pp, so "every model is penalized the same way" does not hold in absolute terms here: the nine strongest models gain +11.9 pp, glm53 +4.5, gpt4o and qwen2math7b +3.0. The order survives because the gain is largest for the models that already lead.
- **Simulated systematic noise (E1, E3):** a wrong key on random items, or on the easiest items, leaves the ranking nearly intact even when mean accuracy falls 39 pp (S1 at p=0.5: tau 0.86 to 0.95; S3: tau at least 0.96). VeriBench's top four systems keep their order under whole-task defects (V1 to V3) up to p=0.5, and the real floor-vs-high scoring change keeps the top-4 order (tau 1.000).
- **Where rankings DO change:** (1) independent per-cell grader noise (S2): tau 0.71 to 0.87 at p=0.1 and 0 at p=0.5, with a different top model in 36 to 77% of draws at p=0.1; (2) wrong keys that credit failing models (S4): tau 0.83 to 0.95 at p=0.1 (matched panels 0.83 and 0.85), top-1 model changes in 18 to 67% of draws; (3) a defect that hits only the best system (VeriBench V4): the top-4 order breaks at p=0.4 (analytic break-even 1 - 0.554/0.900 = 0.384); (4) ImageNot-style contrast on Putnam-AXIOM (originals vs variations, E1c): tau 0.917 [0.680, 0.942] for 15 models, a visible but modest reordering while accuracy drops 9.4 pp.
- **ImageNot-style reproduction (E2, reduced CPU recipe, 10 architectures, ImageNet-100 vs name-disjoint Places-100, 3 seeds):** ranking preserved up to two near-ties, Kendall tau-b 0.911 [0.822, 1.000], Spearman 0.976, equal to the seed-to-seed tau (0.91 to 0.94), while mean accuracy drops 1.2 pp. The paper's tau = 1 is not reproduced exactly; our contrast and recipe are much smaller.
- **Not a ranking claim:** the original-minus-variation drop itself does change under the draft keys (Experiment 11: median 10.77 pp to 0.0 pp). Rankings can survive while a derived quantity does not.

## Models scored in E1 (archived outputs of Experiments 02 and 03)
| Model | Thinking effort |
|---|---|
| fable52max | max |
| astra62 | max |
| astra6 | max |
| gpt55 | high |
| gpt4o | n/a (non-reasoning) |
| sonnet55 | default (unset) |
| opus55 | default (unset) |
| gem38flash | high |
| qwen2math7b | n/a (non-reasoning) |
| gemini4_neon_xhigh | xhigh |
| gemini4_argon_high | high |
| gemini4_carbon_high | high |
| glm53 | default (unset) |
| kimik3 | default (unset) |
| deepseekv41flash | default (unset) |
Panel B (full set) uses astra62, astra6, gpt55, gpt4o, sonnet55, opus55, qwen2math7b.

## E1 Part A: real key change, K0 (released) to K1 (draft, unreviewed), comparable slots
| Panel/split | Models | Items | Mean acc released % | Mean acc draft % | Mean shift pp | Kendall tau [95% CI] | Spearman [95% CI] | Sampling floor tau [95%] |
|---|---:|---:|---:|---:|---:|---|---|---|
| A_matched100/orig | 15 | 87 | 77.6 | 77.6 | +0.0 | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 0.865 [0.707, 0.969] |
| A_matched100/var | 15 | 67 | 66.9 | 76.7 | +9.9 | 0.995 [0.948, 1.000] | 0.999 [0.976, 1.000] | 0.898 [0.756, 0.979] |
| B_full/orig | 7 | 447 | 66.7 | 68.0 | +1.3 | 1.000 [0.905, 1.000] | 1.000 [0.964, 1.000] | 0.940 [0.850, 1.000] |
| B_full/var | 7 | 330 | 63.9 | 73.7 | +9.7 | 1.000 [0.972, 1.000] | 1.000 [0.990, 1.000] | 0.946 [0.781, 1.000] |

Per-model shift on the matched variation split (pp): `astra6` +11.9; `astra62` +11.9; `fable52max` +11.9; `gem38flash` +11.9; `gemini4_argon_high` +11.9; `gemini4_carbon_high` +11.9; `gemini4_neon_xhigh` +11.9; `opus55` +11.9; `sonnet55` +11.9; `gpt55` +10.4; `kimik3` +10.4; `deepseekv41flash` +9.0; `glm53` +4.5; `gpt4o` +3.0; `qwen2math7b` +3.0.
Reading: tau between the two scorings sits at or above the sampling floor on every panel, i.e. the key change moves the ranking less than resampling the items does.

## E1 Part B and E1c (condensed; full grids in `expt_v1/results/e1_tables.md`)
### E1 Putnam-AXIOM simulated noise, condensed: Kendall tau vs clean [95% interval] / mean accuracy drop pp / P(top-1 model changes)

**A_matched100/orig** (15 models, 87 items)

| Scenario | p=0.1 | p=0.3 | p=0.5 |
|---|---|---|---|
| S1 wrong key on random items, nobody matches it | 0.97 [0.87, 1.00] / 7.8 / 0.10 | 0.91 [0.77, 1.00] / 23.3 / 0.34 | 0.86 [0.70, 0.96] / 38.9 / 0.63 |
| S2 independent grader flips per model-item | 0.71 [0.51, 0.89] / 5.5 / 0.75 | 0.57 [0.34, 0.79] / 16.6 / 0.87 | 0.00 [-0.40, 0.39] / 27.6 / 0.93 |
| S3 wrong key on the easiest items | 1.00 [1.00, 1.00] / 10.3 / 0.00 | 1.00 [0.99, 1.00] / 28.1 / 0.00 | 0.99 [0.98, 0.99] / 45.4 / 0.00 |
| S4 wrong key, failing models match it w.p. 0.3 | 0.83 [0.66, 0.95] / 4.8 / 0.60 | 0.72 [0.51, 0.89] / 14.2 / 0.79 | 0.64 [0.41, 0.84] / 23.8 / 0.84 |

**A_matched100/var** (15 models, 67 items)

| Scenario | p=0.1 | p=0.3 | p=0.5 |
|---|---|---|---|
| S1 wrong key on random items, nobody matches it | 0.98 [0.92, 1.00] / 7.6 / 0.12 | 0.94 [0.82, 1.00] / 23.1 / 0.35 | 0.89 [0.75, 0.98] / 38.5 / 0.63 |
| S2 independent grader flips per model-item | 0.73 [0.54, 0.89] / 5.3 / 0.77 | 0.58 [0.35, 0.80] / 16.0 / 0.86 | -0.00 [-0.40, 0.39] / 26.8 / 0.93 |
| S3 wrong key on the easiest items | 0.99 [0.98, 1.00] / 10.0 / 0.00 | 1.00 [0.98, 1.00] / 27.2 / 0.00 | 1.00 [1.00, 1.00] / 44.5 / 0.00 |
| S4 wrong key, failing models match it w.p. 0.3 | 0.85 [0.69, 0.96] / 4.6 / 0.67 | 0.73 [0.52, 0.90] / 14.0 / 0.79 | 0.65 [0.41, 0.85] / 23.3 / 0.86 |

**B_full/orig** (7 models, 447 items)

| Scenario | p=0.1 | p=0.3 | p=0.5 |
|---|---|---|---|
| S1 wrong key on random items, nobody matches it | 0.98 [0.98, 1.00] / 6.8 / 0.00 | 0.97 [0.88, 1.00] / 20.5 / 0.07 | 0.95 [0.88, 1.00] / 34.0 / 0.15 |
| S2 independent grader flips per model-item | 0.87 [0.68, 0.98] / 3.6 / 0.36 | 0.67 [0.29, 0.98] / 10.8 / 0.63 | -0.00 [-0.67, 0.59] / 18.0 / 0.86 |
| S3 wrong key on the easiest items | 1.00 [1.00, 1.00] / 10.1 / 0.00 | 0.97 [0.95, 0.98] / 26.5 / 0.00 | 0.96 [0.88, 1.00] / 40.9 / 0.00 |
| S4 wrong key, failing models match it w.p. 0.3 | 0.95 [0.85, 1.00] / 3.8 / 0.18 | 0.86 [0.65, 0.98] / 11.4 / 0.38 | 0.76 [0.39, 0.98] / 19.0 / 0.52 |

**B_full/var** (7 models, 330 items)

| Scenario | p=0.1 | p=0.3 | p=0.5 |
|---|---|---|---|
| S1 wrong key on random items, nobody matches it | 1.00 [0.98, 1.00] / 7.4 / 0.00 | 0.98 [0.88, 1.00] / 22.1 / 0.10 | 0.95 [0.78, 1.00] / 36.8 / 0.23 |
| S2 independent grader flips per model-item | 0.74 [0.43, 1.00] / 4.7 / 0.57 | 0.60 [0.20, 0.90] / 14.2 / 0.73 | -0.00 [-0.62, 0.62] / 23.6 / 0.86 |
| S3 wrong key on the easiest items | 1.00 [1.00, 1.00] / 10.0 / 0.00 | 0.98 [0.98, 1.00] / 27.6 / 0.00 | 0.98 [0.98, 0.98] / 42.4 / 0.00 |
| S4 wrong key, failing models match it w.p. 0.3 | 0.88 [0.68, 1.00] / 4.3 / 0.39 | 0.74 [0.39, 1.00] / 13.1 / 0.58 | 0.65 [0.24, 0.98] / 21.9 / 0.69 |

### E1c Putnam-AXIOM originals vs variations (released keys, same models): ImageNot-style contrast pair

| Panel | Models | Mean acc originals % | Mean acc variations % | Mean drop pp | Kendall tau [95% CI] | Spearman [95% CI] |
|---|---:|---:|---:|---:|---|---|
| A_matched100 | 15 | 71.9 | 62.5 | 9.4 | 0.917 [0.680, 0.942] | 0.975 [0.799, 0.984] |
| B_full | 7 | 61.9 | 58.4 | 3.5 | 0.950 [0.619, 1.000] | 0.973 [0.750, 1.000] |

## E3 VeriBench
## VeriBench smooth scores (floor = unrun check counts as failed, high = counts as passed), 896 tasks

| System | Floor | High |
|---|---:|---:|
| Fable 5.1 (Terminus 2) | 0.900 | 0.944 |
| GPT-6 Astra (Terminus 2) | 0.554 | 0.610 |
| Claude Code (Opus 5) | 0.254 | 0.398 |
| Codex CLI (GPT-5.6 Sol) | 0.171 | 0.254 |
| Qwen2.5-Coder-14B | 0.000 | 0.008 |
| Qwen2.5-Coder-7B | 0.000 | 0.000 |
| Qwen3-14B | 0.000 | 0.051 |
| Qwen3-14B thinking | 0.000 | 0.049 |
| Qwen3-8B | 0.000 | 0.012 |
| Qwen3-8B thinking | 0.000 | 0.016 |

Real before/after: Kendall tau-b floor vs high ranking, all 10 systems: 0.816 (the value below 1 comes only from the six open-weight systems, which tie at a floor score of 0, so their order is undefined under floor scoring); top 4 systems: 1.000. Order of the top 4 is identical under both scorings.

## Simulated corruption of the floor-score matrix (mean Kendall tau-b all 10 [2.5%,97.5%] / top-4 tau / mean score drop of top 4 / P(an adjacent top-4 pair flips) / P(top-1 changes))

| Scenario | p=0 | p=0.05 | p=0.1 | p=0.2 | p=0.3 | p=0.4 | p=0.5 |
|---|---|---|---|---|---|---|---|
| V1 gold defect: all systems score 0 on p of tasks | 1.00 [1.00,1.00] / 1.00 / 0.000 / 0.00 / 0.00 | 1.00 [1.00,1.00] / 1.00 / 0.023 / 0.00 / 0.00 | 1.00 [1.00,1.00] / 1.00 / 0.047 / 0.00 / 0.00 | 1.00 [1.00,1.00] / 1.00 / 0.094 / 0.00 / 0.00 | 1.00 [1.00,1.00] / 1.00 / 0.141 / 0.00 / 0.00 | 1.00 [1.00,1.00] / 1.00 / 0.188 / 0.00 / 0.00 | 1.00 [1.00,1.00] / 1.00 / 0.235 / 0.00 / 0.00 |
| V2 IC_tests defect: IC_tests=0 on p of tasks | 1.00 [1.00,1.00] / 1.00 / 0.000 / 0.00 / 0.00 | 1.00 [1.00,1.00] / 1.00 / 0.008 / 0.00 / 0.00 | 1.00 [1.00,1.00] / 1.00 / 0.016 / 0.00 / 0.00 | 1.00 [1.00,1.00] / 1.00 / 0.034 / 0.00 / 0.00 | 1.00 [1.00,1.00] / 1.00 / 0.053 / 0.00 / 0.00 | 1.00 [1.00,1.00] / 1.00 / 0.074 / 0.00 / 0.00 | 1.00 [1.00,1.00] / 1.00 / 0.097 / 0.00 / 0.00 |
| V3 flaky check: each system-task cell zeroed w.p. p | 1.00 [1.00,1.00] / 1.00 / 0.000 / 0.00 / 0.00 | 1.00 [1.00,1.00] / 1.00 / 0.024 / 0.00 / 0.00 | 1.00 [1.00,1.00] / 1.00 / 0.047 / 0.00 / 0.00 | 1.00 [1.00,1.00] / 1.00 / 0.094 / 0.00 / 0.00 | 1.00 [1.00,1.00] / 1.00 / 0.141 / 0.00 / 0.00 | 1.00 [1.00,1.00] / 1.00 / 0.188 / 0.00 / 0.00 | 1.00 [1.00,1.00] / 1.00 / 0.235 / 0.00 / 0.00 |
| V4 key error hitting only the top system's cells | 1.00 [1.00,1.00] / 1.00 / 0.000 / 0.00 / 0.00 | 1.00 [1.00,1.00] / 1.00 / 0.011 / 0.00 / 0.00 | 1.00 [1.00,1.00] / 1.00 / 0.023 / 0.00 / 0.00 | 1.00 [1.00,1.00] / 1.00 / 0.045 / 0.00 / 0.00 | 1.00 [1.00,1.00] / 1.00 / 0.067 / 0.00 / 0.00 | 0.95 [0.93,1.00] / 0.73 / 0.090 / 0.82 / 0.82 | 0.93 [0.93,0.93] / 0.67 / 0.112 / 1.00 / 1.00 |

## E2 ImageNot-mini-CPU (scaled-down ImageNot reproduction, trained from scratch): COMPLETE
**What it is:** 100 ImageNet-1k classes (reference benchmark) vs 100 name-disjoint Places365 classes (the contrast benchmark; the paper's ImageNot is a different, web-scale contrast set whose images are not released). 10 architectures, 3 seeds each, 60 runs, trained from scratch on Sherlock `normal` (CPU, job 57506767, all 60 COMPLETED, about 50 run-hours at 8 CPUs each, no diverged run). **Reduced recipe, not the GPU one:** 32 px, 400 train images per class, 16 epochs, fp32; the full GPU recipe (64 px, 650 per class, 30 epochs, 9 architectures) did not run because Sherlock `gpu` submits were refused and the CS hosts were unreachable. That recipe ran later on FarmShare GPUs as [Experiment 17](../17_imagenot_mini_full_gpu_64px_recipe_farmshare_start_30Dec2026/results.md): tau-b 0.889 [0.722, 0.944] on 9 architectures. Convnets plus `vit_s8` and `convnext_tiny` (Brando prefers transformer-only architectures; the paper's CNN set is a stated deviation).

| Architecture | ImageNet-100 acc % (mean ± sd, 3 seeds) | rank | Places-100 acc % | rank |
|---|---|---:|---|---:|
| densenet121 | 41.4 ± 0.3 | 1 | 39.3 ± 0.3 | 1 |
| googlenet | 40.0 ± 0.1 | 2 | 37.2 ± 0.1 | 3 |
| resnet18 | 39.6 ± 0.3 | 3 | 38.1 ± 0.1 | 2 |
| resnet50 | 34.3 ± 0.4 | 4 | 32.4 ± 1.5 | 5 |
| efficientnet_b0 | 33.9 ± 1.3 | 5 | 32.8 ± 1.7 | 4 |
| mobilenet_v3_large | 33.2 ± 0.0 | 6 | 32.3 ± 0.2 | 6 |
| convnext_tiny | 29.9 ± 0.3 | 7 | 29.0 ± 0.6 | 7 |
| vgg11_bn | 28.7 ± 0.1 | 8 | 27.9 ± 0.2 | 8 |
| vit_s8 | 14.8 ± 0.4 | 9 | 13.7 ± 0.8 | 9 |
| alexnet | 9.8 ± 0.7 | 10 | 11.0 ± 0.1 | 10 |

- **Ranking agreement ImageNet-100 vs Places-100:** Kendall tau-b 0.911 [95% CI 0.822, 1.000], Spearman 0.976 [0.939, 1.000], Pearson of accuracies 0.998, slope 0.92 (bootstrap over test images and seeds, 2000 draws).
- **Absolute scores:** mean accuracy over the 10 architectures 30.6% on ImageNet-100 and 29.4% on Places-100 (drop 1.2 pp). The contrast here is mild, so this does not test a large drop.
- **Which pairs flip:** two adjacent pairs swap, googlenet/resnet18 (0.4 pp apart on ImageNet) and resnet50/efficientnet_b0 (0.4 pp apart). Both gaps are inside seed noise (seed sd up to 1.7 pp for efficientnet_b0 and 1.5 pp for resnet50).
- **Seed-to-seed reference:** mean pairwise tau between seeds of the same dataset is 0.941 (ImageNet-100) and 0.911 (Places-100). The cross-dataset tau (0.911) is at the seed-noise level: the data change moves the ranking no more than retraining does.
- **Label-noise add-on (post hoc, predictions fixed, test labels flipped, 200 draws):** symmetric flips up to 50% leave tau against the clean ranking at 0.98 to 0.99; flips between confusable class pairs up to 50% leave it at 0.96. The confusable pairs are derived from the same test predictions, so that arm is circular by construction.
- **Chronological gains (the paper's second analysis):** Pearson of consecutive-architecture gains between the two datasets 0.996 [0.989, 0.998], Spearman 0.983.
- **Paper comparison:** the paper reports tau = 1 on 9 pretrained/trained models; here tau-b is 0.911, with no ranking mismatch beyond two near-ties. This agrees in direction, not in exactness, and our setting (small images, short training, 10 archs) is much noisier than the paper's.

Plot: `expt_v1/plots/e2_imagenot_mini_cpu_rank_and_noise.png`. Raw runs and per-run predictions: `expt_v1/imagenot_mini/results_cpu/`.

## What the paper itself reports (checked against the arXiv source, not from memory)
- Nine architectures give identical rankings on ImageNet, ImageNot and CIFAR10 (rank table in the paper's combined rankings figure; tau = 1 on 9 models, chance probability 1/9! = 2.8e-6). The ImageNet reference ranking comes from pretrained Torch Hub models, the ImageNot ranking from models trained from scratch. ImageNet accuracies range 0.57 (AlexNet) to 0.85 (EfficientNet V2 L); ImageNot about 0.4 to about 0.6 (`05_Experiments.tex`, lines 11 and 37).
- Code repository olawalesalaudeen/imagenot holds class ids only; images are not released, so a one-to-one reproduction is not possible here.

## Limits (stated plainly)
- E1 and E3 reuse archived scores; the draft keys are unreviewed and rankings of near-tied models rest on 67 to 87 comparable items per panel.
- E2 is the reduced CPU recipe (32 px, 400 per class, 16 epochs), not the paper's setting or the planned GPU recipe; absolute accuracies are low (10 to 41%) and the Places contrast is mild (about 1 pp).
- Simulations are assumptions about noise, not measurements of real noise. S1 to S4 and V1 to V4 are chosen to span ability-blind, ability-correlated and weak-favouring errors.
- VeriBench has only four separable systems; six open-weight systems tie near 0.
- No claim about benchmarks outside these three.

**TLDR-end:** [putnam-axiom: ranking-vs-noise] Real and simulated systematic key errors leave Putnam-AXIOM and VeriBench rankings (tau 0.95 to 1.0) intact while absolute scores move up to 39 pp; independent noise, weak-favouring wrong keys and errors aimed at the top system do reorder models; the scaled-down ImageNot reproduction (reduced CPU recipe) gives tau 0.91, equal to seed noise.
