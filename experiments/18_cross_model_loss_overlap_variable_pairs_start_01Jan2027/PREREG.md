# Experiment 18 retrospective preregistration • 01-01-2027

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/18_cross_model_loss_overlap_variable_pairs_start_01Jan2027/PREREG.md>

**TLDR:** Freeze the paired analysis before inspecting slot-level values. This is exploratory reuse of Experiment 16 and its published marginal results are already known.

## Frozen input and unit

Use only the published `experiments/16_heldout_variable_variations_frontier_eval_start_30Dec2026/expt_v1/results/exp16_slot_scores.csv` at `1eed2f10b15b1da2cfbde5d3f1053c9dc7989add` (Git blob `45979edfaa91d8cf22f6b0310868f8d62c7a9a23`). Use the released-key math verification (`orig_mv`, `var_mv`) and exact match (`orig_em`, `var_em`) columns separately. Use the pair identifier only to match rows. The roster is `claude-opus-5-5` and `gpt-6-astra`, each at high thinking effort. Require one complete row per model for each of 24 shared pairs, 48 model-pair rows total and 96 original/variation score slots per column. Reject missing, duplicate, extra or malformed slots without estimating from partial data. Report aggregates only.

## Estimands

- For each model and score, count both wrong (00), recovery (01), loss (10) and both correct (11), ordered original then variation. Each marginal transition table has 24 pairs. The joint 4×4 transition table has the same 24 pairs, with Opus rows and Astra columns.
- For losses and recoveries separately, report each model's count, intersection, union and Jaccard overlap (intersection divided by union). Report both-model, either-model and one-model-only occurrences and the two opposite-direction cells. A zero union makes overlap undefined.
- Define the drop on each pair as original score minus variation score. Average over all 24 pairs for each model, and average Opus drop minus Astra drop over the same 24 pairs for the between-model contrast. Show the counts at every possible contrast value from −2 to +2. Ties stay in the mean denominator.
- Remove each matched pair from both models and both sides together. Show the min–max over the 24 deletions for model drops, the between-model contrast, shared and union counts, and Jaccard overlap for each event. For Jaccard, show ranges over defined deletions and report the number with an undefined denominator.

## Uncertainty and decision rule

Report raw two-sided exact paired tests. Within each model, sign flips on the nonzero drops give the exact McNemar test. For the model contrast, swap the two model drops independently within pairs under a sharp exchangeability null. Retain the magnitudes of the nonzero differences and sum the exact sign assignments as or more extreme in absolute sum than observed. An all-zero vector yields p = 1.

Report equal-tailed 95% Clopper–Pearson intervals for the share of nonzero changes pointing in the positive direction within each model (loss) and for the share pointing toward a larger Opus drop in the contrast. Those intervals are conditional direction intervals under independent, common-probability Bernoulli signs. If all changes are zero, that share and interval are undefined. They do not estimate uncertainty for the mean drop or overlap. The exact tests require joint sign symmetry under the null, including independent flips conditional on magnitudes. The selected public panel and one archived run per slot do not establish those assumptions for a wider population. The drop comparison also inherits model-specific run conditions. No overlap null model is asserted because pair difficulty and eligibility for a loss or recovery can be shared. Leave-one-pair-out ranges describe panel influence.

The scientific outcome remains the corrected Experiment 16 verdict `MIXED_OR_UNDERPOWERED`. Compare overlap descriptively without a cutoff. The model-contrast and within-model p-values here are exploratory and unadjusted. Experiment 16's original Holm decision governs its claims. Independent verification of proposed keys remains gated. Neither alternate-key outcomes nor new data enter this analysis.
