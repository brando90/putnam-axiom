# Experiment 14 Protocol: does systematic benchmark noise change model rankings? (12-30-2026)

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/14_benchmark_noise_vs_model_rankings_putnam_veribench_imagenot_mini_start_30Dec2026/PROTOCOL.md>

**TLDR:** Question from Brando Miranda (12-30-2026): if every model is penalized the same way by benchmark noise, do rankings stay the same while only absolute scores move (the claim of Salaudeen and Hardt, arXiv 2404.02112)? Three parts: E1/E3 are pure-CPU analyses of per-item scores we already hold (no model calls, $0); E2 is a scaled-down ImageNot reproduction (train from scratch, 64 px). Freeze status is stated per part.

## Freeze status (honest)
- **E1, E1c, E3** were designed and run on 12-30-2026 between 11:00 and 11:25 before this file was written; their scripts, seeds and outputs are committed, so the protocol below is a description, not a pre-registration.
- **E2 (ImageNot-mini)** recipe, manifest and aggregation were fixed before any training result was read; changes after that point are listed in `results.md`.

## Rank-agreement statistics (all parts)
- Kendall tau-b and Spearman rho between two model orderings (scipy 1.x; ties handled by tau-b). 95% intervals: percentile bootstrap over items (2000 draws, seed 20261230). Every table also gives a **sampling floor**: tau between the full-data ranking and the ranking on a bootstrap resample of the same items, i.e. how much a ranking moves from item sampling alone.
- Decision criterion: rankings "preserved" if the lower 95% bound of tau between the two scorings is at or above the lower 95% bound of the sampling floor; any other outcome is reported as a change. Absolute-score movement is reported next to it, so "ranking preserved, scores drop" is checkable.

## E1: Putnam-AXIOM (inputs: Experiment 11 `slot_scores.csv`, copied to `expt_v1/results/inputs_slot_scores_exp11.csv`)
- Panels: A = 15 models, matched-100 slots; B = 7 models, all 522 originals and 500 variation rows. Comparable slots only (problem text unchanged under the draft keys); slots with no model output keep their recorded score 0, as in Experiment 11.
- **Part A (real noise):** released keys K0 vs the audit branch's draft keys K1 (unreviewed; this is a sensitivity analysis, not a claim the draft keys are right).
- **Part B (simulated noise on the K1 matrix as clean reference), p in {0, .05, .1, .2, .3, .4, .5}, 2000 draws each:** S1 wrong key on random items, no model matches it; S2 independent symmetric grader flips per model-item cell (not systematic: the control); S3 wrong key on the easiest items (systematic, ability-correlated); S4 wrong key on random items where each failing model matches the wrong answer with probability 0.3 (systematic, favours weaker models).
- **E1c (ImageNot-style contrast):** ranking of the same models on originals vs functional variations under K0; originals and variations resampled independently.
- Scripts: `expt_v1/scripts/e1_putnam_noise_rank_sim.py`, `e1_plots_tables.py`, `e1c_putnam_orig_vs_variation_rank.py`, `make_summary_tables.py`.

## E3: VeriBench (inputs: `expt_v1/inputs/{agents_896,open_weight_896}.json.gz`, copied from brando90/veribench `experiments/116_*/expt_v10_audit_and_heldout_validation_11-18-2026/data/` at commit e1e10df)
- 10 systems x 896 tasks; per cell three factors [IC_tests, IC_proofs, FSC] in [0, 1]; "floor" counts a check that never ran as failed, "high" counts it as passed. System score = (mean IC_tests x mean IC_proofs x mean FSC)^(1/3) (the smooth metric; recomputed floor scores match the repository's exp 137 table for the four agent systems).
- Real before/after: floor vs high scoring. Simulated on the floor matrix: V1 gold defect (all systems 0 on p of the tasks), V2 IC_tests defect, V3 flaky check (independent per-cell zeroing), V4 key error hitting only the top system.
- Limit: only four systems separate; the six open-weight systems score about 0 and tie, so their order is not identified.
- Scripts: `expt_v1/scripts/e3_veribench_noise_rank_sim.py`, `e3_plots_tables.py`.

## E2: ImageNot-mini (scaled-down analog; images of the real ImageNot are not released, only its class ids)
- Data: A = 100 ImageNet-1k classes at 64 px (`benjamin-paine/imagenet-1k-64x64`), B = 100 Places365 scene classes at 64 px (`ljnlonoljpiljm/places365-256px`) screened to be name-disjoint from ImageNet (`expt_v1/imagenot_mini/meta/classes.json`). 650 train and 100 test images per class per dataset.
- Architectures (torchvision, stems adapted to 64 px): alexnet, vgg11_bn, resnet18, resnet50, densenet121, mobilenet_v3_large, efficientnet_b0, convnext_tiny, vit_s8. Inception V3 skipped. 3 seeds each.
- Recipe, deviations from the paper and the label-noise post-analysis are in `expt_v1/imagenot_mini/` (`train.py`, `aggregate_rank.py`) and `results.md`.
- Compute: free Stanford hardware only; no paid resources.
