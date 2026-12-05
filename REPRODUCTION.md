# Reproduction status of Putnam-AXIOM Sec 3.4 (fine-tuning on originals)

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/REPRODUCTION.md>
**Last updated:** 2026-12-05, 10:55 AM PT (Grok Bot for Brando Miranda). This is a living document, updated as runs land.

## Verdict

**PARTLY:** at reasonable converged settings (LR 2e-4), fine-tuning on originals inflates originals (7B +40.7, 14B +45.3, Eric ck800 76) while variations stay flat in every prompt and size; but in our models the inflation appears only in the training-template prompt (none in Eric's recovered 0-shot pipeline — **pending clean rescore**, see below), and the published 80/33 is unreproducible and unrecoverable.

- **Confirmed:** in the training-template prompt, fine-tuning to convergence on the 522 originals inflates originals while variations stay flat (about 10), at 7B, 14B, and in Eric's recovered 14B checkpoint. Variations expose the memorization. This is the paper's qualitative claim.
- **Pending (P pipeline):** whether any of this inflation shows in Eric's exact recovered Apr 2025 eval pipeline (0-shot raw prompt, merged model). The first P-pipeline numbers were **withdrawn on 2026-12-05 10:48 PT** because some result files were truncated while being written ([commit 62f83da](https://github.com/brando90/putnam-axiom/commit/62f83da)). Clean, atomic reruns are in progress. No P numbers are quoted here until they finish.
- **Not reproduced:** the published 7B numbers 23 to 80 (originals) and 12 to 33 (variations). The 80/33 checkpoint and its second-round training settings are **unrecoverable**: Eric says the folder was emptied around Aug 2025 ([primary source](docs/provenance/eric_discord_2026-12.md)).
- **Baseline mismatch:** base 7B in Eric's recovered pipeline scores **15.4 (95% CI 12.2 to 18.6)** in his own 5-repeat rerun, vs **23** in the paper. Variations score 11.8 vs 12. About 76% of generations hit the 2048-token cap, and runs vary by up to 9 points.

Primary source for the provenance facts: [Eric's Discord message, verbatim](docs/provenance/eric_discord_2026-12.md). The same file holds Brando's requests of Dec 5, 2026.

## Where every number comes from

All of our runs use 100 originals and their matched variations (Putnam-AXIOM_Variations_v4), T 0.9, top-p 0.95, 2048 max tokens, 3 seeds, and paired bootstrap 95% CIs (10,000 draws over problems).

| Number | Model | Prompt | Pipeline / code | Commit (permalink) |
|---|---|---|---|---|
| Paper 23 to 80 / 12 to 33 | lost merged 7B (`merged_FINAL_FT`) | Eric: 0-shot raw | Eric's Apr 1 2025 `lm_harness_eval.py` | unrecoverable |
| Base 7B 15.4 (12.2 to 18.6) / 11.8 | base 7B | 0-shot raw | Eric's recovered pipeline, 5 repeats | Eric, `/lfs/skampere1/0/ericc27/repro_baseline_apr1/` |
| 7B L converged: 15.7 to 56.3 on originals (+40.7 [32.3, 49.0]); variations 12.3 to 10.3 | our 7B LoRA, full-text loss, LR 2e-4, epoch 49 | training template (0a376c1 / Mar 31) | our `eval_run_snap.py`, adapter via vLLM | [RESULTS](https://github.com/brando90/putnam-axiom/blob/62f83da/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/RESULTS_sec34_ft_recovery.md) |
| 14B L converged: 14.0 to 59.3 (+45.3 [37.0, 53.7]); variations 8.7 to 10.3 | our 14B LoRA, LR 2e-4, epoch 23 | training template | same | same |
| Eric ck800: 14.0 to 76.3 (+62.3 [54.7, 69.7]); variations 8.7 to 10.3 | Eric's recovered 14B LoRA, step 800 | training template | same | same |
| 7B L converged under the 4-shot harness: 21.7 to 11.0 / 17.3 to 10.0 | our 7B L | paper's 4-shot harness prompt | same | same |
| ck800 under the 4-shot harness: 26.0 to 10.3 / 22.3 to 11.0 | Eric ck800 | exact lm-eval fork render (A07) | same | same |
| Any model under Eric's 0-shot pipeline (arm P) | all | 0-shot raw | A10 pinned copy (vLLM 0.6.6.post1, lm-eval 0.4.8, merged fp16) | **pending clean rescore** ([prereg A10](https://github.com/brando90/putnam-axiom/blob/3ef06a6/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/PREREG_AMENDMENT_10_eric_pinned_pipeline_harness_diff_05Dec2026.md)) |

Every evaluation was preregistered (amendments 01 to 13) and committed before scoring. No checkpoint was ever picked by test score.

## Pre-fix vs post-fix lm-eval harness

Brando and Rylan later fixed the harness, so we scored the same models with both task-code versions. Pre-fix is emxia18/lm-evaluation-harness @157ba840 (Jan 2025). Post-fix is `src/lm_evaluation_harness/tasks/putnam_axiom` (this repo, 4137e44).

- **Unchanged:** prompt text and 4 few-shot examples (rendered prompts byte-identical), stop sequence, last-`\boxed{}` extraction, `is_equiv`, `normalize_final_answer`. The fallback regex only gained a trailing comma.
- **Changed:** the data source moved from local JSON to the HF dataset `Putnam-AXIOM/putnam-axiom-dataset-ICML-2025-522`, and variation selection went from random set 1 to 5 per run to fixed set 1.
- **Empirically:** the outputs and scores are identical, a difference of exactly 0.0 on every cell (base 7B, 7B L converged, 7B M converged; 3 seeds; originals and variation set 1). These cells come from fully written files (gzip intact, row counts complete, written before the truncation incident). The PR #8 cloud agent checked them independently and confirmed them: `experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/a10/{base7B,L-conv,M-conv}__{Hpre,Hpost}.jsonl.gz` on skampere1. **Harness check: confirmed.**
- **The harness version explains none of the gap.** The live effect is the **prompt format**: training template vs 0-shot raw vs 4-shot.
- We found no Rylan-authored commit in the history reachable to us. Brando's harness commits (Nov 26 to Dec 5 2024, incl. "fixed the random comma") predate 157ba840.

## Learning-rate sweep (A09): no detectable forgetting

7B L in Eric's schedule (warmup 50, cosine, effective batch 32, seed 42), LR 1e-5 / 5e-5 / 2e-4 for 10 epochs, plus an LR-0 no-op. The no-op equals the base everywhere, so the pipeline is sound.

- **Probe:** a held-out MATH-500 200-problem greedy probe (base 68.0) shows **no detectable forgetting** in any cell. The worst cell, 2e-4 at epoch 10, is **-2.0 [-7.5, +3.5]**. A small loss cannot be excluded.
- **Harness drop:** the 4-shot harness drop (about -10 to -13 on originals, CIs exclude 0) happens only in the fully short-output regime, at median 281 to 302 tokens vs 2048 for the base. It is a style shift toward the short human-written training solutions, not lost capability.
- **Dose:** the shift depends on LR x steps: 2e-4 by epoch 3, 5e-5 by epoch 10; 1e-5 only starts shortening by epoch 10.
- Preregistered verdict: MIXED (neither "LR-driven forgetting" nor "format-driven" met as written).
- A wide LR grid trained to convergence (A13) is running; see the status section.

## Run-to-run noise

- Eric reports single runs of his pipeline varying by **up to 9 points**. The rebuttal's single-run numbers are therefore noisy.
- Our 3-seed cells vary by about 3 to 8 points between seeds. All our claims use paired CIs over problems and seeds.

## Recipe provenance in git

- [`41ab6b4`](https://github.com/brando90/putnam-axiom/commit/41ab6b4) (2025-03-30) `src/contamination_ft.py`, round 1:
  - 7B LoRA r8, alpha 32, q/v; LR 2e-4; 10 epochs; batch 8; linear schedule, no warmup; fp16.
  - Prompt `Question: ... Solution: ...` with the instruction prefix.
  - pad = eos, so EOS labels are masked.
- [`0a376c1`](https://github.com/brando90/putnam-axiom/commit/0a376c1) (2025-03-31), the ADDITIONAL_TUNING script:
  - Saves `lora_finetuned_ADDITIONAL_TUNING_*` and merges to `merged_ADDITIONAL_TUNING_*`.
  - LR 2e-4, cosine_with_restarts, warmup 50, effective batch 32, 10 epochs, prompt `Problem: ... Solution: ...`.
  - As committed it names the 14B model and has the "continue from saved LoRA" block commented out, so it does not pin down the lost 7B second round.
- No `merged_FINAL_FT` weights, logs or W&B runs exist anywhere we can reach.
- A two-round rebuild (A11) is running.

## Rerun

Results branch: PR #8, branch `cursor/sec34-ft-recovery-a3fd`, experiment folder `experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/` (`expt_v1/scripts`, `expt_v1/results`).

```bash
git clone https://github.com/brando90/putnam-axiom.git && cd putnam-axiom && git checkout 62f83da
X=experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1
# Training-template eval (adapter through vLLM), one cell = 100 originals + 100 variations x 3 seeds:
python $X/scripts/eval_run_snap.py --cell LCT --model deepseek-ai/DeepSeek-R1-Distill-Qwen-7B \
  --lora <adapter_dir> --prompt-format eric_train --variation-snapshot 1 --out-dir $X/results/snap_eval_04Dec2026
# 4-shot harness: same command with --prompt-format harness (our render) or harness_exact (exact lm-eval fork render).
# Train our 7B L (LoRA r8/a32 q,v, LR 2e-4, full-text loss, stop rule):
python $X/scripts/train_sft.py --candidate LC --run --historical-train-on-all-522 \
  --train-file data/Putnam_AXIOM_Original_v3.json --matched-originals data/Putnam-AXIOM_Variations_v4/original.json --output-dir runs/train_LC
# Eric's pinned 0-shot pipeline (env: vllm==0.6.6.post1 lm-eval==0.4.8 transformers==4.52.3 torch==2.5.1 peft==0.14.0):
python $X/scripts/a10_merge.py --base deepseek-ai/DeepSeek-R1-Distill-Qwen-7B --adapter <adapter_dir> --dst merged/<name>
python $X/scripts/a10_pipeline.py --name <name> --model merged/<name> --out $X/results/a10 --arms P,Hpost,Hpre
# Paired analysis:
python $X/scripts/analyze_snap.py --dir $X/results/snap_eval_04Dec2026 --base baseT --after LCT --out ANALYSIS.json
python $X/scripts/analyze_a10.py $X/results/a10 ANALYSIS_A10
```

`a10_pipeline.py` needs a copy of Eric's task files (`eric_repro_copy/tasks`, from `/lfs/skampere1/0/ericc27/repro_baseline_apr1/tasks`). The pre/post-fix task dirs come from `a10_make_tasks.py`.

## Eval prompt formats and why they matter

_Being written (2026-12-05 11:00 AM PT): the exact prompt bytes for each format, real raw outputs, base vs FT scores per format, and likely examiner questions._

## Sanity checks

Karpathy-style sanity checks: [docs/reproduction/SANITY_CHECKS.md](docs/reproduction/SANITY_CHECKS.md) (written by a separate worker; link placeholder until that file lands).

## Status / pending (2026-12-05, 11:00 AM PT)

- **A10** (Eric's pinned pipeline on merged models, plus pre/post-fix harness arms): running on skampere1 GPUs 3 to 7.
  - P cells are being rescored cleanly (atomic writes) after the truncation incident. Interim P numbers are withdrawn.
  - ck800 and converged 14B L in P run first. ETA about 1 to 2 PM PT.
- **A11** (two-round rebuild: 41ab6b4 round 1, then 0a376c1 round 2 continuing the same adapter, then merge): round 1 training on GPU 2.
  - Scored in the training template, P and the 4-shot harness. ETA for results about 2 to 3 PM PT.
- **A12** (prompt-prefix ablation; [prereg 13bd4a7](https://github.com/brando90/putnam-axiom/blob/13bd4a7/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/PREREG_AMENDMENT_12_prompt_prefix_ablation_05Dec2026.md)):
  - Models: 7B L, 14B L and ck800, plus the bases.
  - Prompts: training template, Eric's P prompt, P without the instruction prefix, and training template without the prefix. "Training template plus prefix" is the training template itself.
  - Queued first on the dispatcher. It runs as soon as A10 frees GPUs.
- **A13** (wide LR grid; [prereg 13bd4a7](https://github.com/brando90/putnam-axiom/blob/13bd4a7/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/PREREG_AMENDMENT_13_wide_lr_grid_pa_curves_05Dec2026.md)):
  - Setup: 7B L, LR 1e-6 to 1e-3, trained to convergence or divergence.
  - Data: a seeded 10% PA validation slice (52 originals, never an eval problem). Train and val loss are logged each epoch.
  - Knob check: effective batch {8, 32} x warmup {0, 50}, at the LR with the lowest val loss.
  - Eric's config and standard LoRA are *reference/initial HPs, validated by PA curves*.
  - Checkpoints are chosen by curves and the probe, never by Putnam score. Both the train-loss-converged and the val-loss-optimal checkpoint are scored, in all 3 prompts plus the probe.
  - Compute: about 80 to 85 A100 GPU-h on idle GPUs. Curves land first. ETA for the full grid map: Sun Dec 6, about 8 AM to noon PT.
