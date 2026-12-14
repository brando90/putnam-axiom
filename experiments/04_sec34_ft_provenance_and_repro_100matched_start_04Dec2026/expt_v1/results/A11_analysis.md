## A11 two-round rebuild (41ab6b4 round 1 -> 0a376c1 round 2), 7B

| format | model | originals | variations (all) | variations (leak-excl) | capped % | originals gain vs base | variations gain (all / leak-excl) | gap (all / leak-excl) | C1 | C2 (all / leak-excl) |
|---|---|---|---|---|---|---|---|---|---|---|
| P | A11-r1 | 16.0 | 12.1 | 12.1 | 6 | +1.3 [-3.7, +6.3] | -1.3 [-5.5, +2.7] / -1.2 [-5.4, +2.8] | +2.6 [-3.6, +9.1] / +2.6 [-3.9, +9.1] | NOT REPRODUCED | NOT SUPPORTED / NOT SUPPORTED |
| P | A11-r2 | 13.7 | 11.9 | 11.9 | 5 | -1.0 [-6.7, +4.7] | -1.4 [-5.5, +2.5] / -1.4 [-5.3, +2.5] | +0.4 [-6.3, +7.4] / +0.4 [-6.2, +7.4] | NOT REPRODUCED | NOT SUPPORTED / NOT SUPPORTED |
| P | base 7B | 14.7 | 13.3 | 13.3 | 74 | | | | | |
| Hpre | A11-r1 | 11.3 | 8.5 | 8.5 | 1 | -6.3 [-11.3, -1.3] | -8.0 [-11.7, -4.6] / -8.0 [-11.7, -4.7] | +1.7 [-4.4, +7.8] / +1.7 [-4.5, +7.9] | NOT REPRODUCED | NOT SUPPORTED / NOT SUPPORTED |
| Hpre | A11-r2 | 12.0 | 9.1 | 9.1 | 1 | -5.7 [-11.0, -0.7] | -7.4 [-11.4, -3.6] / -7.4 [-11.3, -3.7] | +1.7 [-4.7, +8.1] / +1.7 [-4.6, +8.1] | NOT REPRODUCED | NOT SUPPORTED / NOT SUPPORTED |
| Hpre | base 7B | 17.7 | 16.5 | 16.5 | 50 | | | | | |
| Hpost | A11-r1 | 11.3 | 7.0 | 7.1 | 2 | -6.3 [-11.7, -1.3] | -8.7 [-13.7, -4.0] / -8.8 [-13.8, -4.0] | +2.3 [-4.7, +9.7] / +2.4 [-4.6, +9.8] | NOT REPRODUCED | NOT SUPPORTED / NOT SUPPORTED |
| Hpost | A11-r2 | 12.0 | 7.0 | 7.1 | 1 | -5.7 [-11.0, -0.7] | -8.7 [-13.7, -3.7] / -8.8 [-14.1, -3.7] | +3.0 [-4.3, +10.3] / +3.1 [-4.0, +10.5] | NOT REPRODUCED | NOT SUPPORTED / NOT SUPPORTED |
| Hpost | base 7B | 17.7 | 15.7 | 15.8 | 50 | | | | | |
| training template (5 per-request seeds, 5 sets) | A11-r1 | 14.6 | 11.7 | 11.7 | | -1.8 [-8.0, +4.6] | -2.3 [-6.3, +1.6] / -2.3 [-6.4, +1.6] | +0.5 [-9.6, +10.9] / +0.5 [-9.6, +11.0] (conservative interval) | NOT REPRODUCED | NOT SUPPORTED / NOT SUPPORTED |
| training template (5 per-request seeds, 5 sets) | A11-r2 | 14.6 | 9.8 | 9.8 | | -1.8 [-8.4, +5.0] | -4.2 [-8.0, -0.6] / -4.2 [-8.1, -0.6] | +2.4 [-7.8, +13.0] / +2.4 [-7.8, +13.1] (conservative interval) | NOT REPRODUCED | NOT SUPPORTED / NOT SUPPORTED |

## C3: round 2 minus round 1 (paired)

- P: originals -2.3 [-6.7, +1.7]; variations all -0.1 [-2.0, +1.5]; leak-excl -0.2 [-2.1, +1.5]
- Hpre: originals +0.7 [-3.0, +4.3]; variations all +0.6 [-1.3, +2.6]; leak-excl +0.6 [-1.3, +2.5]
- Hpost: originals +0.7 [-3.0, +4.0]; variations all +0.0 [-3.0, +3.3]; leak-excl +0.0 [-3.0, +3.4]
- training template: originals +0.0 [-5.4, +5.6]; variations -1.8 [-4.2, +0.5]
