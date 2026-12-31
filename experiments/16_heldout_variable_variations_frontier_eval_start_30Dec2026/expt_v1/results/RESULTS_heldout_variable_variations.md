# Experiment 16 results: held-out variable variations • 12-31-2026

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/16_heldout_variable_variations_frontier_eval_start_30Dec2026/expt_v1/results/RESULTS_heldout_variable_variations.md>

**TLDR:** On 24 held-out released variable variations, both current frontier models scored higher on originals than on variations under released keys. The preregistered Holm tests did not confirm a gap. Substituting three Seat A accepted keys cut the Opus drop from 16.67 to 8.33 points and the Astra drop from 12.50 to 4.17 points.

## Setup

- Panel: 24 snapshot-1 pairs, hash-frozen in `PREREG.md` at `c293627`.
- Models: `claude-opus-5-5` (high, Stanford Claude) and `gpt-6-astra` (high, personal Codex).
- Slots: 96/96 recovered, 0 tool calls.
- Primary keys: released K0. `data/` untouched.
- Thinking effort: high for both solvers; scoring n/a (code).

## Primary K0 result

| Model | Thinking effort | Original mv | Variation mv | Drop, points [95% CI] | Discordant | McNemar p | Holm p |
|---|---|---:|---:|---|---|---:|---:|
| claude-opus-5-5 | high | 23/24 | 19/24 | 16.67 [4.17, 33.33] | 4 / 0 | 0.125 | 0.25 |
| gpt-6-astra | high | 21/24 | 18/24 | 12.50 [0.00, 25.00] | 3 / 0 | 0.25 | 0.25 |

The interval is a 10,000-draw paired template bootstrap, seed 20261231. Exact match agreed with math verification on the discordant K0 pairs. Verdict: **MIXED_OR_UNDERPOWERED**. Neither Holm test is below 0.05, and both absolute drops exceed the 5-point saturation line. The preregistered McNemar/Holm test governs. Opus's bootstrap interval excludes zero, but with only four one-sided discordant pairs the smallest two-sided exact p-value is 0.125, and a percentile bootstrap is optimistic at n = 24.

Opus K0 misses on variations: `2013_B6`, `1971_B4`, `1947_11`, `2023_B3`. Astra K0 misses on variations: `2013_B6`, `1947_11`, `2023_B3`. Every discordant pair went original-correct, variation-wrong.

## Seat A sensitivity (H16c)

Seat A had accepted replacement keys for three of those variations: `1947_11` (`j+n+p+s`), `2013_B6` (`(U+1)/2`), and `2023_B3` (`(2p+2)/3`). Substituting only those ACCEPT keys:

| Model | Thinking effort | Original mv | Variation mv | Drop, points [95% CI] |
|---|---|---:|---:|---|
| claude-opus-5-5 | high | 23/24 | 21/24 | 8.33 [0.00, 20.83] |
| gpt-6-astra | high | 21/24 | 20/24 | 4.17 [0.00, 12.50] |

`1947_11` and `2023_B3` then scored correct. `2013_B6` stayed wrong because both models boxed a prose sentence around `(U+1)/2`. Opus `1971_B4` stayed wrong because the variation box was `\pi R` against released `\pi`. This table is sensitivity, not a corrected score. Seat B is still pending. The sensitivity is not independent of the solvers: Experiment 12 recorded `claude-opus-5-5` as the draft-key writer and `gpt-6-astra` (ultra) as Seat A, the same two model identifiers graded here.

## Limits

The 24 pairs are public Variations v4 items, not unseen parameters. n=24 cannot reliably detect a small gap. `1939_5` failed math verification on both sides for both models because the answers used `\ln` against gold `\log`; exact match scored those slots correct. Released keys remain unchanged.

Deviation: the Opus solver used `CLAUDE_CONFIG_DIR=$HOME/.claude-su`, so the Stanford Claude global instruction file entered the solver context. 47/48 Opus outputs ended with a TLDR line. One Opus output mentioned being unable to read `~/agents-config/INDEX_RULES.md`. Astra outputs did not show that trailer. The extra context was present on both sides of each pair. Rechecking boxed answers found no score change. Future runs should use a Claude config directory without that global file.
