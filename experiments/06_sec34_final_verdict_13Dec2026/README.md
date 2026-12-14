# 06 — Section 3.4 final verdict (fine-tune contamination) • 12-13-2026

**TLDR:** Confirmed, scoped. Fine-tuning on the Putnam-AXIOM originals inflates accuracy on the originals and not on the functional variations, but only once LoRA training fits the training set to a loss of about 0.03 and only in a prompt that matches the training format. The published 23% → 80% / 12% → 33% pair is not reproduced: about 80% on originals is reached, about 33% on variations never is. No new GPU run was needed (Cursor and Gemini QA agreed). Publishable as an arXiv technical note and a Stanford SDR deposit once the author confirms authors and acknowledgments; not a main-conference paper.

Inputs (all committed in [`../04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/`](../04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/)): A13 learning-rate grid ([`A13_FINAL_06Dec2026.md`](../04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/A13_FINAL_06Dec2026.md), copied from SNAP on 12-13-2026), A15 short-target arms ([`a15/final_06Dec2026/`](../04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/a15/final_06Dec2026/)), Eric Chen's recovered 14B checkpoint ([`RESULTS_sec34_ft_recovery.md`](../04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/RESULTS_sec34_ft_recovery.md)). This folder adds no new scores; every number below is copied from those files.

## Hypothesis

Paper Section 3.4 (Gulati et al., ICML 2025, PMLR 267; arXiv:2508.08292): fine-tuning on the originals (contamination) inflates accuracy on the originals but not on the functional variations. Published: originals 23% → 80%, variations 12% → 33%, 100 matched pairs. Flagged as unverified by Sanmi Koyejo on 11-24-2026.

## Terms

- **Model.** 7B = DeepSeek-R1-Distill-Qwen-7B. 14B = DeepSeek-R1-Distill-Qwen-14B. Every fine-tune is LoRA rank 8, alpha 32, on q_proj and v_proj, trained on all 522 originals (52 of them held out as a validation slice in A13), single training seed: 42 for the runs tabulated below (A13, A15, ck800), but 0 for the earlier L and M runs of experiment 04 (checked against each run's resolved_config.json on 13 December 2026; see experiment 04 `expt_v1/results/training_configs_snap/`).
- **A13.** Preregistered learning-rate (LR) grid, 1e-6 to 1e-3, batch 32, warmup 50, full-text loss, stop rule (epoch-mean loss ≤ 0.03, or < 1% improvement for 2 epochs, cap 50). **conv** = the stop-rule checkpoint; **valopt** = the epoch with the lowest validation loss. Knob arms repeat LR 1e-3 with batch 8 or 32 and warmup 0 or 50 (b8w50, b32w0, b8w0). No checkpoint was chosen by a test score.
- **A15 S.** 7B trained 30 epochs on the short official solutions in the training text format. **A15 C.** The same solutions in the 4-shot harness format.
- **ck800.** Eric Chen's recovered 14B LoRA checkpoint (step 800, about 50 epochs, loss 0.021), March 2025.
- **O (Originals).** The 100 matched originals. They sit inside the 522 training problems on purpose (that is the contamination).
- **V (Variations).** The matched functional variations (Putnam-AXIOM Variations v4). A13 pools variation sets 1 to 5; A15 and ck800 use set 1.
- **Prompts.** **TT** = training text (the fine-tuning format, cut at "Solution:"; 5 eval seeds). **P** = Eric Chen's 0-shot pipeline (3 seeds in A13, 5 in A15). **H** = the paper's 4-shot lm-eval harness (Hpre render; 3 seeds in A13, 5 in A15; ck800 uses the exact fork render, A07).
- **Cells.** "base % → fine-tuned % (Δ points [95% CI])". Base = the same untuned model in the same prompt. 2048 max tokens, temperature 0.9.
- **CI.** Two-level paired bootstrap, 10,000 draws: resample the 100 problem slots (each slot is one family: an original and its variations, so variation intervals are family-clustered) and, within each model, the eval seeds. Intervals do not include training-seed variance.

## Originals

| Run (7B unless noted) | Train loss at checkpoint | TT | P | H |
|---|---|---|---|---|
| **A13 LR 1e-3, conv epoch 29 (primary grid arm)** | 0.029 | 16.4% → 78.4% (Δ +62.0 pts [+54.0, +69.8]) | 14.7% → 50.3% (Δ +35.7 pts [+24.7, +46.3]) | 17.7% → 12.7% (Δ −5.0 pts [−12.3, +3.0]) |
| A13 LR 1e-3 b8w50, conv epoch 24 | 0.028 | 16.4% → 85.4% (Δ +69.0 pts [+61.2, +76.6]) | 14.7% → 74.0% (Δ +59.3 pts [+49.0, +69.3]) | 17.7% → 17.3% (Δ −0.3 pts [−8.7, +8.0]) |
| A13 LR 1e-3 b32w0, conv epoch 27 | 0.028 | 16.4% → 78.6% (Δ +62.2 pts [+53.2, +70.6]) | 14.7% → 50.7% (Δ +36.0 pts [+26.0, +45.7]) | 17.7% → 9.0% (Δ −8.7 pts [−16.0, −1.7]) |
| A13 LR 1e-3 b8w0, conv epoch 24 | 0.028 | 16.4% → 77.6% (Δ +61.2 pts [+53.2, +68.6]) | 14.7% → 66.3% (Δ +51.7 pts [+40.0, +62.7]) | 17.7% → 11.7% (Δ −6.0 pts [−14.3, +2.0]) |
| A13 LR 1e-3, valopt epoch 6 | 0.697 | 16.4% → 13.2% (Δ −3.2 pts [−9.6, +3.2]) | 14.7% → 13.7% (Δ −1.0 pts [−9.0, +7.0]) | 17.7% → 13.7% (Δ −4.0 pts [−11.7, +4.0]) |
| A13 LR 3e-4, conv epoch 50 (cap) | 0.110 | 16.4% → 16.4% (Δ +0.0 pts [−7.0, +7.0]) | 14.7% → 12.3% (Δ −2.3 pts [−10.3, +5.7]) | 17.7% → 11.0% (Δ −6.7 pts [−14.3, +1.0]) |
| A15 S (short solutions, TT format), epoch 30 | n/a (recitation stop) | 15.6% → 41.4% (Δ +25.8 pts [+15.8, +35.8]) | 13.0% → 19.2% (Δ +6.2 pts [−1.2, +13.8]) | 17.4% → 15.4% (Δ −2.0 pts [−8.6, +4.4]) |
| A15 C (short solutions, 4-shot format), epoch 30 | n/a (recitation stop) | 15.6% → 13.6% (Δ −2.0 pts [−7.8, +4.0]) | 13.0% → 13.6% (Δ +0.6 pts [−6.0, +7.6]) | 17.4% → 48.4% (Δ +31.0 pts [+21.6, +40.4]) |
| 14B ck800 (Eric Chen, 2025) | 0.021 | 14.0% → 76.3% (Δ +62.3 pts [+54.7, +69.7]) | see A10 in 04 | 26.0% → 10.3% (Δ −15.7 pts [−21.0, −10.7]) |

LR 1e-6 to 1e-4 (conv and valopt) all sit between −11.7 and +3.0 points on originals; see A13_FINAL.

## Variations

| Run (7B unless noted) | TT | P | H |
|---|---|---|---|
| **A13 LR 1e-3, conv epoch 29 (primary grid arm)** | 14.0% → 12.1% (Δ −1.9 pts [−6.1, +2.4]) | 13.3% → 11.4% (Δ −1.9 pts [−6.5, +2.3]) | 16.5% → 7.5% (Δ −9.1 pts [−13.4, −5.1]) |
| A13 LR 1e-3 b8w50, conv epoch 24 | 14.0% → 16.7% (Δ +2.7 pts [−1.9, +7.4]) | 13.3% → 15.0% (Δ +1.7 pts [−3.5, +6.7]) | 16.5% → 11.1% (Δ −5.4 pts [−9.9, −1.1]) |
| A13 LR 1e-3 b32w0, conv epoch 27 | 14.0% → 13.8% (Δ −0.2 pts [−4.6, +4.2]) | 13.3% → 12.1% (Δ −1.3 pts [−5.9, +3.3]) | 16.5% → 7.5% (Δ −9.1 pts [−13.8, −4.8]) |
| A13 LR 1e-3 b8w0, conv epoch 24 | 14.0% → 16.5% (Δ +2.5 pts [−2.0, +7.3]) | 13.3% → 14.3% (Δ +0.9 pts [−3.9, +5.5]) | 16.5% → 9.5% (Δ −7.0 pts [−11.7, −2.8]) |
| A13 LR 1e-3, valopt epoch 6 | 14.0% → 12.2% (Δ −1.8 pts [−5.8, +2.2]) | 13.3% → 11.1% (Δ −2.2 pts [−6.9, +2.3]) | 16.5% → 8.3% (Δ −8.3 pts [−12.9, −4.1]) |
| A13 LR 3e-4, conv epoch 50 (cap) | 14.0% → 9.5% (Δ −4.5 pts [−8.4, −0.7]) | 13.3% → 10.0% (Δ −3.3 pts [−8.0, +1.2]) | 16.5% → 8.0% (Δ −8.5 pts [−13.2, −4.4]) |
| A15 S (short solutions, TT format) | 11.2% → 11.2% (Δ +0.0 pts [−6.0, +6.2]) | 11.2% → 12.6% (Δ +1.4 pts [−4.2, +7.2]) | 17.4% → 10.8% (Δ −6.6 pts [−12.4, −0.8]) |
| A15 C (short solutions, 4-shot format) | 11.2% → 10.6% (Δ −0.6 pts [−7.6, +6.6]) | 11.2% → 11.0% (Δ −0.2 pts [−5.4, +4.8]) | 17.4% → 12.6% (Δ −4.8 pts [−11.4, +1.8]) |
| 14B ck800 (Eric Chen, 2025) | 8.7% → 10.3% (Δ +1.7 pts [−3.0, +6.3]) | see A10 in 04 | 22.3% → 11.0% (Δ −11.3 pts, interval in A07) |

No variation cell in any arm, learning rate or prompt has a 95% interval above 0. The largest variation point gain anywhere is +2.7 points.

## Verdict

**CONFIRMED, scoped.** Fine-tuning on the originals until the training set is fit to a loss of about 0.03 inflates originals by 61 to 69 points in the training text (and 36 to 59 points in Eric Chen's 0-shot pipeline), while variations stay flat (−1.9 to +2.7 points, every interval includes 0). The gap (originals gain minus variations gain) in the primary cell is +63.9 pts [+56.0, +71.4] in TT and +37.6 pts [+26.6, +48.1] in P.

Scope that must travel with the claim:

1. **Fit threshold.** Inflation appears only after training loss drops below about 0.05 (LR 1e-3 primary arm: 20.2% at epoch 20, loss 0.094; 46.0% at epoch 25, loss 0.046; 78.4% at epoch 29, loss 0.029). LR 1e-6 to 3e-4 never fit that far and show none; validation-optimal checkpoints show none. The preregistered grid verdict is therefore **PARTIAL** for TT and P, **NOT SUPPORTED** for H.
2. **Prompt match.** Models trained in TT format are worse than base under the 4-shot harness on both splits. A model trained in 4-shot format (A15 C) inflates 4-shot originals (+31.0) instead, with variations again flat. The inflation follows the training format.
3. **Token budget.** At 2048 tokens the base 7B hits the cap on about 70–78% of items. At 8192 tokens the base reaches 37.0% (O) and 30.4% (V) in TT; the weakly fitted A15 S gain shrinks to +5.8 [−5.6, +17.0]. The strongly fitted A13 checkpoints mostly finish under 2048 tokens (median 748, 4.7% capped), so their originals level should hold, but the gain against an 8192-token base would be smaller. Not rescored.
4. **Published pair not reproduced.** The ~80% originals level is reached only by heavily fitted runs scored in the training text (77.6–85.4% for 7B LR 1e-3; 76.3% for ck800); the 33% variations level is outside every variation interval. Bases here are 13–18% (O) and 9–17% (V), not 23% and 12%. The 2025 checkpoint and its second-round config are unrecoverable; ck800 is 14B.
5. **Limits.** One training seed (the knob arms are hyperparameter repeats, not seed replicates); one model family; rank-8 LoRA on q and v only; 100 problem families; Variations v4 (30 of 100 set-1 items are near-copies, 3 are byte-identical leaks — these bias toward finding variation inflation, and none appears); 9 set-1 variation answer-key errors found in experiment 05 are not re-graded here.

## What was run, and what was not

- **A13** (finished 12-06-2026 20:51 PT on skampere1; this is the decisive run) and **A15 S/C** (finished 12-06-2026 on skampere2) are the evidence. A13 results were never pushed before today.
- **A16 not run (QA consensus).** A16 would train A15 arms L and P on the 292 problems with long traces and score the 64 covered originals. 62 of those 64 are already solved by the base model, so A16 would measure self-distillation, not contamination, and it answers A15's narrow 4-shot question, not Section 3.4. Both reviewers said drop it. No GPU was free on SNAP on 12-13-2026 at 17:15–18:20 PST anyway (skampere1, skampere2, skampere3 fully occupied by other users; mercury1/2 have 16 GB A4000s with full disks).
- **Optional, not needed for the verdict:** (a) 8192-token rescore of the A13 LR 1e-3 epoch-29 checkpoint in TT and P (about 1–2 GPU-hours, no training); (b) two more training seeds of the A13 LR 1e-3 b32w50 arm (about 4–5 GPU-hours); (c) CPU re-grade with experiment 05's corrected variation keys; (d) v5 variation rescore.

## Publishability

| Venue | Verdict | What is left |
|---|---|---|
| arXiv technical note | Yes | Author list, affiliation, contact and acknowledgments (T8) and the go-ahead. T5, T6 and T9 were closed on 13 December 2026 (see the paper's open-items table). The source bundle is in [`arxiv_bundle/`](arxiv_bundle/README.md); its plain-text abstract is 2375 characters, above arXiv's 1920-character metadata limit, so it needs shortening for the form. The tech report ([`../04_.../paper/main.pdf`](../04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/paper/main.pdf)) verdict, abstract and A13/A15 sections were updated 12-13-2026. |
| Stanford SDR / SearchWorks | Yes | Same as arXiv, then the author's go-ahead; fill \SDRIdentifier after deposit. |
| Workshop (evaluation, contamination or reproducibility) | Plausible | Reframe around "few-shot harnesses hide memorization unless the training format matches" and the fit threshold; add 2 training seeds. |
| Main conference | No | One model family, one seed, one LoRA recipe, 100 families; would need v5, a second family, full fine-tuning and realistic mixture contamination. |

Nothing has been uploaded to arXiv or Stanford.

## QA

Reviewer prompts (in Brando's voice) and full outputs are in [`qa/`](qa/).

| Reviewer | Verdict | More runs? | Publishable |
|---|---|---|---|
| Cursor CLI, grok-4.7-xhigh (main) | Confirmed only at training loss ~0.03 in a matched prompt; published 80/33 not confirmed; grid PARTIAL | No (optional 8192-token rescore of epoch 29; A16 is the wrong run) | arXiv note and SearchWorks after the verdict rewrite; workshop only with that scope; main conference no |
| agy, gemini-4-carbon, effort high (light QA) | Confirmed under cue-matched convergence (loss ≤ 0.035); refuted if stated for every prompt or for early-stopped models; 80/33 not reproduced | No (A16 dropped: 62/64 base-solvable) | arXiv and SDR yes; workshop if reframed; main conference no |

Both reviewers asked that the 12-05 tech-report sentence "7B shows no effect in Eric's pipeline" be removed (A13 LR 1e-3 refutes it) and that A13 be committed before landing PR #8; both are done in this commit.

## Reproduce

All numbers come from committed files in experiment 04. Re-derive A13 tables with `experiments/04_.../expt_v1/scripts/a13_analyze.py` on SNAP (raw generations at `skampere1:/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026/`, SHA-256 list in `expt_v1/results/a13/final_06Dec2026/RAW_GENERATIONS_SHA256.txt`).
