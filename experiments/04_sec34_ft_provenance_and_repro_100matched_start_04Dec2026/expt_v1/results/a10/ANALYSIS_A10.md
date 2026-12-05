## A10 table: Eric's pinned pipeline (P) and harness arms, 3 seeds, merged fp16 models

| checkpoint | arm | originals % (seeds) | variations % (mean of sets) | gap | per-set var % | capped % | median tokens | complete |
|---|---|---|---|---|---|---|---|---|
| A09-lr0-e1 | P | 13.3 (13, 14, 13) | 13.6 | -0.3 | 1:12 2:13 3:14 4:15 5:15 | 73 | 2048 | yes |
| A09-lr0-e1 | Hpost | 22.0 (25, 21, 20) | 15.0 | +7.0 | 1:15 | 49 | 1946 | yes |
| A09-lr2e-4-e1 | P | 13.3 (18, 15, 7) | 12.9 | +0.4 | 1:13 2:13 3:13 4:13 5:13 | 71 | 2048 | yes |
| A09-lr2e-4-e1 | Hpost | 21.3 (21, 18, 25) | 16.7 | +4.7 | 1:17 | 50 | 2048 | yes |
| A09-lr2e-4-e3 | P | 15.3 (17, 11, 18) | 11.3 | +4.0 | 1:11 2:10 3:12 4:12 5:11 | 6 | 600 | yes |
| A09-lr2e-4-e3 | Hpost | 10.7 (7, 14, 11) | 7.7 | +3.0 | 1:8 | 3 | 297 | yes |
| L-conv | P | 11.3 (9, 11, 14) | 12.5 | -1.1 | 1:14 2:11 3:14 4:11 5:12 | 4 | 741 | yes |
| L-conv | Hpost | 8.0 (10, 7, 7) | 11.3 | -3.3 | 1:11 | 1 | 313 | yes |
| L-conv | Hpre | 8.0 (10, 7, 7) | 9.9 | -1.9 | 1:11 2:12 3:9 4:9 5:8 | 1 | 316 | yes |
| M-conv | P | 15.0 (16, 14, 15) | 10.7 | +4.3 | 1:10 2:11 3:11 4:9 5:13 | 6 | 818 | yes |
| M-conv | Hpost | 12.7 (16, 10, 12) | 6.7 | +6.0 | 1:7 | 1 | 331 | yes |
| M-conv | Hpre | 12.7 (16, 10, 12) | 7.2 | +5.5 | 1:7 2:8 3:9 4:6 5:7 | 1 | 318 | yes |
| base7B | P | 14.7 (18, 13, 13) | 13.3 | +1.3 | 1:15 2:14 3:10 4:12 5:14 | 74 | 2048 | yes |
| base7B | Hpost | 17.7 (20, 13, 20) | 15.7 | +2.0 | 1:16 | 50 | 2010 | yes |
| base7B | Hpre | 17.7 (20, 13, 20) | 16.5 | +1.1 | 1:16 2:14 3:17 4:18 5:18 | 50 | 2048 | yes |

## R1: base 7B in P vs Eric 15.4 (12.2 to 18.6) originals, 11.8 variations; paper 23 / 12
ours: originals 14.7, variations 13.3; inside Eric interval: True

## R2/R3: gains vs base in P (95% CI, paired bootstrap on 100 slots)

| checkpoint | ref | originals gain | variations gain | originals gain minus variations gain | R2 verdict |
|---|---|---|---|---|---|
| A09-lr0-e1 | base7B | -1.3 [-5.3, +2.7] | +0.3 [-1.5, +2.1] | -1.6 [-6.0, +2.8] | NOT SUPPORTED |
| A09-lr2e-4-e1 | base7B | -1.3 [-5.3, +2.3] | -0.4 [-2.1, +1.3] | -0.9 [-5.1, +3.2] | NOT SUPPORTED |
| A09-lr2e-4-e3 | base7B | +0.7 [-4.0, +5.7] | -2.0 [-5.7, +1.6] | +2.7 [-3.3, +8.8] | NOT SUPPORTED |
| L-conv | base7B | -3.3 [-8.7, +2.3] | -0.9 [-5.0, +3.3] | -2.5 [-9.4, +4.5] | NOT SUPPORTED |
| M-conv | base7B | +0.3 [-5.7, +6.7] | -2.7 [-6.7, +1.2] | +3.0 [-4.1, +10.4] | NOT SUPPORTED |

## R4: harness-version effect, Hpre minus Hpost (originals, variation set 1)

| checkpoint | originals diff | var set 1 diff |
|---|---|---|
| L-conv | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] |
| M-conv | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] |
| base7B | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] |

## R5: prompt-format effect, P (0-shot raw) minus Hpost (4-shot), originals and variation set 1

| checkpoint | originals diff | var set 1 diff |
|---|---|---|
| A09-lr0-e1 | -8.7 [-14.7, -2.7] | -3.3 [-7.3, +0.7] |
| A09-lr2e-4-e1 | -8.0 [-13.7, -2.3] | -3.7 [-8.0, +0.3] |
| A09-lr2e-4-e3 | +4.7 [+0.3, +9.0] | +3.3 [-0.7, +7.7] |
| L-conv | +3.3 [-1.0, +8.0] | +2.7 [-1.7, +6.7] |
| M-conv | +2.3 [-2.7, +7.3] | +3.0 [-1.3, +7.3] |
| base7B | -3.0 [-8.7, +2.3] | -0.3 [-4.7, +4.0] |

## R6: A09 no-op vs base 7B in P

originals diff -1.3 [-5.3, +2.7], variations diff +0.3 [-1.5, +2.1] -> no-op OK: True