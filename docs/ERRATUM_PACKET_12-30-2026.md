# Putnam-AXIOM correction and dataset advisory • 12-30-2026

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/docs/ERRATUM_PACKET_12-30-2026.md>

**TLDR:** Correct the published arithmetic. Describe how much the later replay depends on proposed edits. Withhold replacement keys and any claim that the reasoning gap has disappeared.

As of 12-30-2026 this is a draft for coauthor review. No external submission, dataset revision or deployment has been made. This text supersedes the interpretation of key sensitivity in the [12-29-2026 draft](ERRATUM_AND_HF_DATASET_ADVISORY_DRAFT_12-29-2026.md).

[One-page evidence sheet](../paper_latex_and_notes/mega_tech_report/erratum_evidence.pdf) · [Full technical report](../paper_latex_and_notes/mega_tech_report/mega_tech_report.pdf) · [Published Table 2](https://raw.githubusercontent.com/mlresearch/v267/main/assets/gulati25a/gulati25a.pdf)

## 1. Proposed paper correction

In [Putnam-AXIOM](https://proceedings.mlr.press/v267/gulati25a.html), the paired Table 2 counts for o1-preview are 51 correct originals and 43 correct variations out of 100 each. The absolute difference is eight percentage points. Relative to the original accuracy this is 8/51, or 15.7%. The separate Figure 3 inputs give 50.61% and 43.20%. Their difference is 7.41 points. We lack the historical per-item outputs needed to reconstruct discordant pairs or a paired significance test. The [abstract correction record](../paper_latex_and_notes/abstract_correction_12-07-2026.md) documents the earlier submission. The later replays do not replace the published scores.

For Section 3.4, we could not reproduce the exact 80% and 33% endpoints. In a [seven-billion-parameter reconstruction](../experiments/06_sec34_final_verdict_13Dec2026/README.md), original accuracy rose from 16.4% to 78.4% with the training prompt across 100 families and five seeds. The increase was 62.0 points (95% interval 54.0 to 69.8). The four-example prompt yielded a change of −5.0 points (−12.3 to 3.0). The result depends on the tested training and prompting conditions.

## 2. Proposed dataset advisory

The released version 4 set contains 500 variations of 100 templates. The [near-copy check](reproduction/VARIATION_LEAKAGE_AUDIT.md) flags 198 rows, including three exact copies. Flag categories overlap. Report the template, snapshot, grader version and filter used. A grader that parses its stored reference can still accept an incorrect answer. [Experiment 13](../experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/results.md) documents a small-number comparison failure on `1985_B5` and a logarithm convention problem on `2014_B2`.

On a later archive of 15 model configurations, we held responses fixed and compared 65 first-snapshot pairs whose texts were unchanged between versions. Six draft variation-key edits accepted without caveat by the first reviewer reduced the median original-minus-variation gap from 10.77 to 1.54 percentage points. The reduction was 9.23 points (paired template bootstrap 95% interval 3.08 to 16.92). Retaining any four of those six edits removed at least half of the observed gap. Retaining three never did. With convention-dependent edits off, reversing any one of the six left 3.08 points, above the earlier two-point criterion. These are sensitivity results on selected problems. They do not establish a corrected score, the absence of memorization or equivalence on new templates.

The selected version 5 candidate is unreleased. On its 23 templates, each of three models scored 22/23 on both sides with math verification, and 23/23 with normalized exact matching. Only 22 templates used strictly unseen parameter settings. The absence of discordance near ceiling gives little information about harder problems.

A later held-out test used 24 public snapshot-1 variable variations. `claude-opus-5-5` (high) scored 23/24 originals and 19/24 variations under released keys, a drop of 16.67 points [4.17, 33.33]. `gpt-6-astra` (high) scored 21/24 and 18/24, a drop of 12.50 points [0.00, 25.00]. Holm-adjusted McNemar p-values were 0.25 and 0.25. Substituting three first-reviewer accepted keys cut the Opus drop from 16.67 to 8.33 points and the Astra drop from 12.50 to 4.17 points. These figures do not authorize a key release.

## 3. Internal evidence and release decision

| Claim | Thinking effort | Evidence and limit |
|---|---|---|
| Verification coverage | `gpt-6-astra` ultra, `claude-fable-5-1` max pending | [Experiment 12](../experiments/12_rule43_cross_family_verification_of_exp11_draft_keys_start_28Dec2026/results.md) has one review of 130 draft changes and five additional proposals. The first reviewer strictly accepted 32/45 comparable variation edits. Calling all 45 defects overstates this evidence. |
| Which edits matter | n/a for replay | [Experiment 15](../experiments/15_matched65_key_subset_sensitivity_start_30Dec2026/expt_v1/results/RESULTS_key_sensitivity.md) identifies the nine edited keys in eight retained pairs. The variation of `2018_A1` is outside this analysis. Excluding the eight flagged pairs leaves a median gap of zero on 57 pairs. |
| Prospective comparison | high for all three | [Experiment 13](../experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/results.md) recovered 138 slots from 172 records, including 34 quota failures. Its three models share the same templates. |
| Held-out variable variations | high for both | [Experiment 16](../experiments/16_heldout_variable_variations_frontier_eval_start_30Dec2026/results.md) recovered 96/96 slots on 24 public pairs. Released-key drops were Holm-unconfirmed. Seat A keys halved the Opus drop and cut the Astra drop by about two-thirds. |

**Decision.** Keep the released files unchanged. The required second review covers all 135 items. Use the original [blind packets and protocol](../experiments/12_rule43_cross_family_verification_of_exp11_draft_keys_start_28Dec2026/PROTOCOL.md), withholding the sensitivity table from the reviewer. Reconcile disagreements per item and report the original two-point criterion and the half-gap test separately. A light editorial review cannot fill either acceptance role. Require both specified reviewers and Brando's approval before any key edit. Seek coauthor sign-off before external publication.
