# A15 rescore: environment fix, jobs, and status (12-06-2026, 12:50 PM PT)

Grok Bot for Brando. Prereg: PREREG_AMENDMENT_15 (commit 90c23d7). Workspace on SNAP: `/lfs/skampere2/0/brando9/sec34_a15`.

## What was wrong
The 12-05 chain finished at 7:50 PM PT with every scoring step failed. Its venv had datasets 2.14.4 with pyarrow 26.0.1. `import datasets` failed,
`a15_common.utils()` put a spec-less stub in `sys.modules`, and `import transformers` raised `ValueError: datasets.__spec__ is None`.
`math500_probe` hit the same mismatch as the missing `pyarrow.PyExtensionType`.

## The fix
A fresh venv `venv_score` = the exact `pip freeze` of the A7/A8 scoring venv (`freeze_a8_ref.txt`): datasets 3.6.0, pyarrow 26.0.1, transformers 4.51.3,
vLLM 0.8.5, torch 2.6.0, peft 0.15.2, numpy 2.2.6. `freeze_score.txt` differs from the reference only by an extra `setuptools==79.0.1`.
Checked on CPU: `eval_run_snap.load_utils()` and `import datasets, pyarrow, transformers` succeed in `venv_score`.
Code changes (scheduling only, no change to prompts, seeds, sampling or grading): `a15_eval.py` and `math500_probe.py` read the vLLM memory fraction from
`A15_GPU_UTIL` (default 0.85) and an optional `A15_MAX_BATCHED`, so scoring can share a GPU with other users' jobs.
New: `run_a15_rescore.sh` (idempotent, every step skips if its output exists), `a15_tables.py` (renders the frozen analysis as separate Originals and Variations tables),
`run_a15_finalize.sh` (CPU only; runs the frozen `a15_analyze.py` when all inputs exist and pushes the final tables here).

## Jobs (all started 12-06 11:07 AM PT; GPUs 4 and 6 only, about 35 to 40 GB each beside other users' jobs; never GPUs 0 and 1)
| tmux | what | state at 12:50 PM PT |
|---|---|---|
| a15-score-a (GPU 4) | base 2048 (3 prompts), S epoch 30, epoch 1, epoch 15 at 2048; S epoch 30 at 8192 (training-text and 4-shot); MATH-500 probe for S epoch 30 | base and S at 2048 done; S 8192 running |
| a15-score-b (GPU 6) | base 8192; C epoch 30, epoch 1, epoch 15 at 2048; C epoch 30 at 8192; probes for C epoch 30 and base; P0 (descriptive) | base 8192 and C epoch 30 at 2048 done; C epoch 1 running |
| a15-final (CPU) | waits for S and C 8192 scores and the three probes, then analysis, tables, probe table, push to this branch under `results/a15/final_06Dec2026/` | waiting |

ETA (planning estimate from measured per-cell times of about 17 minutes at 2048 and about 40 minutes at 8192): lane a done about 1:20 PM PT; lane b about 2:45 PM PT (P0 included);
final analysis is CPU-bound (about 17 minutes for three cells at 2048, so about 60 minutes for all) and lands about 3 to 4 PM PT.
Logs: `logs/rescore_status.txt`, `logs/rescore_a.log`, `logs/rescore_b.log`, `logs/finalize_status.txt`. Outputs: `eval/`, `analysis_final/`.

## Arms L and P
Not run. PREREG_AMENDMENT_15 says that if coverage is below 80% of the 522 originals or of the 100 scored originals, arms L and P stop and are reported as a gate failure with no further changes.
Observed: 24 of 522 (4.6%) in the 512 to 1800 token band, 6 of the 100 scored. Widening the band changes it only to: 512 to 4096 tokens 152 of 522 (29.1%), 34 scored;
512 to 8192 tokens 292 of 522 (55.9%), 64 scored (`logs/diag2.txt`). No band reaches 80%.

## Partial S result already analysed (at 2048 tokens, 3 prompts, epochs 1, 15, 30)
`results/a15/partial_S_2048_06Dec2026/` holds `tables.md`, `analysis.md`, `analysis.json`. It is superseded by `final_06Dec2026/` when that lands.
