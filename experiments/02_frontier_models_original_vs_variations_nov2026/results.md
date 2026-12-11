# Results Ledger: Putnam-AXIOM Frontier Models (Original vs Functional Variations, Nov 2026)

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/02_frontier_models_original_vs_variations_nov2026/results.md>

Date: 11-23-2026  
Last updated: 11-24-2026 00:03 PST

Authoritative 8-model baseline report: [`RESULTS_frontier_models_original_vs_variations_nov2026.md`](RESULTS_frontier_models_original_vs_variations_nov2026.md) (8 models scored as of `11-20-2026`: `claude-opus-5-5` `78.9%` Original-522 / `83.0%` Matched-100 / `73.6%` Var-500, `claude-sonnet-5-5` `77.4%` / `83.0%` / `71.2%`, `gpt-6-astra` `72.4%` / `82.0%` / `69.4%`, `gpt-6.2-astra` `72.0%` / `81.0%` / `69.0%`, `gpt-5.5` `71.8%` / `80.0%` / `68.6%`, `gemini-3.8-flash` `87.0%` Matched-100 / `73.0%` Var-Snap1, `gpt-4o` `21.3%` / `27.0%` / `23.4%`, `Qwen2-Math-7B-Instruct` `15.3%` / `19.0%` / `16.0%`).

## Audit 12-10-2026: key and text defects, grader v2, re-scored drops (DRAFT, branch only)

Date: 12-10-2026. Bottom line: the original-to-variation drop in snapshot 1 (matched 100) shrinks from about 10-14 points to about -1 to 3 points once the answer keys are corrected and grader v2 is used (all 95% bootstrap CIs include 0 for the five full-522 frontier models). The grader alone does not lower variation scores; the key defects (93 of 500 variation keys changed, 19 of the 100 snapshot-1 keys) account for the bulk of the old drop.

Harness: Putnam-AXIOM `lm_evaluation_harness` task with grader v2 (this branch). Model outputs are the existing experiment-02 outputs (no new model calls); models and settings as in the tables above. Re-scoring is CPU only.

Columns: matched-100 original % / snapshot-1 variation % / paired drop in points [95% bootstrap CI]. Legacy = old grader and old keys. New = grader v2, corrected keys, group 48 re-paired to 1976_A3 (fable-5-2 and gemini-3.8-flash have no 1976_A3 outputs, so their new column keeps the old pairing). Last column: drop on the 67 clean pairs (rows whose text is unchanged, so old outputs are valid), legacy -> new.

| Model | Legacy | New | Clean-67 drop |
|---|---|---|---|
| gpt-6-astra | 82 / 71 / 11.0 [5, 17] | 85 / 82 / 3.0 [-1, 8] | 10.4 -> 1.5 |
| gpt-6.2-astra | 81 / 71 / 10.0 [5, 16] | 84 / 82 / 2.0 [-2, 6] | 9.0 -> 0.0 |
| claude-fable-5-2 (max, 200 tasks) | 88 / 74 / 14.0 [7, 21] | 87 / 88 / -1.0 [-4, 2] | 10.6 -> 0.0 |
| gemini-3.8-flash (200 tasks) | 87 / 73 / 14.0 [7, 21] | 87 / 84 / 3.0 [-1, 7] | 12.1 -> 3.0 |
| gpt-4o | 27 / 24 / 3.0 [-5, 11] | 29 / 30 / -1.0 [-9, 7] | -3.0 -> -6.0 |
| gpt-5.5 | 80 / 69 / 11.0 [5, 18] | 82 / 79 / 3.0 [-2, 8] | 9.0 -> 1.5 |
| claude-opus-5-5 | 83 / 73 / 10.0 [4, 17] | 88 / 86 / 2.0 [-2, 6] | 7.5 -> -1.5 |
| Qwen2-Math-7B-Instruct | 19 / 12 / 7.0 [1, 14] | 20 / 15 / 5.0 [-2, 13] | 3.0 -> 3.0 |
| claude-sonnet-5-5 | 83 / 72 / 11.0 [3, 19] | 86 / 85 / 1.0 [-3, 5] | 9.0 -> 1.5 |

Caveats: the clean-pairs column excludes rows whose text changed (the old outputs answered the old text); in the "New" column the old outputs for text-changed rows are scored against the new text's key, which can mismatch, so the clean-67 column is the cleaner comparison. The 5-snapshot drop for the five full-522 models is 2.6-5.4 points on corrected data (2.6 opus-5-5, 2.8 gpt-5.5, 3.0 sonnet-5-5, 4.4 gpt-6.2-astra, 5.4 gpt-6-astra). o1-preview (51% to 43% in v3 Table 2) cannot be re-scored: per-question logs are not in the repo; about 19% of variation keys were affected, so that drop is likely overstated by a similar mechanism, unconfirmed.

Details and row-level changelogs: [`audit_2026-12-10/`](audit_2026-12-10/). Corrected data: `data/Putnam-AXIOM_Variations_v4_1_corrected/`.

## Scheduled Addition: `claude-fable-5-2` (`effort=max`, single-call LLM)

Protocol: [`PROTOCOL.md`](PROTOCOL.md). Evaluation scope: `200` single-call tasks (`100` matched Originals + `100` Snapshot-1 Functional Variations) using Claude Code `2.1.330` (`-p --safe-mode --model claude-fable-5-2 --effort max --tools "" --no-session-persistence`).

| Model & settings | Status | Original (matched 100) | Variation (snapshot 1) | Paired drop [95% bootstrap CI] | Stats, cost & notes |
|---|---|---|---|---|---|
| `claude-fable-5-2` (`effort=max`, `--safe-mode`) | COMPLETE (200/200) | 100/100 (88.0%) | 100/100 (74.0%) | 14.0 [8.0, 21.0] | exact McNemar `p-val=0.0001221` (`b=14`, `c=0`); `$0.00` cash (~`$34.52` API-eq) |

**TLDR-end:** [putnam-axiom: expt02 fable-5.2-max matched-100 eval] COMPLETE (200/200): Original 88.0%, Snapshot-1 Variation 74.0%, paired drop 14.0 [8.0, 21.0] points (exact McNemar `p-val=0.0001221`).
