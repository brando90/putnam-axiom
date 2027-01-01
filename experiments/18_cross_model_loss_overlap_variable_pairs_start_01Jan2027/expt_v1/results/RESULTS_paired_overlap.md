# Experiment 18 · Paired overlap on released scores • 01-01-2027

**TLDR:** Aggregate reconstruction of the two released score columns on the same Experiment 16 pairs. The corrected verdict remains `MIXED_OR_UNDERPOWERED`.

Score source at `1eed2f10b15b1da2cfbde5d3f1053c9dc7989add`. [Published score file](https://github.com/brando90/putnam-axiom/blob/1eed2f10b15b1da2cfbde5d3f1053c9dc7989add/experiments/16_heldout_variable_variations_frontier_eval_start_30Dec2026/expt_v1/results/exp16_slot_scores.csv).

Coverage is 24 shared pairs, 48 model-pair rows and 96/96 score slots per column. Each sensitivity range removes one whole pair at a time.

The columns differ on 8/96 score slots, 0/48 model-pair loss indicators and 0/48 model-pair recovery indicators.

## Math verification

24 matched pairs. Thinking effort for both source models is high.

| Model | Thinking effort | Both wrong (00) | Recovery (01) | Loss (10) | Both correct (11) | Original correct | Variation correct |
|---|---|---:|---:|---:|---:|---:|---:|
| claude-opus-5-5 | high | 1 | 0 | 4 | 19 | 23/24 | 19/24 |
| gpt-6-astra | high | 3 | 0 | 3 | 18 | 21/24 | 18/24 |

Each cell in the joint table counts pairs. Opus is on rows and Astra is on columns.

| Opus \ Astra | 00 | 01 | 10 | 11 |
|---|---:|---:|---:|---:|
| 00 | 1 | 0 | 0 | 0 |
| 01 | 0 | 0 | 0 | 0 |
| 10 | 1 | 0 | 3 | 0 |
| 11 | 1 | 0 | 0 | 18 |

| Event | Opus only | Astra only | Both | Either | Jaccard overlap |
|---|---:|---:|---:|---:|---|
| Loss | 1 | 0 | 3 | 4 | 3/4 (75.00%) |
| Recovery | 0 | 0 | 0 | 0 | undefined (empty union) |

Opus loss with Astra recovery occurred on 0/24 pairs. Opus recovery with Astra loss occurred on 0/24.

| Event | Shared count range | Union count range | Jaccard range | Undefined deletions |
|---|---:|---:|---|---:|
| Loss | 2 to 3 | 3 to 4 | 66.67% to 100.00% | 0 |
| Recovery | 0 to 0 | 0 to 0 | undefined | 24 |

| Paired change | Mean drop (points) | Leave-one-pair-out range (points) | Exact two-sided p | Positive among nonzero [95% interval] |
|---|---:|---|---:|---|
| claude-opus-5-5 | +16.67 | +13.04 to +17.39 | 0.125 | 4/4 [39.76%, 100.00%] |
| gpt-6-astra | +12.50 | +8.70 to +13.04 | 0.25 | 3/3 [29.24%, 100.00%] |
| Opus minus Astra | +4.17 | +0.00 to +4.35 | 1 | 1/1 [2.50%, 100.00%] |

The contrast on each pair is the Opus drop minus the Astra drop.

| Pair contrast | −2 | −1 | 0 | +1 | +2 |
|---|---:|---:|---:|---:|---:|
| Pairs | 0 | 0 | 23 | 1 | 0 |

## Exact match

24 matched pairs. Thinking effort for both source models is high.

| Model | Thinking effort | Both wrong (00) | Recovery (01) | Loss (10) | Both correct (11) | Original correct | Variation correct |
|---|---|---:|---:|---:|---:|---:|---:|
| claude-opus-5-5 | high | 1 | 0 | 4 | 19 | 23/24 | 19/24 |
| gpt-6-astra | high | 3 | 0 | 3 | 18 | 21/24 | 18/24 |

Each cell in the joint table counts pairs. Opus is on rows and Astra is on columns.

| Opus \ Astra | 00 | 01 | 10 | 11 |
|---|---:|---:|---:|---:|
| 00 | 1 | 0 | 0 | 0 |
| 01 | 0 | 0 | 0 | 0 |
| 10 | 1 | 0 | 3 | 0 |
| 11 | 1 | 0 | 0 | 18 |

| Event | Opus only | Astra only | Both | Either | Jaccard overlap |
|---|---:|---:|---:|---:|---|
| Loss | 1 | 0 | 3 | 4 | 3/4 (75.00%) |
| Recovery | 0 | 0 | 0 | 0 | undefined (empty union) |

Opus loss with Astra recovery occurred on 0/24 pairs. Opus recovery with Astra loss occurred on 0/24.

| Event | Shared count range | Union count range | Jaccard range | Undefined deletions |
|---|---:|---:|---|---:|
| Loss | 2 to 3 | 3 to 4 | 66.67% to 100.00% | 0 |
| Recovery | 0 to 0 | 0 to 0 | undefined | 24 |

| Paired change | Mean drop (points) | Leave-one-pair-out range (points) | Exact two-sided p | Positive among nonzero [95% interval] |
|---|---:|---|---:|---|
| claude-opus-5-5 | +16.67 | +13.04 to +17.39 | 0.125 | 4/4 [39.76%, 100.00%] |
| gpt-6-astra | +12.50 | +8.70 to +13.04 | 0.25 | 3/3 [29.24%, 100.00%] |
| Opus minus Astra | +4.17 | +0.00 to +4.35 | 1 | 1/1 [2.50%, 100.00%] |

The contrast on each pair is the Opus drop minus the Astra drop.

| Pair contrast | −2 | −1 | 0 | +1 | +2 |
|---|---:|---:|---:|---:|---:|
| Pairs | 0 | 0 | 23 | 1 | 0 |

## Interpretation and assumptions

Drops are original minus variation scores. Positive contrasts indicate a larger Opus drop. Jaccard overlap divides the shared count by the union. An empty union has no overlap fraction.

Exact p-values are exploratory and unadjusted. Within-model tests flip the signs of the nonzero drops (exact McNemar). The between-model test flips the signs of the nonzero Opus-minus-Astra contrasts, keeping their magnitudes. These reference distributions assume joint sign symmetry with independent flips under the relevant null.

The 95% Clopper–Pearson intervals describe the conditional direction share among nonzero changes, under independent signs with a common direction probability. Leave-one-pair-out ranges describe influence on this panel. Overlap and mean drops are fixed-panel descriptions.

The selected public panel and one archived attempt per slot give limited evidence about new problems, unseen parameters, repeated attempts or other model configurations. The Opus instruction-context deviation reported in Experiment 16 is inherited on both sides. The relative contribution of benchmark items, scoring and solver behavior remains unmeasured. Experiment 16's Holm-adjusted decision governs its scientific conclusion. Independent Seat B verification of the proposed answer-key edits remains pending in the source receipt.

[Preregistration](../../PREREG.md) · [Findings and reproduction](../../results.md)
