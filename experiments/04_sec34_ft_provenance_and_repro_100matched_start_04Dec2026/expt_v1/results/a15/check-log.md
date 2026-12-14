# Training check log: A15 CoT-preserving fine-tune (requested as "A14"; PREREG_AMENDMENT_15) (12-05-2026)

12-05-2026. Grok Bot for Brando. ml-training-recipe skill checklist. 'pending' rows are not yet pass/fail; filled as the chain runs
(`expt_v1/scripts/run_a15_chain.sh`, status in `logs/chain_status.txt` on skampere2).

| Id | Check | Result | Observed | Evidence |
|---|---|---|---|---|
| D1 | Raw examples read | pending | one L, S, P, C row printed from the built rows before training | rows/arm*_rows.jsonl |
| D2 | Distributions and outliers | pending | target-length stats per arm (S/C dry build: median 380 tokens, p90 786, max 1887 over 470 train rows) | rows/build_report.json |
| D3 | Leakage | design + pending | 100 scored originals in training ON PURPOSE (treatment). Val slice = A13 rule (52 non-scored). D3 leak `1970_A6` excluded in var_noleak / var_clean. 1965_A1/A2/B1 excluded from 4-shot decisions (inside the demonstrations). Rationalization hint never in training; leak-word filter | PREREG_AMENDMENT_15; a15_build.py; a15_analyze.py |
| D4 | Exact evaluation bytes | pending (gate U1) | train prompt ids == eval prompt ids, checked by the gate | runs/*/gate.json |
| S1 | End-to-end | pass (smoke) | a15_analyze.py run end-to-end on synthetic eval files (classes 30/34/36 and boxed-0 9.0/10.0 match AMENDMENT 14) | a15/smoke on skampere1 |
| S2 | Dumb baselines | design | base model cells (5 seeds, same code) and always-\boxed{0} floor | a15_analyze.py |
| S4 | Init loss | pending (gate S7) | must lie in [0.05, 3.0]; written down, not compared with 0.89 | gate.json |
| S5 | Overfit a tiny batch | pending (gate S10) | 4 rows, LR 1e-3, 80 steps; recite answer + EOS; dropout-0 fallback is a labelled deviation | gate.json |
| S6 | Truncation | pending (gate) | zero rows truncated at max length 12288 | gate.json |
| S7 | EOS supervised | pending (gate U2) | last label is EOS | gate.json |
| T1 | Curves | pending | train/val loss, recitation EM/EOS/median tokens, grad norm per epoch | runs/*/curves.json |
| T2 | Stop rule | pending | recitation >= 0.70 for 2 epochs, divergence, or cap | runs/*/stop_decision.json |
| E1 | Eval seeding | design | AMENDMENT 14 per-request seeds, 5 eval seeds, two-level bootstrap | a15_eval.py, a15_analyze.py |
| E2 | 4-shot run-on | design | raw and cut graders; every decision must hold under both | a15_analyze.py |
