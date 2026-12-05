## A10 table: Eric's pinned pipeline (P) and harness arms, 3 seeds, merged fp16 models

| checkpoint | arm | originals % (seeds) | variations % (mean of sets) | variations % leak-excluded | gap | per-set var % | capped % | median tokens | complete |
|---|---|---|---|---|---|---|---|---|---|
| A09-lr0-e1 | P | 13.3 (13, 14, 13) | 13.6 | 13.6 (leaked rows 9) | -0.3 | 1:12 2:13 3:14 4:15 5:15 | 73 | 2048 | yes |
| A09-lr0-e1 | Hpost | 22.0 (25, 21, 20) | 15.0 | 15.2 (leaked rows 3) | +7.0 | 1:15 | 49 | 1946 | yes |
| A09-lr1e-5-e1 | P | 14.0 (15, 16, 11) | 12.7 | 12.7 (leaked rows 9) | +1.3 | 1:11 2:14 3:12 4:12 5:14 | 74 | 2048 | yes |
| A09-lr1e-5-e1 | Hpost | 19.3 (20, 21, 17) | 16.3 | 16.5 (leaked rows 3) | +3.0 | 1:16 | 50 | 2048 | yes |
| A09-lr1e-5-e10 | P | 19.0 (19, 17, 21) | 15.7 | 15.8 (leaked rows 9) | +3.3 | 1:14 2:17 3:14 4:18 5:16 | 61 | 2048 | yes |
| A09-lr1e-5-e10 | Hpost | 24.7 (24, 23, 27) | 18.7 | 18.9 (leaked rows 3) | +6.0 | 1:19 | 38 | 912 | yes |
| A09-lr1e-5-e3 | P | 15.3 (17, 16, 13) | 13.1 | 13.1 (leaked rows 9) | +2.3 | 1:10 2:16 3:14 4:13 5:13 | 73 | 2048 | yes |
| A09-lr1e-5-e3 | Hpost | 18.0 (21, 15, 18) | 16.0 | 16.2 (leaked rows 3) | +2.0 | 1:16 | 50 | 2048 | yes |
| A09-lr2e-4-e1 | P | 13.3 (18, 15, 7) | 12.9 | 12.9 (leaked rows 9) | +0.4 | 1:13 2:13 3:13 4:13 5:13 | 71 | 2048 | yes |
| A09-lr2e-4-e1 | Hpost | 21.3 (21, 18, 25) | 16.7 | 16.8 (leaked rows 3) | +4.7 | 1:17 | 50 | 2048 | yes |
| A09-lr2e-4-e10 | P | 14.7 (19, 9, 16) | 11.6 | 11.6 (leaked rows 9) | +3.1 | 1:11 2:10 3:12 4:13 5:13 | 3 | 606 | yes |
| A09-lr2e-4-e10 | Hpost | 10.7 (7, 13, 12) | 10.3 | 10.4 (leaked rows 3) | +0.3 | 1:10 | 1 | 304 | yes |
| A09-lr2e-4-e3 | P | 15.3 (17, 11, 18) | 11.3 | 11.3 (leaked rows 9) | +4.0 | 1:11 2:10 3:12 4:12 5:11 | 6 | 600 | yes |
| A09-lr2e-4-e3 | Hpost | 10.7 (7, 14, 11) | 7.7 | 7.7 (leaked rows 3) | +3.0 | 1:8 | 3 | 297 | yes |
| A09-lr5e-5-e1 | P | 14.0 (16, 14, 12) | 13.6 | 13.6 (leaked rows 9) | +0.4 | 1:12 2:15 3:14 4:13 5:14 | 73 | 2048 | yes |
| A09-lr5e-5-e1 | Hpost | 22.3 (22, 22, 23) | 15.3 | 15.5 (leaked rows 3) | +7.0 | 1:15 | 50 | 2048 | yes |
| A09-lr5e-5-e10 | P | 15.0 (18, 9, 18) | 13.2 | 13.2 (leaked rows 9) | +1.8 | 1:15 2:11 3:12 4:12 5:16 | 3 | 494 | yes |
| A09-lr5e-5-e10 | Hpost | 10.7 (10, 15, 7) | 9.3 | 9.4 (leaked rows 3) | +1.3 | 1:9 | 6 | 288 | yes |
| A09-lr5e-5-e3 | P | 19.3 (19, 14, 25) | 16.1 | 16.1 (leaked rows 9) | +3.3 | 1:16 2:13 3:15 4:18 5:18 | 52 | 2048 | yes |
| A09-lr5e-5-e3 | Hpost | 21.7 (24, 25, 16) | 19.3 | 19.5 (leaked rows 3) | +2.3 | 1:19 | 38 | 664 | yes |
| L-conv | P | 11.3 (9, 11, 14) | 12.5 | 12.4 (leaked rows 9) | -1.1 | 1:14 2:11 3:14 4:11 5:12 | 4 | 741 | yes |
| L-conv | Hpost | 8.0 (10, 7, 7) | 11.3 | 11.4 (leaked rows 3) | -3.3 | 1:11 | 1 | 313 | yes |
| L-conv | Hpre | 8.0 (10, 7, 7) | 9.9 | 10.0 (leaked rows 9) | -1.9 | 1:11 2:12 3:9 4:9 5:8 | 1 | 316 | yes |
| L-e1 | P | 13.7 (15, 12, 14) | 12.4 | 12.4 (leaked rows 9) | +1.3 | 1:12 2:12 3:14 4:12 5:12 | 2 | 612 | yes |
| L-e1 | Hpost | 11.7 (17, 9, 9) | 8.3 | 8.4 (leaked rows 3) | +3.3 | 1:8 | 2 | 298 | yes |
| L-e10 | P | 16.0 (18, 15, 15) | 13.3 | 13.3 (leaked rows 9) | +2.7 | 1:11 2:14 3:12 4:14 5:15 | 5 | 804 | yes |
| L-e10 | Hpost | 10.7 (13, 8, 11) | 7.3 | 7.4 (leaked rows 3) | +3.3 | 1:7 | 1 | 326 | yes |
| L-e2 | P | 10.7 (11, 12, 9) | 11.8 | 11.8 (leaked rows 9) | -1.1 | 1:13 2:10 3:12 4:12 5:12 | 3 | 661 | yes |
| L-e2 | Hpost | 12.0 (15, 11, 10) | 8.0 | 8.1 (leaked rows 3) | +4.0 | 1:8 | 2 | 339 | yes |
| L-e3 | P | 14.7 (15, 19, 10) | 12.4 | 12.3 (leaked rows 9) | +2.3 | 1:12 2:13 3:12 4:13 5:12 | 3 | 672 | yes |
| L-e3 | Hpost | 10.7 (10, 10, 12) | 7.3 | 7.4 (leaked rows 3) | +3.3 | 1:7 | 1 | 367 | yes |
| L-e4 | P | 12.3 (12, 10, 15) | 12.9 | 12.9 (leaked rows 9) | -0.6 | 1:11 2:12 3:14 4:14 5:13 | 6 | 822 | yes |
| L-e4 | Hpost | 11.7 (12, 10, 13) | 9.3 | 9.4 (leaked rows 3) | +2.3 | 1:9 | 1 | 341 | yes |
| L-e5 | P | 13.7 (15, 9, 17) | 12.9 | 12.9 (leaked rows 9) | +0.7 | 1:12 2:14 3:12 4:14 5:13 | 8 | 870 | yes |
| L-e5 | Hpost | 9.3 (10, 7, 11) | 6.0 | 6.1 (leaked rows 3) | +3.3 | 1:6 | 2 | 398 | yes |
| L-e6 | P | 12.3 (14, 12, 11) | 12.1 | 12.1 (leaked rows 9) | +0.2 | 1:13 2:11 3:13 4:11 5:13 | 4 | 838 | yes |
| L-e6 | Hpost | 11.0 (12, 11, 10) | 11.7 | 11.8 (leaked rows 3) | -0.7 | 1:12 | 0 | 310 | yes |
| L-e7 | P | 11.7 (11, 11, 13) | 12.0 | 11.9 (leaked rows 9) | -0.3 | 1:11 2:11 3:13 4:12 5:14 | 4 | 782 | yes |
| L-e7 | Hpost | 11.0 (11, 9, 13) | 9.3 | 9.4 (leaked rows 3) | +1.7 | 1:9 | 1 | 345 | yes |
| L-e8 | P | 11.7 (14, 12, 9) | 12.7 | 12.7 (leaked rows 9) | -1.1 | 1:12 2:14 3:10 4:12 5:16 | 4 | 760 | yes |
| L-e8 | Hpost | 12.7 (14, 12, 12) | 11.0 | 11.1 (leaked rows 3) | +1.7 | 1:11 | 0 | 302 | yes |
| L-e9 | P | 11.0 (12, 11, 10) | 11.7 | 11.8 (leaked rows 9) | -0.7 | 1:13 2:12 3:13 4:11 5:9 | 5 | 806 | yes |
| L-e9 | Hpost | 12.3 (12, 11, 14) | 9.0 | 9.1 (leaked rows 3) | +3.3 | 1:9 | 2 | 327 | yes |
| M-conv | P | 15.0 (16, 14, 15) | 10.7 | 10.7 (leaked rows 9) | +4.3 | 1:10 2:11 3:11 4:9 5:13 | 6 | 818 | yes |
| M-conv | Hpost | 12.7 (16, 10, 12) | 6.7 | 6.7 (leaked rows 3) | +6.0 | 1:7 | 1 | 331 | yes |
| M-conv | Hpre | 12.7 (16, 10, 12) | 7.2 | 7.2 (leaked rows 9) | +5.5 | 1:7 2:8 3:9 4:6 5:7 | 1 | 318 | yes |
| base7B | P | 14.7 (18, 13, 13) | 13.3 | 13.3 (leaked rows 9) | +1.3 | 1:15 2:14 3:10 4:12 5:14 | 74 | 2048 | yes |
| base7B | Hpost | 17.7 (20, 13, 20) | 15.7 | 15.8 (leaked rows 3) | +2.0 | 1:16 | 50 | 2010 | yes |
| base7B | Hpre | 17.7 (20, 13, 20) | 16.5 | 16.5 (leaked rows 9) | +1.1 | 1:16 2:14 3:17 4:18 5:18 | 50 | 2048 | yes |
| L14-conv | P | 25.0 (23, 26, 26) | 9.3 | 9.3 (leaked rows 9) | +15.7 | 1:9 2:11 3:10 4:8 5:8 | 8 | 761 | yes |
| L14-conv | Hpost | 13.7 (14, 11, 16) | 11.7 | 11.8 (leaked rows 3) | +2.0 | 1:12 | 0 | 324 | yes |
| L14-conv | Hpre | 13.7 (14, 11, 16) | 10.6 | 10.6 (leaked rows 9) | +3.1 | 1:12 2:9 3:11 4:13 5:9 | 1 | 324 | yes |
| base14B | P | 9.3 (7, 12, 9) | 8.7 | 8.7 (leaked rows 9) | +0.7 | 1:8 2:9 3:10 4:8 5:9 | 88 | 2048 | yes |
| base14B | Hpost | 23.7 (24, 24, 23) | 21.0 | 21.2 (leaked rows 3) | +2.7 | 1:21 | 44 | 896 | yes |
| base14B | Hpre | 23.7 (24, 24, 23) | 21.2 | 21.2 (leaked rows 9) | +2.5 | 1:21 2:23 3:23 4:20 5:20 | 44 | 930 | yes |
| ck800 | P | 14.3 (16, 13, 14) | 8.8 | 8.8 (leaked rows 9) | +5.5 | 1:9 2:7 3:10 4:7 5:11 | 10 | 855 | yes |
| ck800 | Hpost | 12.3 (8, 14, 15) | 9.0 | 9.1 (leaked rows 3) | +3.3 | 1:9 | 10 | 328 | yes |
| ck800 | Hpre | 12.3 (8, 14, 15) | 9.2 | 9.2 (leaked rows 9) | +3.1 | 1:9 2:10 3:9 4:9 5:9 | 9 | 331 | yes |

## R1: base 7B in P vs Eric 15.4 (12.2 to 18.6) originals, 11.8 variations; paper 23 / 12
ours: originals 14.7, variations 13.3; inside Eric interval: True

## R2/R3: gains vs base in P (95% CI, paired bootstrap on 100 slots)

| checkpoint | ref | originals gain | variations gain | originals gain minus variations gain | R2 verdict | variations gain leak-excl | gap leak-excl | R2 leak-excl |
|---|---|---|---|---|---|---|---|---|
| A09-lr0-e1 | base7B | -1.3 [-5.3, +2.7] | +0.3 [-1.5, +2.1] | -1.6 [-6.0, +2.8] | NOT SUPPORTED | +0.3 [-1.6, +2.1] | -1.6 [-5.9, +2.7] | NOT SUPPORTED |
| A09-lr1e-5-e1 | base7B | -0.7 [-5.7, +4.3] | -0.6 [-2.2, +0.9] | -0.1 [-5.3, +5.2] | NOT SUPPORTED | -0.7 [-2.3, +0.9] | +0.0 [-4.9, +5.3] | NOT SUPPORTED |
| A09-lr1e-5-e10 | base7B | +4.3 [-0.7, +9.3] | +2.4 [+0.5, +4.7] | +1.9 [-3.4, +7.6] | NOT SUPPORTED | +2.4 [+0.4, +4.6] | +1.9 [-3.5, +7.4] | NOT SUPPORTED |
| A09-lr1e-5-e3 | base7B | +0.7 [-3.7, +5.3] | -0.3 [-1.9, +1.3] | +0.9 [-3.8, +5.7] | NOT SUPPORTED | -0.3 [-1.9, +1.3] | +1.0 [-3.8, +5.8] | NOT SUPPORTED |
| A09-lr2e-4-e1 | base7B | -1.3 [-5.3, +2.3] | -0.4 [-2.1, +1.3] | -0.9 [-5.2, +3.3] | NOT SUPPORTED | -0.4 [-2.1, +1.2] | -0.9 [-5.1, +3.2] | NOT SUPPORTED |
| A09-lr2e-4-e10 | base7B | +0.0 [-5.7, +5.7] | -1.7 [-5.6, +2.1] | +1.7 [-5.3, +8.8] | NOT SUPPORTED | -1.7 [-5.7, +2.1] | +1.7 [-5.2, +8.8] | NOT SUPPORTED |
| A09-lr2e-4-e3 | base7B | +0.7 [-4.3, +5.3] | -2.0 [-5.7, +1.6] | +2.7 [-3.3, +8.7] | NOT SUPPORTED | -2.0 [-5.8, +1.5] | +2.7 [-3.2, +8.8] | NOT SUPPORTED |
| A09-lr5e-5-e1 | base7B | -0.7 [-5.3, +4.3] | +0.3 [-1.5, +2.1] | -0.9 [-6.2, +4.2] | NOT SUPPORTED | +0.3 [-1.6, +2.1] | -0.9 [-6.0, +4.3] | NOT SUPPORTED |
| A09-lr5e-5-e10 | base7B | +0.3 [-4.3, +5.0] | -0.1 [-3.9, +3.7] | +0.5 [-5.6, +6.5] | NOT SUPPORTED | -0.2 [-4.0, +3.5] | +0.5 [-5.5, +6.7] | NOT SUPPORTED |
| A09-lr5e-5-e3 | base7B | +4.7 [-1.0, +10.3] | +2.7 [+0.5, +5.0] | +1.9 [-4.0, +8.2] | NOT SUPPORTED | +2.7 [+0.4, +5.1] | +1.9 [-3.9, +8.1] | NOT SUPPORTED |
| L-conv | base7B | -3.3 [-9.0, +2.3] | -0.9 [-4.9, +3.1] | -2.5 [-9.4, +4.4] | NOT SUPPORTED | -0.9 [-5.1, +3.2] | -2.4 [-9.3, +4.3] | NOT SUPPORTED |
| L-e1 | base7B | -1.0 [-7.0, +5.0] | -0.9 [-4.9, +3.1] | -0.1 [-7.0, +7.3] | NOT SUPPORTED | -0.9 [-4.9, +3.0] | -0.0 [-7.1, +7.1] | NOT SUPPORTED |
| L-e10 | base7B | +1.3 [-4.7, +7.7] | -0.1 [-3.9, +3.7] | +1.4 [-5.8, +8.7] | NOT SUPPORTED | -0.1 [-3.9, +3.7] | +1.4 [-5.7, +8.5] | NOT SUPPORTED |
| L-e2 | base7B | -4.0 [-9.0, +1.3] | -1.5 [-5.4, +2.2] | -2.5 [-9.0, +3.9] | NOT SUPPORTED | -1.5 [-5.5, +2.3] | -2.5 [-8.8, +4.0] | NOT SUPPORTED |
| L-e3 | base7B | +0.0 [-6.0, +6.0] | -0.9 [-4.9, +3.0] | +0.9 [-6.3, +8.1] | NOT SUPPORTED | -1.0 [-5.0, +2.9] | +1.0 [-6.3, +8.2] | NOT SUPPORTED |
| L-e4 | base7B | -2.3 [-8.0, +3.3] | -0.4 [-4.5, +3.7] | -1.9 [-8.8, +5.1] | NOT SUPPORTED | -0.4 [-4.5, +3.5] | -1.9 [-8.8, +5.2] | NOT SUPPORTED |
| L-e5 | base7B | -1.0 [-7.3, +5.7] | -0.4 [-4.5, +3.7] | -0.6 [-8.2, +6.9] | NOT SUPPORTED | -0.5 [-4.5, +3.7] | -0.5 [-8.1, +7.3] | NOT SUPPORTED |
| L-e6 | base7B | -2.3 [-8.0, +3.7] | -1.2 [-5.1, +2.7] | -1.1 [-7.9, +5.9] | NOT SUPPORTED | -1.2 [-5.1, +2.6] | -1.1 [-8.2, +5.9] | NOT SUPPORTED |
| L-e7 | base7B | -3.0 [-8.7, +3.0] | -1.3 [-5.4, +2.6] | -1.7 [-8.6, +5.5] | NOT SUPPORTED | -1.4 [-5.6, +2.6] | -1.6 [-8.7, +5.7] | NOT SUPPORTED |
| L-e8 | base7B | -3.0 [-8.3, +2.7] | -0.6 [-4.4, +3.2] | -2.4 [-8.8, +4.3] | NOT SUPPORTED | -0.7 [-4.5, +3.1] | -2.3 [-8.8, +4.3] | NOT SUPPORTED |
| L-e9 | base7B | -3.7 [-9.0, +1.7] | -1.6 [-5.5, +2.3] | -2.1 [-8.7, +4.4] | NOT SUPPORTED | -1.6 [-5.3, +2.2] | -2.1 [-8.5, +4.5] | NOT SUPPORTED |
| M-conv | base7B | +0.3 [-5.7, +6.7] | -2.7 [-6.6, +1.1] | +3.0 [-4.3, +10.4] | NOT SUPPORTED | -2.7 [-6.7, +1.3] | +3.0 [-4.4, +10.3] | NOT SUPPORTED |
| L14-conv | base14B | +15.7 [+9.0, +22.7] | +0.7 [-3.6, +4.6] | +15.0 [+7.3, +23.3] | SUPPORTED | +0.7 [-3.6, +4.7] | +15.0 [+7.2, +22.9] | SUPPORTED |
| ck800 | base14B | +5.0 [-0.7, +11.0] | +0.1 [-3.9, +3.9] | +4.9 [-2.0, +11.9] | NOT SUPPORTED | +0.1 [-3.7, +3.9] | +4.9 [-2.0, +11.8] | NOT SUPPORTED |

## R4: harness-version effect, Hpre minus Hpost (originals, variation set 1)

| checkpoint | originals diff | var set 1 diff |
|---|---|---|
| L-conv | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] |
| M-conv | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] |
| base7B | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] |
| L14-conv | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] |
| base14B | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] |
| ck800 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] |

## R5: prompt-format effect, P (0-shot raw) minus Hpost (4-shot), originals and variation set 1

| checkpoint | originals diff | var set 1 diff |
|---|---|---|
| A09-lr0-e1 | -8.7 [-14.7, -2.7] | -3.3 [-7.3, +0.7] |
| A09-lr1e-5-e1 | -5.3 [-10.7, +0.0] | -5.3 [-9.7, -1.0] |
| A09-lr1e-5-e10 | -5.7 [-11.3, -0.3] | -5.0 [-9.3, -0.7] |
| A09-lr1e-5-e3 | -2.7 [-9.0, +3.3] | -6.0 [-9.7, -2.3] |
| A09-lr2e-4-e1 | -8.0 [-14.0, -2.3] | -3.7 [-8.0, +0.3] |
| A09-lr2e-4-e10 | +4.0 [-0.3, +8.7] | +0.3 [-3.7, +4.3] |
| A09-lr2e-4-e3 | +4.7 [+0.3, +9.0] | +3.3 [-0.7, +7.7] |
| A09-lr5e-5-e1 | -8.3 [-15.0, -1.7] | -3.7 [-7.3, -0.0] |
| A09-lr5e-5-e10 | +4.3 [-0.0, +9.0] | +6.0 [+1.7, +10.7] |
| A09-lr5e-5-e3 | -2.3 [-8.3, +3.0] | -3.3 [-7.3, +1.0] |
| L-conv | +3.3 [-1.0, +8.0] | +2.7 [-1.7, +7.0] |
| L-e1 | +2.0 [-3.3, +7.7] | +4.0 [-1.0, +9.0] |
| L-e10 | +5.3 [+0.3, +10.3] | +4.0 [+0.3, +7.7] |
| L-e2 | -1.3 [-7.0, +4.3] | +5.0 [-0.3, +10.3] |
| L-e3 | +4.0 [-0.7, +8.7] | +5.0 [+0.7, +9.3] |
| L-e4 | +0.7 [-3.7, +5.3] | +1.7 [-2.0, +5.7] |
| L-e5 | +4.3 [-0.3, +9.0] | +6.0 [+2.0, +10.3] |
| L-e6 | +1.3 [-3.0, +5.7] | +1.7 [-2.7, +6.3] |
| L-e7 | +0.7 [-4.7, +5.7] | +1.3 [-2.3, +5.0] |
| L-e8 | -1.0 [-6.0, +3.7] | +1.0 [-2.3, +4.3] |
| L-e9 | -1.3 [-5.7, +3.0] | +4.3 [-0.7, +9.7] |
| M-conv | +2.3 [-2.3, +7.3] | +3.0 [-1.3, +7.3] |
| base7B | -3.0 [-8.3, +2.7] | -0.3 [-4.7, +4.0] |
| L14-conv | +11.3 [+4.7, +18.0] | -2.7 [-8.0, +2.3] |
| base14B | -14.3 [-19.7, -9.3] | -12.7 [-19.3, -6.3] |
| ck800 | +2.0 [-2.7, +6.7] | +0.0 [-3.7, +3.7] |

## R6: A09 no-op vs base 7B in P

originals diff -1.3 [-5.3, +2.7], variations diff +0.3 [-1.5, +2.1] -> no-op OK: True

## Files used / skipped

- used `A09-lr0-e1__Hpost.jsonl.gz`
- used `A09-lr0-e1__P.jsonl.gz`
- used `A09-lr1e-5-e1-rs__Hpost.jsonl.gz`
- used `A09-lr1e-5-e1-rs__P.jsonl.gz`
- used `A09-lr1e-5-e10-rs__Hpost.jsonl.gz`
- used `A09-lr1e-5-e10-rs__P.jsonl.gz`
- used `A09-lr1e-5-e3-rs__Hpost.jsonl.gz`
- used `A09-lr1e-5-e3-rs__P.jsonl.gz`
- used `A09-lr2e-4-e10__Hpost.jsonl.gz`
- used `A09-lr2e-4-e10__P.jsonl.gz`
- used `A09-lr2e-4-e1__Hpost.jsonl.gz`
- used `A09-lr2e-4-e1__P.jsonl.gz`
- used `A09-lr2e-4-e3__Hpost.jsonl.gz`
- used `A09-lr2e-4-e3__P.jsonl.gz`
- used `A09-lr5e-5-e1-rs__Hpost.jsonl.gz`
- used `A09-lr5e-5-e1-rs__P.jsonl.gz`
- used `A09-lr5e-5-e10-rs__Hpost.jsonl.gz`
- used `A09-lr5e-5-e10-rs__P.jsonl.gz`
- used `A09-lr5e-5-e3-rs__Hpost.jsonl.gz`
- used `A09-lr5e-5-e3-rs__P.jsonl.gz`
- used `L-conv-rs__P.jsonl.gz`
- used `L-conv__Hpost.jsonl.gz`
- used `L-conv__Hpre.jsonl.gz`
- used `L-e10__Hpost.jsonl.gz`
- used `L-e10__P.jsonl.gz`
- used `L-e1__Hpost.jsonl.gz`
- used `L-e1__P.jsonl.gz`
- used `L-e2__Hpost.jsonl.gz`
- used `L-e2__P.jsonl.gz`
- used `L-e3__Hpost.jsonl.gz`
- used `L-e3__P.jsonl.gz`
- used `L-e4__Hpost.jsonl.gz`
- used `L-e4__P.jsonl.gz`
- used `L-e5__Hpost.jsonl.gz`
- used `L-e5__P.jsonl.gz`
- used `L-e6__Hpost.jsonl.gz`
- used `L-e6__P.jsonl.gz`
- used `L-e7__Hpost.jsonl.gz`
- used `L-e7__P.jsonl.gz`
- used `L-e8__Hpost.jsonl.gz`
- used `L-e8__P.jsonl.gz`
- used `L-e9__Hpost.jsonl.gz`
- used `L-e9__P.jsonl.gz`
- used `L14-conv__Hpost.jsonl.gz`
- used `L14-conv__Hpre.jsonl.gz`
- used `L14-conv__P.jsonl.gz`
- used `M-conv-rs__P.jsonl.gz`
- used `M-conv__Hpost.jsonl.gz`
- used `M-conv__Hpre.jsonl.gz`
- used `base14B__Hpost.jsonl.gz`
- used `base14B__Hpre.jsonl.gz`
- used `base14B__P.jsonl.gz`
- used `base7B-rs__P.jsonl.gz`
- used `base7B__Hpost.jsonl.gz`
- used `base7B__Hpre.jsonl.gz`
- used `ck800__Hpost.jsonl.gz`
- used `ck800__Hpre.jsonl.gz`
- used `ck800__P.jsonl.gz`
- skipped `A09-lr1e-5-e10__Hpost.jsonl.gz`: superseded by -rs rescore
- skipped `A09-lr1e-5-e10__P.jsonl.gz`: superseded by -rs rescore
- skipped `A09-lr1e-5-e1__Hpost.jsonl.gz`: superseded by -rs rescore
- skipped `A09-lr1e-5-e1__P.jsonl.gz`: superseded by -rs rescore
- skipped `A09-lr1e-5-e3__Hpost.jsonl.gz`: superseded by -rs rescore
- skipped `A09-lr1e-5-e3__P.jsonl.gz`: superseded by -rs rescore
- skipped `A09-lr5e-5-e10__Hpost.jsonl.gz`: superseded by -rs rescore
- skipped `A09-lr5e-5-e10__P.jsonl.gz`: superseded by -rs rescore
- skipped `A09-lr5e-5-e1__Hpost.jsonl.gz`: superseded by -rs rescore
- skipped `A09-lr5e-5-e1__P.jsonl.gz`: superseded by -rs rescore
- skipped `A09-lr5e-5-e3__Hpost.jsonl.gz`: superseded by -rs rescore
- skipped `A09-lr5e-5-e3__P.jsonl.gz`: superseded by -rs rescore
- skipped `L-conv__P.jsonl.gz`: superseded by -rs rescore
- skipped `M-conv__P.jsonl.gz`: superseded by -rs rescore
- skipped `base7B__P.jsonl.gz`: superseded by -rs rescore

## Hpost/Hpre gains vs matched base (problem-level paired bootstrap, 10,000 draws, seed 0)

These arms were not in the R2/R3 table (that table is arm P only). Hpre and Hpost are output-identical on originals (R4, all diffs 0.0). Written 2026-12-05 1:25 PM PT as part of the A10 final analysis.

| checkpoint | arm | originals FT / base | originals gain | variations FT / base | variations gain |
|---|---|---|---|---|---|
| L14-conv | Hpost | 13.7 / 23.7 | -10.0 [-16.0, -4.3] | 11.7 / 21.0 | -9.3 [-14.7, -4.3] |
| L14-conv | Hpre | 13.7 / 23.7 | -10.0 [-15.7, -4.3] | 10.6 / 21.2 | -10.6 [-14.5, -7.1] |
| ck800 | Hpost | 12.3 / 23.7 | -11.3 [-17.3, -5.7] | 9.0 / 21.0 | -12.0 [-18.3, -6.0] |
| ck800 | Hpre | 12.3 / 23.7 | -11.3 [-17.3, -5.7] | 9.2 / 21.2 | -12.0 [-16.3, -7.9] |
| L-conv | Hpost | 8.0 / 17.7 | -9.7 [-15.0, -4.7] | 11.3 / 15.7 | -4.3 [-9.3, +0.7] |
| L-conv | Hpre | 8.0 / 17.7 | -9.7 [-15.0, -4.7] | 9.9 / 16.5 | -6.6 [-10.4, -3.0] |
| M-conv | Hpost | 12.7 / 17.7 | -5.0 [-10.0, -0.0] | 6.7 / 15.7 | -9.0 [-14.3, -4.0] |
| M-conv | Hpre | 12.7 / 17.7 | -5.0 [-10.0, -0.3] | 7.2 / 16.5 | -9.3 [-12.9, -5.9] |

In the 4-shot harness, every fine-tune scored here is below its matched base on originals (CIs exclude 0, except 7B M which touches 0.0 on the Hpost lower bound). Variations also fall. This reverses the P-pipeline 14B result, where 14B L is +15.7 on originals.

## A10 final notes

- Last cell finished 12:59 PT (L-e10). Queue empty. All listed cells complete = yes.
- A09 1e-5 and 5e-5 used the `-rs` clean rescores. A09-lr2e-4 and A09-lr0-e1 were not in the `-rs` batch; gzip/completeness checks passed and the files were used.
- L-e1..e10 and A09 cells were scored in P and Hpost only (Hpre reserved for the main models, since R4 shows Hpre = Hpost).
- Key P gains with problems+seeds resampled remain in `A10_P_two_level_CIs_05Dec2026.md` (3 eval seeds; seed half of those intervals is coarse). The R2/R3 table above resamples problems only.
- R1: base 7B P originals 14.7 is inside Eric's 15.4 (12.2 to 18.6) interval.
- R6: A09 no-op (lr0-e1) vs base 7B in P is consistent with no-op OK.
- No 7B epoch and no A09 LR is R2-supported in P. Closest: A09-lr5e-5-e3 +4.7 [-1.0, +10.3]; A09-lr1e-5-e10 +4.3 [-0.7, +9.3]. Both CIs include 0, and variations also rise in those cells.
