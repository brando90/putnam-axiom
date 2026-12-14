Putnam-AXIOM §3.4 (International Conference on Machine Learning 2025, arXiv 2508.08292) is a real contamination effect only after the training loss reaches about 0.03 and only when the eval prompt matches the fine-tune. In that cell the 100 originals land at 78–85% (published 80%) and the functional variations stay at about 10–17% (published 33%).

This is one review of the four excerpts in this folder. The intervals below are the reports’ own two-level paired bootstraps (10,000 draws, seed 0, 100 problem slots). I did not recompute them from raw logs.

## 1. Verdict

**Confirmed, only inside that regime.** The published pair 23%→80% and 12%→33% is not confirmed. Read as “any fine-tune until the stop rule fires, in every prompt,” the pre-registered grid verdict is **partial** for the training template and for Eric’s zero-shot pipeline, and **not supported** for the 4-shot harness.

The honest primary cell is the one pre-registered grid arm that actually met the loss ≤ 0.03 stop: DeepSeek-R1-Distill-Qwen-7B, low-rank adaptation rank 8, alpha 32, on query and value projections, learning rate 1e-3, batch 32, warmup 50, training seed 42, epoch 29 (train loss 0.029, validation loss 1.981). Same prompt’s base, 100 originals, variations = sets 1–5 pooled:

| Prompt | Originals | Variations (sets 1–5) | Gap (originals gain − variations gain) |
|---|---|---|---|
| Training template (5 eval seeds) | 16.4% → 78.4% (+62.0 [+54.0, +69.8]) | 14.0% → 12.1% (−1.9 [−6.1, +2.4]) | +63.9 [+56.0, +71.4] |
| Eric’s zero-shot pipeline (3 seeds) | 14.7% → 50.3% (+35.7 [+24.7, +46.3]) | 13.3% → 11.4% (−1.9 [−6.5, +2.3]) | +37.6 [+26.6, +48.1] |
| 4-shot harness (3 seeds) | 17.7% → 12.7% (−5.0 [−12.3, +3.0]) | 16.5% → 7.5% (−9.1 [−13.4, −5.1]) | +4.1 [−4.1, +13.1] |

The three learning-rate 1e-3 knob arms (batch 8 or 32, warmup 0 or 50) replicate the training-template originals result: **85.4%, 78.6%, 77.6%**. Their variation gains are +2.7, −0.2, and +2.5 points, and every one of those intervals includes 0. Eric’s recovered 14B checkpoint ck800 (loss 0.021) is **76.3% / 10.3%** in the training template (originals gain +62.3 [+54.7, +69.7]; variations gain +1.7 [−3.0, +6.3]). Snapshots 2–5 sit at 75.0–76.7% and 8.7–11.7%. The report states that 80 lies inside ck800’s training-template originals interval and that 33 lies outside every ck800 variation interval.

Putting 78.4, 85.4, 78.6, 77.6, and ck800 76.3 next to the published 80% is legitimate **as training-template levels of runs whose training loss reached about 0.02–0.03**. The mean of those four 7B levels is exactly 80.0. Quote the four levels. The variations half of that sentence is also legitimate: those same cells are 12.1, 16.7, 13.8, 16.5, and ck800 10.3, against bases of 14.0 and 8.7. No variation-gain interval in the loss ≤ 0.03 training-template cells reaches a 33% level (the highest upper bound is +7.4 points, from a 14% base).

That sentence becomes a cherry-pick if it is asked to stand for the experiment:

- **Six of the seven pre-registered learning rates never do this.** At the stop-rule checkpoint, training-template originals stay between 12.8% and 18.8% for 1e-6 through 3e-4. Learning rate 3e-4 ran to the 50-epoch cap at train loss 0.110 and scored 16.4% → 16.4% (+0.0 [−7.0, +7.0]) on originals, with variations **down** (−4.5 [−8.4, −0.7]). The grid rule required every sensible arm. Every arm was “sensible” (nothing diverged, MATH-500 never showed a probe drop whose interval lay entirely below 0). The filter did nothing. The pre-registered summary is partial because most of the grid never fits.
- **“Best learning rate by validation loss” does not pick these checkpoints.** Minimum validation losses are 0.736, 0.735, and 0.733 at learning rates 1e-4, 3e-4, and 1e-3. That is a tie, and those minima are at epochs 15, 7, and 6. The epoch-29 checkpoint has validation loss 1.981, the worst in the grid. The validation-optimal checkpoint of the reference arm is 16.4% → 13.2% on originals (−3.2 [−9.6, +3.2]) and 14.0% → 12.2% on variations. Memorization appears only after training past that minimum: epoch 20 is still 20.2% (loss 0.094), epoch 25 is 46.0% (loss 0.046), epoch 29 is 78.4% (loss 0.029). Variations stay flat along that path.
- **The zero-shot pipeline does not reproduce 80%.** The reference arm is 50.3%. The knobs are 74.0%, 50.7%, and 66.3%. Batch 8 transfers more than batch 32. The 12-05-2026 tech-report sentence that 7B shows no effect in Eric’s pipeline is false for these learning-rate 1e-3 checkpoints (gains +36 to +59 points, intervals above 0). It may still describe the older learning-rate 2e-4 7B run; these excerpts do not contain that pipeline cell.
- **Other runs that also reached loss about 0.03 do not land on 80%.** The earlier 7B full-text run (learning rate 2e-4, epoch 49, loss 0.035) is 56.3% / 10.3% in the training template (+40.7 [+32.3, +49.0]). The 14B re-train (epoch 23, loss 0.029) is 59.3% / 10.3% (+45.3 [+37.0, +53.7]). Same qualitative pattern, lower originals level. The 1.5B run plateaued at loss 0.331 and did not memorize (7.7% / 6.0%).
- **The published bases are a different pair.** Training-template bases here are about 14–16% and 9–14%, not 23% and 12%. A 78% level with a +62 point gain is a different trajectory from 23%→80%.

Under the 4-shot harness the hypothesis fails for every template-trained checkpoint, including ck800 (harness originals 11.3%, 10.3%, or 7.0% depending on render and decoding, all below the 14B base).

## 2. Are more runs necessary?

**No.** The qualitative hypothesis is already decided by the loss ≤ 0.03 checkpoints you have: four 7B learning-rate 1e-3 arms, the older 7B and 14B stop-rule runs, and ck800. Variations are flat or down in all of them. Amendment 16 answers a different question (whether long chain-of-thought targets would reveal memorization under the 4-shot prompt). Its coverage gate already failed, the 64 covered problems are ones the base can already solve or rationalize, and a positive result there would not rescue 33% or the harness behavior of the template-trained models.

A second training seed, a 14B learning-rate 1e-3 re-run, and a v5 variation rescore are optional. v5 is the weakest of the three as a threat: the v4 pool already contains 30/100 set-1 near-copies plus three byte-identical leaks, which should have made variation inflation easier to see. Leak-excluded numbers match the all-items numbers, and Amendment 15’s 67 clean variations stay flat too.

The single follow-up that could still change a **number you might quote**, without being required for the verdict, is a no-training rescore of the reference epoch-29 checkpoint at a max length of 8192, training template and the zero-shot pipeline, originals and variations. Amendment 15’s short-solution arm looked like +25.8 points on originals at 2048 tokens and like +5.8 [−5.6, +17.0] at 8192, because the base rose from 15.6% to 37.0% once it was allowed to finish. The epoch-29 model itself is mostly not hitting the cap (median 748 tokens, 4.7% capped), so its 78.4% level should barely move; the base would. That can shrink the gain. It cannot manufacture a 33% variation accuracy. I would not block the verdict on it, and I would not spend the Amendment 16 budget.

## 3. Scope that has to sit in the verdict

- **Prompt match.** Large inflation in the training template, smaller inflation in the zero-shot pipeline, none in the 4-shot harness, for models trained on the training template. Amendment 15 arm C is the mirror: short solutions in harness format reach 17.4% → 48.4% (+31.0 [+21.6, +40.4]) under the 4-shot prompt and 15.6% → 13.6% under the training template, with clean variations still not up. The harness is not immune. It is immune to a **mismatched** fine-tune. Arm C tops out at 48%, not 80%.
- **The harness drop is real and is sometimes a drop on both splits.** At epoch 29, variations fall by 9.1 points with the interval entirely below 0. “Does not inflate variations” is right. “Variations are unchanged” is wrong for the harness, and wrong for Amendment 15 at 8192 tokens, where short-solution fine-tuning cuts variation accuracy by about 14–20 points.
- **Fit threshold.** The effect shows up at train loss about 0.03 after validation loss has roughly tripled. Validation-optimal checkpoints do not show it. Quote the pre-registered grid word **partial** next to any “confirmed.”
- **One training seed (42).** The four knobs share it. They are hyperparameter replicates. ck800 is the actual independent training run. Eval-seed intervals do not cover training-seed variance; write “single training seed.”
- **v4 variations.** 30/100 set-1 near-copies, three byte-identical items. Pooled sets 1–5 are the Amendment 13 estimand (100 family slots, not 500 independent problems). Amendment 15 and the 12-04-2026 ck800 table are set 1 only. Do not average those bases together. v5 is unscored.
- **Recipe.** Rank-8 low-rank adaptation on query and value only, this Qwen distill family, temperature 0.9, 2048 tokens, except the cells marked otherwise. Full-parameter fine-tuning was not run. The 12-05-2026 line that full fine-tuning would memorize at least as much is an expectation, not a result.
- **Length.** Low learning rates hit the 2048 cap about 70% of the time. The memorizing checkpoint mostly does not. Amendment 15 shows a milder fine-tune’s originals gain losing significance at 8192 tokens. Do not describe the +62 point gain as the gap against a base that was allowed to finish a long trace.
- **What was trained on.** The 100 scored originals sit inside the training pool on purpose. This is train-item accuracy. The tech report’s init check mentions 470 training rows and a 52-row validation slice (470+52=522). The verdict should say whether those 52 rows were withheld from the gradient. A held-out slice with loss 1.981 beside train loss 0.029 is the overfitting signature you want. If those 52 were in the gradient, that loss gap needs an audit before anyone trusts the curve.
- **The original run is still unrecovered.** ck800 is a one-round 14B artifact. The paper’s model is unnamed in §3.4; 7B is the authors’ later account. MATH-500 stays at 68% → 71% (+3.0 [−3.0, +9.0], McNemar p = 0.418) for the reference checkpoint, so this is not a general ability wipeout. It also says nothing about solution quality beyond exact match.
- **Amendment 15’s verdict string** `inconclusive_length_manipulation_failed` is about the long chain-of-thought coverage gate. Keep it off §3.4. The JSON flag `train_template_gain_gt20: false` on arm S disagrees with the 2048-token point estimate (+25.8 [+15.8, +35.8]). Cite the table. The flag matches the 8192-token gain (+5.8) or a rule that uses the lower bound.

## 4. Publishability

**(a) arXiv technical note: yes, after a rewrite.** Venue strength is a reproduction and correction of one paragraph, with a pre-registered grid, a recovered author checkpoint, and paired intervals. The lead sentence has to be the regime, the primary cell has to be epoch 29 across three prompts, the grid verdict **partial** has to be visible, and 33% has to be stated as incompatible. The 12-05-2026 verdict paragraph cannot ship: it was written before this grid, it says 7B shows no effect in the zero-shot pipeline, and its macros for Amendment 13 are still open.

**(b) Stanford Digital Repository / SearchWorks: yes.** This is the right archive for the preregistrations, the score files, and the corrected note. Deposit the corrected text, not the 12-05-2026 paragraph.

**(c) Workshop: only a reproducibility or evaluation workshop, and only with that same scoping.** Nothing experimental is missing for that. A workshop that wants a new method should not get this.

**(d) Main conference: no.** The missing piece is generality, not Amendment 16. One distill family, one low-rank recipe, one training seed, v4 variations, and a pre-registered all-learning-rate rule whose own summary is partial. A main-conference version would need the loss-threshold contrast as the pre-registered primary, a token-budget-matched base in the main table, v5 as the reported variation set, and at least one of a second training seed or a second model family. That is a different paper.

## 5. Pull request #8

Land the experiment 04 preregistrations and the Amendment 10–15 result files on `main`. I have not seen that pull request’s diff. The reason not to merge it unchanged is the 12-05-2026 verdict section: it would put a false 7B pipeline sentence and unfinished Amendment 13/15 macros on `main`. Update that section in the same merge, or leave it out and point the note at `A13_FINAL_06Dec2026`. Check the diff for credentials and for result files that were still being written. Amendment 15’s verdict field must not be copied onto the §3.4 hypothesis.

**Copy-ready message**

Sanmi, the §3.4 pattern holds in a narrow regime and the published pair does not. On the 7B low-rank run that reached training loss 0.03 (learning rate 1e-3, epoch 29, one seed), the training-template eval goes from 16.4% to 78.4% on the 100 originals (gain +62 points, 95% interval +54 to +70) and from 14.0% to 12.1% on the functional variations (interval on the gain includes 0). The same checkpoint is 50.3% on originals in the zero-shot pipeline and 12.7% under the 4-shot harness. ck800 matches the training-template picture at 76.3% and 10.3%. I still cannot recover the original checkpoint; 33% on variations is outside every variation interval we can score.

[p 10/10] Rewrite the 12-05-2026 verdict around the epoch-29 three-prompt cell and the partial grid verdict before anyone quotes or deposits it.
[p 9/10] Merge the experiment 04 preregistrations and result files onto `main` in that same change, after checking the diff.
[p 8/10] Deposit the corrected note on arXiv and in SearchWorks once that paragraph is gone.
[p 4/10] If a GPU frees, rescore only the epoch-29 checkpoint at 8192 tokens; that can shrink the gain and is not required for the verdict.
[p 3/10] State in one sentence whether the 52-row validation slice was withheld from the gradient.
[p 2/10] Skip Amendment 16, a 14B re-run, and a v5 rescore for this close-out; a second training seed is optional later.

VERDICT: confirmed only at training loss about 0.03 in a matched prompt (primary cell 16.4%→78.4% originals, 14.0%→12.1% variations); published 80/33 pair not confirmed; grid verdict partial.
NEED_MORE_RUNS: no. Optional later, not gating: 8192-token rescore of epoch 29. Amendment 16 is the wrong run.
PUBLISHABLE: arXiv technical note and Stanford SearchWorks after the verdict rewrite; workshop only with that scope; main conference no.

**TLDR-end:** [putnam-axiom: §3.4 contamination close-out] The originals inflate near the published 80% only after loss about 0.03 in a matched prompt, the variations stay near 12% rather than 33%, and no further run is required to say so.
