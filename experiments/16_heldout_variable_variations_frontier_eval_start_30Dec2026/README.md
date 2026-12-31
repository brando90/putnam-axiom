# Held-out variable variations, frontier evaluation • 12-30-2026

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/16_heldout_variable_variations_frontier_eval_start_30Dec2026/README.md>

**TLDR:** After the Fable review remained credit-gated, two current frontier models scored 96/96 held-out variable-variation slots. Released-key drops were 16.67 and 12.50 points, Holm-unconfirmed. Three first-reviewer keys cut the Opus drop in half and the Astra drop by about two-thirds.

## Hypothesis

Current frontier models show a positive original-minus-variation gap on held-out variable variations. A null near-ceiling result on Experiment 13's constant panel would then fail to generalize.

## Decision criterion

See [PREREG.md](PREREG.md). Observed verdict: `MIXED_OR_UNDERPOWERED`.

## Dependencies

Released originals and Variations v4, Experiment 02 few-shot prompt, production `mv_v2` grader. `data/` and `src/` stayed read-only. Rule 43 Seat B remains pending.

## Method

Hash-frozen 24-pair panel, two solvers (`claude-opus-5-5` high, `gpt-6-astra` high), 96 declared slots, McNemar plus Holm.

## Status

`COMPLETE` as of 12-31-2026. Thinking effort: solvers `high`; scoring `n/a (code)`. [Results](results.md).
