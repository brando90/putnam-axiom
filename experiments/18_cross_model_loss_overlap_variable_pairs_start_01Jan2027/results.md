# Experiment 18 results · Cross-model loss overlap • 01-01-2027

**Status:** Offline reconstruction verified. Corrected scientific verdict remains `MIXED_OR_UNDERPOWERED`.

**Last updated:** 01-01-2027 14:22 CST.

**Thinking effort:** `claude-opus-5-5` high and `gpt-6-astra` high in the archived scores. Inapplicable to this arithmetic.

## Scientific outcome

On the same 24 original–variation pairs, both released scoring columns give the same loss and recovery sets. Astra lost on 3 pairs, all shared with Opus. Opus lost on 4 pairs in total. The shared fraction was 3 of the 4 pairs with a loss (75%), with a leave-one-pair-out range of 66.67–100%. Both models recorded zero recoveries, so the recovery overlap has an empty denominator. Across both models and sides, the scoring columns differ on 8 of 96 individual slots.

Opus dropped 16.67 percentage points and Astra dropped 12.50. Their paired drop difference was 4.17 points. The per-pair changes tied on 23 of 24 pairs. Removing the sole pair where the changes differed takes the contrast to zero. The leave-one-pair-out range is 0.00–4.35 points and the two-sided exact sign-flip p-value is 1.00 under its exchangeability assumptions. The within-model exact p-values are 0.125 and 0.25, respectively. The conditional direction intervals and all transition counts are in the [generated report](expt_v1/results/RESULTS_paired_overlap.md).

This retrospective covers 96/96 original/variation score slots per column on the frozen public panel. It measures shared **score** losses. Consistency across attempts, generalization beyond these selected pairs, and the cause of the shared losses remain unmeasured. Experiment 16's Holm-adjusted decision still governs. Seat B verification of proposed answer-key edits remains pending in the source receipt. The released columns suffice for this offline analysis.

## Implementation checks and reproduction

The [preregistration](PREREG.md) was committed as `9c2c4a5` before the slot-level analysis. The offline script reads one published score table from the pinned Git commit and writes aggregate Markdown to standard output. It requires Python 3.10+ and a local Git object database with the pinned source commit and score blob. It works in a sparse checkout without materializing the Experiment 16 score file.

From the repository root:

```bash
exp=experiments/18_cross_model_loss_overlap_variable_pairs_start_01Jan2027
python3 -B -m unittest discover -s "$exp/expt_v1/scripts" -p 'test_*.py'
python3 -B "$exp/expt_v1/scripts/analyze.py" --check
```

The 21 synthetic tests passed, including checks of exact sign-flip counts against 625 short vectors by direct enumeration. The separate pinned-source reproduction check matched the deposited report byte-for-byte.

**TLDR-end:** [putnam-axiom: Wave 6] Three losses were shared, one was Opus-only and there were no recoveries. One pair explains the 4.17-point difference in drops. The verdict remains inconclusive.
