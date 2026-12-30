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