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