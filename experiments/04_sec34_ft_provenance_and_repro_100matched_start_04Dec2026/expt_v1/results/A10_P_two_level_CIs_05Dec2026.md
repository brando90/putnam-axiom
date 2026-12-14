# A10 arm P, A14 two-level paired bootstrap (problems and eval seeds resampled; 10,000 draws, seed 0), 2026-12-05 12:52 PT

Per-request seeds, 3 eval seeds, 100 originals, 5 variation sets pooled. ck800 is a 14B adapter (CK800_BASE_MODEL_EVIDENCE.md), compared with base 14B. Classes from results/variation_classes.json. Script: expt_v1/scripts/a10_pair2.py.

| comparison (arm P) | seeds | originals | variations all | variations leak-excl | near-copy | changed-answer | rest | gap (orig - var all) |
|---|---|---|---|---|---|---|---|---|
| ck800 vs base14B | 3/3 | 14.3 vs 9.3: +5.0 [-2.3, +12.3] | 8.8 vs 8.7: +0.1 [-4.3, +4.4] | +0.1 [-4.4, +4.3] | -6.8 [-16.9, +1.7] | +0.0 [-5.4, +4.3] | +5.9 [-1.2, +13.2] | +4.9 [-2.2, +11.6] |
| L14-conv vs base14B | 3/3 | 25.0 vs 9.3: +15.7 [+7.3, +24.0] | 9.3 vs 8.7: +0.7 [-4.0, +5.1] | +0.7 [-4.0, +5.4] | -7.0 [-16.8, +1.8] | +1.4 [-5.1, +8.1] | +6.3 [-1.2, +13.3] | +15.0 [+7.2, +23.1] |
| ck800 vs base7B-rs | 3/3 | 14.3 vs 14.7: -0.3 [-8.0, +7.0] | 8.8 vs 13.3: -4.5 [-8.7, -0.9] | -4.6 [-8.8, -0.8] | -6.1 [-14.6, +0.9] | -4.9 [-10.9, +0.0] | -2.9 [-9.8, +3.5] | +4.2 [-3.2, +11.9] |
| L-conv-rs vs base7B-rs | 3/3 | 11.3 vs 14.7: -3.3 [-11.0, +4.0] | 12.5 vs 13.3: -0.9 [-5.6, +3.7] | -0.9 [-5.7, +3.8] | -5.0 [-13.7, +3.3] | -1.0 [-8.8, +7.3] | +2.7 [-4.7, +10.1] | -2.5 [-9.5, +4.7] |
| M-conv-rs vs base7B-rs | 3/3 | 15.0 vs 14.7: +0.3 [-7.3, +8.0] | 10.7 vs 13.3: -2.7 [-7.3, +1.7] | -2.7 [-7.3, +1.8] | -7.5 [-16.3, +0.2] | -2.5 [-9.2, +4.4] | +1.1 [-7.0, +8.8] | +3.0 [-4.0, +10.5] |

Note: 3 eval seeds only, so the seed-resampling interval is coarse; A12 adds 5-seed cells.
