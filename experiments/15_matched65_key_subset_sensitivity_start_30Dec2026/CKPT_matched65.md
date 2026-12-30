# Experiment 15 checkpoint • 12-30-2026

Created: 12-30-2026 16:56 CST
Last updated: 12-30-2026 17:14 CST

- Goal. Determine whether one strict reversion undoes half the attenuation.
- What ran. Python 3.11.6 replay and separate NumPy 2.2.6 check. Thinking effort is inapplicable. Codex owns the replay and notification. No GPU or paid calls.
- Results. 15 models, 65 pairs. Reduction 9.23 points [3.08, 16.92]. All 15 double withdrawals pass, all 20 triples fail.
- Stuck / blocked. Reference changes excluded. Second review pending (Stanford HTTP 429 for Fable 5.1 max, 12-30-2026 16:57 CST).
- Next steps. [p 10/10] `shasum -a 256 -c experiments/15_matched65_key_subset_sensitivity_start_30Dec2026/inputs.sha256` to check the frozen inputs. Resume [Experiment 12](../12_rule43_cross_family_verification_of_exp11_draft_keys_start_28Dec2026/PROTOCOL.md) only with included access for the specified second reviewer. Keep this replay pinned to its original inputs.
- Brando to-do. None for measurement.

## Log

12-30-2026 16:56 CST -- Registered the retrospective design before new computation.

12-30-2026 17:01 CST -- Reproduced both graders and five intervals. Report build and Light QA pending.

12-30-2026 17:11 CST -- Separate Experiment 14 array 57506767 is closed. Confirmed 60/60 scheduler completions and five exact file matches to bf3003d. No outstanding harvest for this wave. Stanford Light QA quota blocked, Grok fallback requested.

12-30-2026 17:14 CST -- [Light QA](expt_v1/results/QA_12-30-2026.md) PASS, 1 model, 1 stage. Report rebuilt, dated companion verified, release still held.
