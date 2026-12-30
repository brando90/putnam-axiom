# Which key edits change the paired result? • 12-30-2026

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/15_matched65_key_subset_sensitivity_start_30Dec2026/expt_v1/results/RESULTS_key_sensitivity.md>

**TLDR:** The size of the decline is robust to two withdrawals. Calling the remaining gap two points or less depends on all six strict edits when convention-dependent changes stay off.

As of 12-30-2026, this is a secondary analysis of fixed scores. We knew the four Experiment 12 endpoints before [registering the new comparisons](../../PREREG.md). Independent verification here means two calculations of the same recorded scores. Mathematical adjudication remains open.

## Where the denominator changes

The Experiment 03 map links 100 originals to the first variation snapshot. The Experiment 11 archive supplies 15 models × 200 slots. Both texts were unchanged between the released and draft versions for 65 pairs. The remaining 35 pairs are outside this estimand. Among the retained 1,950 slots, 136 marked ineligible still count as zeros. Unchanged across versions does not guarantee faithful variation or independence from training data.

Experiment 12 lists ten changed keys with unchanged text in the matched archive. The first-snapshot variation of `2018_A1` (`V:385`) passes that item filter, but its original changed text. It cannot contribute to this result. The earlier `1976_A4` mismatch is outside the 65 as well. Nine eligible edits affect eight pairs because both sides of `1975_A4` were flagged. Removing all eight leaves 57 pairs. The median released gap on those pairs is zero, with individual model counts from −3 to +3 under math verification. This selected control does not validate the remaining keys.

## Exhaustive sensitivity to the first review

The unit in each cell is a model's number of correct originals minus correct variations. We report the median across the 15 fixed models, then convert to percentage points (pp). One net correct answer on this panel is 100/65 pp. The released median is seven answers. The registered half-gap criterion therefore permits at most three. Every combination of a given size produced the same median under both archived graders.

| Strict edits withdrawn | Thinking effort | Median answers | Gap (pp) | Combinations passing |
|---:|---|---:|---:|---:|
| 0 | n/a | 1 | 1.54 | 1/1 |
| 1 | n/a | 2 | 3.08 | 6/6 |
| 2 | n/a | 3 | 4.62 | 15/15 |
| 3 | n/a | 4 | 6.15 | 0/20 |
| 4 | n/a | 5 | 7.69 | 0/15 |
| 5 | n/a | 6 | 9.23 | 0/6 |
| 6 | n/a | 7 | 10.77 | 0/1 |

All 20 triples are minimum counterexamples. The separate convention check leaves the six strict edits on and toggles `V:195`, giving 1.54 and 0.00 pp (2/2 pass). The all-draft result also gives 0.00 pp. The strict baseline occurs in both grids. The policy counts describe exhaustive scenarios, with no probabilities assigned. The archived exact-match check uses normalized answers. Agreement on the medians can coexist with different per-model scores.

## Evidence for adjudication

A decrease means that enabling the single draft edit lowers a model's gap by one answer. Each row accounts for all 15 archived models. Both graders give the same signed changes here. The three review categories are the first reviewer's decisions only.

| Template | Key | First review | Thinking effort | Decrease | No change | Increase |
|---|---|---|---|---:|---:|---:|
| 1947_11 | V:060 | Strict | ultra | 11 | 4 | 0 |
| 1966_B1 | V:145 | Strict | ultra | 13 | 2 | 0 |
| 1989_A1 | V:260 | Strict | ultra | 14 | 1 | 0 |
| 1993_A1 | V:275 | Strict | ultra | 13 | 2 | 0 |
| 1998_A1 | V:300 | Strict | ultra | 12 | 3 | 0 |
| 2001_A4 | V:310 | Strict | ultra | 12 | 3 | 0 |
| 1970_A5 | V:195 | Convention caveat | ultra | 11 | 3 | 1 |
| 1975_A4 | O:1975_A4 | Rejected | ultra | 0 | 15 | 0 |
| 1975_A4 | V:230 | Rejected | ultra | 0 | 15 | 0 |

For example, switching `V:145` increases variation credit for 13 models and leaves two unchanged. For each of those 13, the signed original-minus-variation count drops by one. Summing the number of models affected is a different operation from taking the median across models.

## Reproduction and limits

[Replay](../scripts/replay.py) recomputes the two signed scores for every pair under each policy from the archived slot columns. [Independent check](../scripts/verify_numbers.py) reconstructs the totals by adding signed per-key changes to the released counts, then uses bootstrap multiplicities and NumPy percentiles. It reproduces 132 policy rows across two graders, all 135 key-by-model changes and all five [intervals](../../results.md). Both calculations rely on the same archived parser output and first review. Neither repeats the original grading or solves the mathematics.

[Model identifiers, thinking efforts, counts and every minimum counterexample](sensitivity.json) · [Per-model changes](switches.csv) · [Reproduction commands](../cc.md) · [Input hashes](../../inputs.sha256).
