# How many disputed edits drive the matched gap? • 12-30-2026

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/15_matched65_key_subset_sensitivity_start_30Dec2026/PREREG.md>

**TLDR:** Freeze a secondary sensitivity analysis before computing any new subset, exclusion or resampling result. The published-in-repository Experiment 12 endpoints are already known.

## Scope and predictions

As of 12-30-2026, Experiment 12 reported median original minus variation accuracy of 10.77 percentage points under released keys (K0) and 1.54 under strictly accepted draft edits (strict). This motivated the design. No independent confirmation of mathematical truth is implied.

* Primary question. Does at least half the released median gap disappear even if **any one** strict acceptance is withdrawn? Require a positive K0 median and twice the largest residual signed median among strict and all single withdrawals to be at most K0. Otherwise flag dependence on an individual edit. Half is a prespecified editorial materiality threshold for explaining most of the gap.
* Secondary. Enumerate every subset of the strict edits. Report the smallest number of withdrawals that breaks that criterion, every single withdrawal, all minimum witnesses, and the range by withdrawal count. Also enumerate every combination of convention-dependent edits on top of strict, leaving rejected edits off. Report the range and whether all pass. Each switch applies to a whole key across all models. These counts carry no probability weights.
* Negative control. Remove every pair with **either** draft key changed, regardless of acceptance. Report the K0 median on what remains. If it exceeds half the full K0 median, say the discrepancy extends beyond the flagged pairs. Selection changes the population. This control cannot establish that a key is wrong.
* Grader check. Repeat all point summaries under the archived exact-match score (em), separately from the primary math verification score (mv). Report disagreement. No grader selection or pooled claim.

## Fixed design and computation

Use only the four files in [inputs.sha256](inputs.sha256) from commit 350c446d1e8c05e00cf4b289960a12fefcef2ac0. Experiment 03 supplies the 100 original and first-snapshot variation identifiers. Experiment 11 supplies all 15 archived model variants and thinking efforts verbatim in the A_matched100 panel (15 × 200 slots). Experiment 12 supplies the first reviewer's verdicts for K1 and a cross-check of the mv endpoints. No new human or model data. Prompts, inference, decoding, temperature, token budget, tools and repeats for new calls are inapplicable. No generation, parsing, new annotation or reference change. Use archived binary scores including failures as recorded. Stop on wrong hashes, missing or duplicate slots, inconsistent flags, missing verdicts, other than 65 pairs with both text_same_K1 flags set, or any disagreement with the archived per-model mv K0, strict, lenient and full draft drops at two decimals.

For each pair subtract variation correctness from original correctness. Sum within model and take the median over the 15 fixed models, then divide by pair count and multiply by 100. Compare exact values before rounding. Use K1 only for enabled keys, K0 everywhere else. Strict enables ACCEPT, lenient adds ACCEPT_WITH_CONVENTION_CAVEAT. Full draft enables all changes on retained pairs. A reversion on a variation with a 0 to 1 score change increases that model's signed gap by one pair. Record signed changes per key and model, including zeros.

Quantify uncertainty for mv K0, strict, their difference (K0 minus strict), lenient and the exclusion control with 10,000 paired template bootstrap draws, Python random.Random(20261230), choices with replacement in Experiment 03 order, same indices for all models and policies. Draw the control separately from its retained pairs using the same stream after the main draws. Use linearly interpolated 2.5 and 97.5 percentiles. These intervals describe template variation conditional on this selected panel and fixed verdicts. They exclude grader, reviewer, decoding and model-selection uncertainty. Exact subset ranges are deterministic. No null-hypothesis tests, p-values or multiple-testing adjustment. No adaptive stopping or follow-up additions to this plan.

## International Conference on Machine Learning (ICML) 2027 disclosure

For this archived analysis alone, **no** new observations are collected. The bootstrap estimates uncertainty from existing rows. For a joint paper including the earlier model-generated reviews and prospective evaluations or noise simulations, answer **yes** to the [new-data question](https://blog.icml.cc/2026/12/28/introducing-protections-against-p-hacking-and-llm-based-p-hacking/). Disclose the retrospective selection and earlier results. This dated repository freeze covers only this reanalysis. No anonymous public registration URL is claimed.
