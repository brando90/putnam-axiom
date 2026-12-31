# Held-out variable variations, frontier evaluation • 12-30-2026

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/16_heldout_variable_variations_frontier_eval_start_30Dec2026/README.md>

**TLDR:** After the Fable review remained credit-gated, this experiment tests whether two current frontier models still drop on 24 held-out released variable variations that Experiment 13 did not cover.

## Hypothesis

Current frontier models show a positive original-minus-variation gap on held-out variable variations. A null near-ceiling result on Experiment 13's constant panel would then fail to generalize.

## Decision criterion

See [PREREG.md](PREREG.md). Primary verdict is `HELDOUT_GAP_CONFIRMED`, `NULL_OR_SATURATED_HELDOUT`, or `MIXED_OR_UNDERPOWERED`.

## Dependencies

Released originals and Variations v4, Experiment 02 few-shot prompt, production `mv_v2` grader. `data/` and `src/` stay read-only. Rule 43 Seat B remains pending.

## Method

Hash-frozen 24-pair panel, two solvers (`claude-opus-5-5` high, `gpt-6-astra` high), 96 declared slots, McNemar plus Holm.

## Status

`PREREGISTERED` as of 12-30-2026. Thinking effort: solvers `high`; panel construction `n/a (code)`.
