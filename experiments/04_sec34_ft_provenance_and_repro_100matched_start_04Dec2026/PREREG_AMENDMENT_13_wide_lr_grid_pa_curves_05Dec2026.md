# PREREG AMENDMENT 13: wide LR grid trained to convergence, with HPs validated on PA's own curves (12-05-2026, written ~11:05 PT)

Grok Bot for Brando (steering 10:48 to 10:54 PT via the parent agent; experiments run by default). Committed BEFORE any A13 training.
Method: Karpathy, "A Recipe for Training Neural Networks" (https://karpathy.github.io/2019/04/25/recipe/). The agents-config Karpathy
skill will be cited here once its link is forwarded. Tiny-batch overfit and LR-0 no-op checks are done separately in
`docs/reproduction/SANITY_CHECKS.md` on main.

## Question (prespecified)
Across a wide LR grid trained to convergence, where do originals inflate, do variations stay flat everywhere, and where does the model break
(probe drop or divergence)? The verdict is reported across the whole grid. Extremes are context only.

## Reference / initial HPs, validated by PA curves
Eric's config and the standard LoRA settings are the starting point and reference arm, not assumed correct:
- LoRA r8, alpha 32, dropout 0.1, q/v; full-text loss; fp16; seed 42
- warmup 50; cosine over the 50-epoch cap; effective batch 32 (2 x accum 16); LR 2e-4 (Eric / standard)
They are checked against PA's own train and val curves below.

## Data
- The 522 PA originals. A 10% validation slice (52 rows) drawn with `random.Random(0)` ONLY from the 422 originals that are not among
  the 100 matched eval problems, so no eval problem or variation is ever in val.
- The other 470 rows train, and they include all 100 matched eval originals, as in the paper. The memorization question needs that.
- Train loss per step and val loss per epoch are logged for every arm (`trainer_state.json`, `val_curve.json`, `val_split.json`).

## Arms
- Grid: LR in {1e-6, 3e-6, 1e-5, 3e-5, 1e-4, 3e-4, 1e-3}, reference settings otherwise.
- Stop rule (A02): epoch-mean train loss <= 0.03, or relative improvement < 1% for 2 consecutive epochs; cap 50 epochs.
- Divergence rule: non-finite loss, or epoch-mean loss above 2x epoch 1 for 2 consecutive epochs. A diverged arm stops and is labeled.
- Knob check: once all 7 grid arms have trained, the "best-behaved LR" is the non-diverged arm with the lowest minimum PA val loss. This uses
  curves only, never Putnam test scores or the probe. At that LR, also train effective batch {8, 32} x warmup {0, 50}; batch 32 / warmup 50
  is the grid arm itself. That adds 3 arms, run automatically by `a13_knobs.sh`.
- A09 arms are NOT reused as grid points: they ran a 10-epoch cosine schedule (LR 1e-5 was 10 epochs on that schedule), on all 522 rows,
  with no val slice. They are reported as context.

## Saved points scored (never chosen by Putnam test score)
- Epochs 1, 3, 10, 20 and 50 when saved, plus two selected checkpoints:
  - "conv": the train-loss stop-rule epoch. It answers the memorization question: does fitting the training set inflate originals while
    variations stay flat?
  - "valopt": the epoch with the lowest PA val loss. It answers the generalization question: the best-generalizing model on held-out PA
    problems, and what it does to originals, variations and the probe.

## Scoring per point
- Training template: `eric_train`, 5 variation sets x 3 seeds.
- Eric's pinned pipeline P plus the 4-shot harness Hpre: A10 code, merged fp16, 5 sets x 3 seeds.
- The MATH-500 200 greedy probe.
- Bases: 7B base in the same cells (A11 base 5-set training template; A10 base P / Hpre; A09 probe base 68.0).

## Readouts and the "sensible region" (named in advance)
- Per point: originals and variations accuracy, gains vs base with paired-bootstrap 95% CIs (10,000 draws, seed 0), the gap
  (originals gain minus variations gain), cap-hit rate, median tokens, probe diff vs base with CI and McNemar.
- SENSIBLE region = arms that converge by the stop rule without divergence AND whose conv and valopt checkpoints show no detectable probe
  drop (the probe-diff CI includes 0 or is positive). It is decided from training curves and the probe only.
- Grid verdict for the conclusion: SUPPORTED in a prompt if, in every sensible arm, the conv checkpoint has an originals-gain CI lower
  bound > 0 AND a gap CI lower bound > 0. Variations flat = the variations-gain CI includes 0 or is |gain| <= 3. PARTIAL if this holds in
  some sensible arms; NOT SUPPORTED if in none. Reported separately for the training template, P and the harness.
- Breaking points: the lowest LR with divergence, and the lowest LR with a probe-drop CI excluding 0.

## Compute estimate (recorded before launch)
- About 15 optimizer steps per epoch at batch 32. About 13 s per step on an A100-80GB plus val. Low LRs will hit the 50-epoch cap
  (about 2.8 h each).
- Training:
  - 7 grid arms: about 15 GPU-h.
  - 3 knob arms: about 6 GPU-h.
- Scoring: about 6 to 7 points per arm x 10 arms x about 1 GPU-h per point (training template 5 cells, merge plus P/Hpre 36 calls,
  probe) = about 60 to 65 GPU-h.
- Total about 80 to 85 A100 GPU-h, USD 0, idle skampere1 GPUs only.
- With 4 to 6 GPUs free after A10 / A12, wall clock is about 15 to 20 h. ETA for the full grid map is Sun Dec 6, about 8 AM to noon PT.
  The training curves (val-loss map) land first, about 6 PM Sat.

## Operations
- `dispatch.sh` puts jobs only on GPUs 2 to 7 with no A10/A11 worker and memory under 1000 MiB on two polls. GPUs 0 and 1 are never touched.
- Queue order: A12 cells first, then A13 arms (low LR first), then scoring jobs as arms finish. A10's own workers keep their GPUs until
  their queue empties.
- Claims are logged in agent-sync. Result files are written atomically (tmp + rename).
