# 04 — Section 3.4 fine-tune, provenance and reproduction, 100 matched items

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/README.md>

**TLDR (updated 12-13-2026):** The re-runs finished. Fine-tuning on the originals inflates the originals and not the variations, but only once LoRA training reaches loss about 0.03 and only in a prompt that matches the training text (7B, LR 1e-3, epoch 29: originals 16.4% to 78.4%, variations 14.0% to 12.1%; Eric Chen's recovered 14B ckpt-800: 14.0% to 76.3% and 8.7% to 10.3%). Under the 4-shot harness no fine-tune inflates either split. The published 23%->80% / 12%->33% pair is not reproduced. Final verdict, tables and QA: [../06_sec34_final_verdict_13Dec2026/README.md](../06_sec34_final_verdict_13Dec2026/README.md). (Original 12-04 TLDR: Eric Chen said the figures came from a LoRA full-text next-token run of DeepSeek-R1-Distill-Qwen-7B; the checkpoint was not found.)

**Paper:** [`paper/main.pdf`](paper/main.pdf) (LaTeX source [`paper/main.tex`](paper/main.tex)). An ICML-style write-up of the protocol, every prompt (summary and exact text), the paired two-level bootstrap results, the 4-shot diagnosis, and the open items. Cite the original paper as Gulati et al. (ICML 2025, PMLR 267:20723–20747; arXiv:2508.08292), Sec 3.4.

## Goal and decision

The uncertainty that matters for the December 10, 2026 defense is whether the Section 3.4 slide rests on a recovered run. The cheapest decisive evidence was the rebuttal document and the training-script history, not a new 7B training job. Finding the written configuration without a log means the slide goes to backup. A later GPU run of candidate A answers whether the gap appears again. It does not identify the 2025 checkpoint.

## Structure

```text
04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/
├── README.md
├── PROTOCOL.md
├── results.md
├── CKPT_ft_recovery.md
├── RESULTS_sec34_ft_recovery.md
├── paper/                 (ICML-style write-up: main.tex, main.pdf, refs.bib, scripts/)
└── expt_v1/
    ├── cc.md
    ├── requirements-gpu.txt
    ├── historical_snapshots/
    ├── scripts/
    ├── figures/published_sec34_accuracies.png
    └── results/
```

## Method

1. Read every historical `contamination_ft.py`, the DeepSpeed configs, the converter, and `lm_harness_eval.py` from git, and parse the abstract syntax tree so comments are not treated as executed code.
2. Compute optimizer steps for world sizes 1, 2, and 4 with the transformers 4.51.3 floor-division formula.
3. Join the 522 training rows to the 100 matched originals and the five variation snapshots.
4. Read the ICML rebuttal doc and the area-chair draft. Search WandB, the Hub, Gmail, Drive, and Slack for a log or a checkpoint. Do not contact coauthors.
5. Freeze `PROTOCOL.md`, then run only the checks that fit on a CPU. Leave the 7B training for a GPU host.

## Dependencies

Released data in `data/`. Harness grader in `src/lm_evaluation_harness/tasks/putnam_axiom/utils.py`. Historical snapshots are copies of git blobs, named by commit. A GPU, a WandB key, and SNAP login were not available on 12-04-2026.

## Status

| Step | Status | Notes |
|---|---|---|
| Forensic report | Done | `RESULTS_sec34_ft_recovery.md`, 12-04-2026 |
| Data, AST, and step checks | Done | `expt_v1/results/*.json` |
| Protocol frozen | Done | `PROTOCOL.md`, before any new fine-tune |
| Candidate A training and 12 eval cells | Blocked | No GPU. `expt_v1/scripts/run_gpu.sh A` |
| WandB and SNAP artifact search | Blocked | No API key, no SSH |
