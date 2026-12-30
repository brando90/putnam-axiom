# Experiment 15 • How many proposed edits matter? • 12-30-2026

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/15_matched65_key_subset_sensitivity_start_30Dec2026/results.md>

**TLDR:** Across 15 archived models and 65 unchanged pairs, the median gap fell from 10.77 to 1.54 percentage points under six strict draft edits. Retaining any four of the six removed at least half the gap. Retaining only three never did.

As of 12-30-2026 17:14 CST, the [preregistered analysis](PREREG.md) is complete. The second mathematical review is pending. No released keys changed. [Companion document](https://docs.google.com/document/d/1NeeI1e_hxXlgHIR7XnevfhIgBL_q_AecLArc890Gz-M/edit).

[Detailed results and all nine edits](expt_v1/results/RESULTS_key_sensitivity.md) · [One-page evidence sheet](../../paper_latex_and_notes/mega_tech_report/erratum_evidence.pdf) · [Erratum packet](../../docs/ERRATUM_PACKET_12-30-2026.md)

## Evidence

| Analysis | Thinking effort | Median gap in points [95% interval] | Denominator |
|---|---|---:|---:|
| Released | n/a, arithmetic | 10.77 [3.08, 18.46] | 65 pairs × 15 models |
| Six strict edits | n/a, arithmetic | 1.54 [0.00, 4.62] | 65 × 15 |
| Released minus strict | n/a, arithmetic | 9.23 [3.08, 16.92] | 65 × 15 |
| Strict plus convention-dependent edit | n/a, arithmetic | 0.00 [0.00, 0.00] | 65 × 15 |
| Exclude all pairs with a draft change | n/a, arithmetic | 0.00 [0.00, 0.00] | 57 × 15 |

The gap is original accuracy minus variation accuracy. We retained 136 ineligible slots as zero among 1,950 scores. Intervals use 10,000 paired template bootstrap draws with fixed models. No p-value was planned. A zero-width interval does not imply equivalence. The 95% interval for the reduction excludes zero, but does not establish the half-gap criterion in a larger population.

Every single withdrawal leaves 3.08 points (6/6) and every double withdrawal leaves 4.62 (15/15), below half of 10.77. All triples leave 6.15 (0/20 pass). Even a single withdrawal exceeds Experiment 12's separate 2.00-point threshold. The two archived graders agree on these medians. They share inputs and can share errors.

[All combinations and model settings](expt_v1/results/sensitivity.json) · [Signed changes](expt_v1/results/switches.csv) · [Execution instructions](expt_v1/cc.md) · [Preregistration commit](https://github.com/brando90/putnam-axiom/commit/4d05dc6472d413333a3459478fee74e8b2976a5c)

## Execution log

- 12-30-2026 16:56 CST. Froze the analysis before new calculations. Predicted task time 30 ± 12 minutes.
- 12-30-2026 16:57 CST. Stanford subscription preflight for `claude-fable-5-1` (max) returned HTTP 429, usage credits required. No packet sent. First review by `gpt-6-astra` (ultra) remains the only review of 135 items.
- 12-30-2026 16:59 CST. Exhaustive replay finished on a local processor, $0.00 new paid spend.
- 12-30-2026 17:00 CST. Independent signed-difference calculation reproduced all 132 policy rows and all five intervals. The two grids per grader share their strict endpoint.
- 12-30-2026 17:14 CST. [Light quality assurance](expt_v1/results/QA_12-30-2026.md) passed using the authorized fallback (1 model, 1 stage). Both documents compiled cleanly. The dated Google Doc update was read back. No reference approvals changed.
