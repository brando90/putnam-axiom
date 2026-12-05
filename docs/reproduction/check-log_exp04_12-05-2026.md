# Training check log: Putnam-AXIOM experiment 04 (Sec 3.4 FT recovery), 12-05-2026

12-05-2026. Filled by Grok Bot (sanity-pass worker) for Brando Miranda, from the blank template [`assets/check-log.md`](https://github.com/brando90/agents-config/blob/main/skills/ml-training-recipe/assets/check-log.md) of the agents-config skill [`ml-training-recipe`](https://github.com/brando90/agents-config/blob/main/skills/ml-training-recipe/SKILL.md) (agents-config `827e0ff`).
Experiment directory: `experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026` (PR #8, branch `cursor/sec34-ft-recovery-a3fd`, files at `13bd4a7`). This log lives on `main` under `docs/reproduction/` because that experiment directory exists only on the PR branch, which another worker is writing. Copy it into the experiment directory when PR #8 merges.
Write-up with excerpts: [SANITY_CHECKS.md](SANITY_CHECKS.md). Evidence: [`sanity_2026-12-05/`](sanity_2026-12-05/) (`E/` below = `docs/reproduction/sanity_2026-12-05/out/`).
Brief check numbers (1–8) are in brackets.

| Id | Check | Result | Observed | Evidence |
|---|---|---|---|---|
| D1 | Raw examples read | pass | [1] Training rows, the 100 originals, and all 5 variation sets were read. 100/100 originals are verbatim in the 522 training rows (intended). Gold answers: 62 numerical, 38 algebraic | `E/c1_data.json` |
| D2 | Distributions and outliers | pass | [1] Training length median 545 tokens, max 2035. One row over 2003 (`2022_B6`, not scored). Unscoreable golds: `2021_B6` (inequality) and `1976_A4` variation (tuple) fail even a gold self-match | `E/c1_data.json`, `E/c5_baselines.json` |
| D3 | Leakage across splits and into the input | **fail** | [1] Beyond the intended contamination: variation set 1 has 30/100 items ≥0.95 similar to their trained original, 53/100 same gold answer, 17 both. 3 verbatim copies (1 in set 1). The few-shot items overlap the 100. Effect is conservative: FT scores *below* base on the 17 (T: 27.5 → 9.8 for 7B), so it does not inflate variations. It must be stated, and A12/A13 should report the different-answer subset | `E/c1_data.json`, `E/regrade_*.json`, SANITY_CHECKS §1 |
| D4 | Exact evaluation bytes | pass | [1] T prompt is a byte prefix of the training text 100/100. Eric's P prompt taken from his own log equals description + `doc_to_text`. 4-shot render differences documented (AMENDMENT 07) | `E/c1_data.json` (`prompts`) |
| S1 | End-to-end simple model | skip | Pretrained-LM fine-tune: there is no hand-writable model for proof-style math. The end-to-end path (train → adapter → vLLM → grader → summary) has run for 1.5B/7B/14B | PR #8 `snap_eval_04Dec2026/` |
| S2 | Dumb baselines | pass | [5] empty 0, copy-problem 0, `\boxed{0}` 9/10, shuffled key 1.85, model at init = base (LR-0) | `E/c5_baselines.json` |
| S3 | Human baseline | skip | Putnam proofs: no human accuracy measured. Hand-scored 19 outputs instead (S16) | `E/c4_handcheck_dump.json` |
| S4 | Fixed seed, two runs match | **fail** | [6] Re-scoring the same file is deterministic. vLLM with LoRA is not bit-identical even under greedy (87/200 identical, 15/200 flip correctness). The 3 eval seeds are shared by all 200 requests, so noise is coupled across items: seed 2 gives 90–92% cap / 7–8% accuracy for every near-base 7B T cell | `E/c_seedcorr.txt`, vLLM `v1/worker/gpu_model_runner.py:343` |
| S5 | Augmentation and other regularizers off | fail (not blocking) | LoRA dropout 0.1 is on in every run, inherited from Eric. No augmentation | `runs/*/resolved_config.json` |
| S6 | Whole-split evaluation, enough digits | pass | 100 + 100 items per seed, 3 seeds, 0.1-point resolution | `E/c6_files.json` |
| S7 | Loss at initialization | pass | [2] Expected ~1.2–1.5 nats/token. 7B base 1.2907 (LR-0, steps 1–10), step-1 losses 1.41 (7B), 1.43 (14B), 1.54 (1.5B), Eric 14B 1.3133 | `E/c7_curves.json` |
| S8 | Final bias matches the label statistic | skip | Pretrained head, covered by S7 | — |
| S9 | Input-independent baseline | pass | [5] Problem-free outputs (empty, constant) score 0–10 vs base 15.7–21.7 | `E/c5_baselines.json` |
| S10 | Overfit one batch | pass (partial; running) | [3] 1.5B, 4 scored originals, LoRA r8, constant LR 3e-4: train loss 1.97 → 0.062 by step 50 (dropout on). Eval-mode loss and greedy recitation pending in `overfit_1p5B.json` | `E/overfit_1p5B.json` |
| S11 | Training loss falls when capacity grows | pass | Final train loss 1.5B 0.33, 7B 0.035, 14B 0.029 (same recipe) | `E/c7_curves.json` |
| S12 | Batch visualized at the model input | skip | Decoded text from the same `train_sft.prompt` + tokenizer was dumped. The collated tensor (left pad, labels) was not dumped from inside the Trainer | `E/c1_data.json` |
| S13 | Predictions on a fixed batch across steps | skip | No fixed-batch frames were saved by the runs. The epoch checkpoints in T serve as coarse frames (originals 12–16 until epoch 10, 56 at convergence) | SANITY_CHECKS §7 |
| S14 | Gradients match the intended dependency | skip | Stock HF causal LM + PEFT, no custom broadcasting. The M masking was checked by the loss (1.1512 vs 1.4127) and by `test_mc_collator.py` | `E/c7_curves.json` |
| S15 | One change at a time | pass | The amendments change one factor per arm: loss (L vs M), size (1.5/7/14B), format (T/4-shot/P), harness version, LR (A09) | PR #8 PREREG_AMENDMENT_01–13 |
| S16 | Hand score matches the code | pass | [4] 19/19 hand = parser. Regrade of 4,200 rows: 0 mismatches | `E/c4_handcheck_dump.json`, `E/regrade_*.json` |
| O1 | A model can fit the training split | pass | 7B/14B/ck800 fit to loss ≤0.035 and recite training solutions on originals (median similarity 0.43/0.31/0.65 vs base 0.02) | `E/c7_curves.json`, SANITY_CHECKS §1 |
| O2 | Constant learning rate | **fail** | [7] Reported converged runs use linear decay over a 50-epoch cap. The 7B L stop (epoch 49) fired at LR 6e-8, and the 1.5B at loss 0.33. The stop rule is confounded with the schedule | `E/c7_curves.json` |
| O3 | One new input at a time | skip | Single input (text); not applicable | — |
| L1 | Chat template matches across train and evaluation | pass | No chat template in train or T eval (raw text, BOS only). T prompt = byte prefix of training text. 4-shot and P intentionally differ (that is L2) | `E/c1_data.json` |
| L2 | Prompt-format sensitivity | pass | Base: 4-shot 21.7/17.3, T 15.7/12.3, P 15.4/11.8 (Eric). The FT originals gain exists in T only. That is reported in REPRODUCTION.md, and A12 ablates the prefix | REPRODUCTION.md, PR #8 RESULTS |
| L3 | No-update run reproduces the base metrics | pass | [2] LR-0 adapter `lora_B` max \|x\| = 0.0. Scores within CI of base in all formats and the probe | `E/lr0_zero.json`, A09 table |
| L4 | Raw generations at the loss and at the metric | pass | Training text (loss bytes) and raw generations with stop reason / token count saved side by side | `E/c1_data.json`, `E/c4_handcheck_dump.json` |
| L5 | Hand-checked extraction, truncation, and stops | pass (with finding) | Right, wrong, multi-box, truncated, gold-in-reasoning, truncated-box cases agree. Finding: 4-shot outputs run on into copied few-shot problems (base 8%, 7B L epoch 10 21%), missed by the `"Problem:\n"` stop | `E/c4_fscopy.txt` |
| L6 | Saved outputs cover the split | pass | [6] 386/386 seed files 100+100 unique ids. Summaries recomputed equal. 0 bad files in PR #8 at `13bd4a7` | `E/c6_files.json` |
| L7 | Forgetting probe | pass | MATH-500 200 greedy: worst −2.0 [−7.5, 3.5]; reported in REPRODUCTION.md | PR #8 `results/a09_probe/` |
| L8 | Memorization and generalization | pass | Originals: near-verbatim recitation (4–14% of outputs ≥0.8 similar to the training solution, 92–93% of those correct). Variations: ≤0.3% recitation, at the const-0 baseline | SANITY_CHECKS §1 |
| G1 | Gate: earlier rows pass | **fail** | D3, S4, O2 fail (S5 not blocking). Regularization and tuning rows wait for fixes (per-request seeds, constant-LR / validation-slice curves in A13, near-duplicate split reporting) | this log |
| R1 | More real data, then one regularizer at a time | skip | Gate not passed. Also the experiment is a contamination design (no more data by construction) | — |
| R2 | Early weights or activations | skip | Transformer + LoRA; no comparable first-layer filter | — |
| T1 | Wide learning-rate and epoch search | fail (in progress) | [8] Reported LR 2e-4 is an inherited reference. A09 tried 1e-5/5e-5/2e-4 for 10 epochs only, with no validation split. A13 (1e-6–1e-3 to convergence, PA val slice) is running | PR #8 PREREG_AMENDMENT_13 |
| T2 | Seed noise and 95% interval | **fail** | [6] 3 eval seeds, paired bootstrap over problems, 1 training seed. Seed coupling makes problem-level CIs too narrow for base-like cells (base T originals by seed 14/23/10) | `E/c_seedcorr.txt` |
