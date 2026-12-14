# A11 two-round 7B rebuild, final

Written 2026-12-05, 2:50 PM PT, from files already on disk, after A11T-base7B-v5 landed. No new GPU runs for this analysis.

## Terms

- A11 is a two-round rebuild of the 7B LoRA (full-text loss, same recipe as 7B L) on all 522 originals, training seed 42. Round 1 is commit 41ab6b4; round 2 is commit 0a376c1. The base is `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B`.
- Originals: the 100 matched evaluation originals. Those 100 items are inside the 522-item training set on purpose (the treatment).
- Variations, all items: the preregistered reading, pooling variation sets 1 through 5 for P, Hpre, Hpost, and the training-template arm.
- Variations, leak-excluded: the same, after dropping the three published items that are byte-identical to their own original (D3 disclosure).
- Each gain cell is written `base percent → fine-tuned percent (Δ points [95% CI low, 95% CI high])`.
- For P, Hpre, and Hpost the CI is a problem-slot paired bootstrap (resample the 100 problems, 10,000 draws, seed 0) on 3 eval seeds, as preregistered for the A10 pipeline.
- For the training template the CI is a two-level paired bootstrap (resample problems and eval seeds, 10,000 draws, seed 0) on 5 per-request seeds (AMENDMENT 14).
- The inflation gap is originals gain minus variations gain. A positive gap means originals improved more than variations.
- C1 (reproduced the published 80 percent originals and 33 percent variations pattern): REPRODUCED if originals are at least 60 percent and variations are at least 25 percent; MEMORIZATION ONLY if originals are at least 60 percent and variations are below 25 percent; otherwise NOT REPRODUCED.
- C2 (inflation supported): SUPPORTED if the originals-gain CI lower bound is above 0 and the gap CI lower bound is above 0; PARTIAL if only the originals-gain lower bound is above 0; otherwise NOT SUPPORTED. Reported separately for all-items variations and for leak-excluded variations.
- C3 is round 2 minus round 1, paired the same way. The interval including 0 means the two rounds agree within noise.
- Hpre and Hpost used the same sampler; A10 R4 found their outputs identical on the earlier cells. They are still reported separately as preregistered.

## What A11 is, and how it differs from 7B L

A11 is the closest rebuild of the two historical training scripts, not a rerun of the stop-rule 7B L job (`runs/train_LC`). Round 1 follows `contamination_ft.py` at commit 41ab6b4: 10 epochs, effective batch 8, 650 steps, linear decay from 2e-4, finished at epoch 9.86 with last logged loss 0.5585 and mean train loss 0.661 (36 minutes). Round 2 follows the ADDITIONAL_TUNING script at commit 0a376c1: 10 epochs, 160 steps, cosine with restarts, warmup 50, finished at epoch 9.43 with last logged loss 0.4525 and mean train loss 0.505 (35 minutes). Both used training seed 42 and all 522 originals. By contrast, 7B L used the same LoRA shape and 522 originals but ran under the train-loss stop rule to epoch 49 (step 3250), where the epoch-mean loss was 0.035. A11 never reached that fit. The published 80 percent and 33 percent numbers, and the large training-template inflation of 7B L, should not be expected from a 10-epoch historical-script run that stops at a loss near 0.5.

## Originals

| comparison | Eric's 0-shot P (3 seeds, 100 problems) | 4-shot harness Hpre (3 seeds, 100 problems) | 4-shot harness Hpost (3 seeds, 100 problems) | training template (5 seeds, 100 problems, set 1 for the originals) |
|---|---|---|---|---|
| A11 round 1 versus base 7B | 14.7% → 16.0% (Δ +1.3 pts [-3.7, +6.3]) | 17.7% → 11.3% (Δ -6.3 pts [-11.7, -1.3]) | 17.7% → 11.3% (Δ -6.3 pts [-11.3, -1.3]) | 16.4% → 14.6% (Δ -1.8 pts [-8.2, +4.4]) |
| A11 round 2 versus base 7B | 14.7% → 13.7% (Δ -1.0 pts [-6.7, +4.7]) | 17.7% → 12.0% (Δ -5.7 pts [-11.0, -0.7]) | 17.7% → 12.0% (Δ -5.7 pts [-11.0, -0.3]) | 16.4% → 14.6% (Δ -1.8 pts [-8.6, +4.8]) |
| A11 round 2 versus round 1 (C3) | 16.0% → 13.7% (Δ -2.3 pts [-6.7, +2.0]) | 11.3% → 12.0% (Δ +0.7 pts [-3.0, +4.3]) | 11.3% → 12.0% (Δ +0.7 pts [-3.0, +4.3]) | 14.6% → 14.6% (Δ +0.0 pts [-5.6, +5.6]) |

## Variations, all items

| comparison | Eric's 0-shot P (3 seeds, 5 sets averaged per problem) | 4-shot harness Hpre (3 seeds, 5 sets) | 4-shot harness Hpost (3 seeds, set 1) | training template (5 seeds, 5 sets averaged per problem) |
|---|---|---|---|---|
| A11 round 1 versus base 7B | 13.3% → 12.1% (Δ -1.3 pts [-5.3, +2.8]) | 16.5% → 8.5% (Δ -8.0 pts [-11.6, -4.6]) | 15.7% → 7.0% (Δ -8.7 pts [-13.7, -4.0]) | 14.0% → 11.7% (Δ -2.3 pts [-6.3, +1.5]) |
| A11 round 2 versus base 7B | 13.3% → 11.9% (Δ -1.4 pts [-5.4, +2.5]) | 16.5% → 9.1% (Δ -7.4 pts [-11.3, -3.7]) | 15.7% → 7.0% (Δ -8.7 pts [-14.0, -3.7]) | 14.0% → 9.8% (Δ -4.2 pts [-8.0, -0.6]) |
| A11 round 2 versus round 1 (C3) | 12.1% → 11.9% (Δ -0.1 pts [-2.0, +1.5]) | 8.5% → 9.1% (Δ +0.6 pts [-1.3, +2.5]) | 7.0% → 7.0% (Δ +0.0 pts [-3.0, +3.3]) | 11.7% → 9.8% (Δ -1.8 pts [-4.2, +0.5]) |

P and Hpre pool five variation sets per problem. Hpost in the A10 pipeline scored variation set 1 only (the post-fix task filter). The training-template arm pools sets 1 through 5. n_V = 100 problems in every column.

## Variations, leak-excluded

| comparison | Eric's 0-shot P (3 seeds, 5 sets averaged per problem) | 4-shot harness Hpre (3 seeds, 5 sets) | 4-shot harness Hpost (3 seeds, set 1) | training template (5 seeds, 5 sets averaged per problem) |
|---|---|---|---|---|
| A11 round 1 versus base 7B | 13.3% → 12.1% (Δ -1.2 pts [-5.4, +2.7]) | 16.5% → 8.5% (Δ -8.0 pts [-11.7, -4.6]) | 15.8% → 7.1% (Δ -8.8 pts [-13.8, -4.0]) | 14.0% → 11.7% (Δ -2.3 pts [-6.3, +1.6]) |
| A11 round 2 versus base 7B | 13.3% → 11.9% (Δ -1.4 pts [-5.4, +2.5]) | 16.5% → 9.1% (Δ -7.4 pts [-11.4, -3.7]) | 15.8% → 7.1% (Δ -8.8 pts [-14.1, -3.7]) | 14.0% → 9.8% (Δ -4.2 pts [-7.9, -0.5]) |
| A11 round 2 versus round 1 (C3) | 12.1% → 11.9% (Δ -0.2 pts [-2.0, +1.5]) | 8.5% → 9.1% (Δ +0.6 pts [-1.3, +2.6]) | 7.1% → 7.1% (Δ +0.0 pts [-3.0, +3.4]) | 11.7% → 9.8% (Δ -1.9 pts [-4.2, +0.3]) |

## C1, C2, and the inflation gap

| format | model | C1 | C2, variations all items | C2, variations leak-excluded | inflation gap, all items (points [95% CI]) | inflation gap, leak-excluded (points [95% CI]) | share that hit the 2048-token cap (percent) |
|---|---|---|---|---|---|---|---|
| Eric's 0-shot P pipeline | A11 round 1 | NOT REPRODUCED | NOT SUPPORTED | NOT SUPPORTED | +2.6 [-3.8, +8.9] | +2.6 [-4.0, +9.1] | 6 |
| Eric's 0-shot P pipeline | A11 round 2 | NOT REPRODUCED | NOT SUPPORTED | NOT SUPPORTED | +0.4 [-6.3, +7.5] | +0.4 [-6.4, +7.3] | 5 |
| Eric's 0-shot P pipeline | base 7B | | | | | | 74 |
| 4-shot harness Hpre (pre-fix task code) | A11 round 1 | NOT REPRODUCED | NOT SUPPORTED | NOT SUPPORTED | +1.7 [-4.5, +7.8] | +1.7 [-4.5, +7.9] | 1 |
| 4-shot harness Hpre (pre-fix task code) | A11 round 2 | NOT REPRODUCED | NOT SUPPORTED | NOT SUPPORTED | +1.7 [-4.9, +8.3] | +1.7 [-4.7, +8.1] | 1 |
| 4-shot harness Hpre (pre-fix task code) | base 7B | | | | | | 50 |
| 4-shot harness Hpost (post-fix task code) | A11 round 1 | NOT REPRODUCED | NOT SUPPORTED | NOT SUPPORTED | +2.3 [-4.7, +9.3] | +2.4 [-4.6, +9.8] | 2 |
| 4-shot harness Hpost (post-fix task code) | A11 round 2 | NOT REPRODUCED | NOT SUPPORTED | NOT SUPPORTED | +3.0 [-4.3, +10.3] | +3.1 [-4.0, +10.5] | 1 |
| 4-shot harness Hpost (post-fix task code) | base 7B | | | | | | 50 |
| training template | A11 round 1 | NOT REPRODUCED | NOT SUPPORTED | NOT SUPPORTED | +0.5 [-9.6, +10.6] (conservative interval) | +0.5 [-9.6, +10.8] (conservative interval) | |
| training template | A11 round 2 | NOT REPRODUCED | NOT SUPPORTED | NOT SUPPORTED | +2.4 [-8.0, +12.8] (conservative interval) | +2.4 [-8.0, +12.9] (conservative interval) | |

## Reading

The closest rebuild of the historical 10-epoch scripts does not reproduce the published 80 percent originals and 33 percent variations result in any prompt, and it does not reproduce the large training-template inflation later seen in the stop-rule 7B L run.

On the training template, A11 is statistically indistinguishable from base 7B on originals, or slightly worse: 16.4 percent to 14.6 percent in both rounds (round 1 Δ -1.8 pts, interval about -8 to +5; round 2 is the same point estimate). Variations, all items, go from 14.0 percent to 11.7 percent in round 1 (Δ -2.3 pts, interval includes 0) and to 9.8 percent in round 2 (Δ -4.2 pts [-8.0, -0.6]). C1 is NOT REPRODUCED and C2 is NOT SUPPORTED for both rounds. This is not a failed job: both rounds completed their preregistered 10 epochs. They simply never fitted the training set (final losses 0.56 and 0.45, versus 0.035 for 7B L at epoch 49). The 7B training-template inflation is therefore a property of the longer stop-rule run, not of the 10-epoch historical scripts themselves.

In Eric's 0-shot P pipeline, neither round reliably beats base 7B on originals or on variations (every interval includes 0). In the 4-shot harness (Hpre and Hpost), both rounds are lower than base 7B on originals and on variations. For Hpost, originals go from 17.7 percent to 11.3 percent in round 1 (Δ -6.3 pts [-11.3, -1.3]) and to 12.0 percent in round 2 (Δ -5.7 pts [-11.0, -0.3]); variations, all items, go from 15.7 percent to 7.0 percent in both rounds (Δ -8.7 pts). That is consistent with the Hpost diagnosis: fine-tuning shortened the reasoning and hurt accuracy on Putnam problems under the 4-shot prompt. Frame that as a format-sensitive Putnam result, not as general reasoning destruction. A15 (CoT-preserving fine-tune) is the preregistered causal test of whether a long-output policy would still show the memorized answers under the 4-shot prompt.

C3: round 2 agrees with round 1 within noise on every format (every interval includes 0). The two historical scripts, despite different batch sizes and schedules, land in the same place.

## TL;DR

The two-round 7B rebuild of the historical 10-epoch scripts does not reproduce 80 percent on originals or 33 percent on variations in any prompt, and it does not inflate on the training template (16.4 percent to 14.6 percent, intervals include 0). Those scripts finished at losses near 0.5 after 10 epochs; they never fitted the data the way the stop-rule 7B L run did at epoch 49 (loss 0.035). Eric's P pipeline shows no reliable 7B gain. The 4-shot harness lowers the fine-tuned model on originals and on variations, which supports the narrower claim that fine-tuning shortened the reasoning and hurt accuracy on Putnam problems, not a claim of general reasoning destruction; A15 is the causal test of that claim. Round 2 matches round 1.

## File sources

- A11 P, Hpre, Hpost: `expt_v1/results/a11/A11-{r1,r2}__{P,Hpre,Hpost}.jsonl.gz`
- Base 7B P (clean rescore), Hpre, Hpost: `expt_v1/results/a10/{base7B-rs__P,base7B__Hpre,base7B__Hpost}.jsonl.gz`
- Training template: `expt_v1/results/snap_eval_04Dec2026/A11T-{base7B,r1,r2}-v{1-5}_seed{0-4}.jsonl`
- Script: `expt_v1/scripts/a11_final_tables.py`. Companion numeric dump from `a11_analyze.py` is in `expt_v1/results/A11_analysis.md`.
