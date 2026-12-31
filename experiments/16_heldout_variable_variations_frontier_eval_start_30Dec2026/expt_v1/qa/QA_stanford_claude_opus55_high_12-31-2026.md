**VERDICT: PASS_WITH_FIXES** (light QA, 1 model, 1 stage: Claude Opus 5.5, read-only, no files edited)

All seven of your criteria pass. One major disclosure gap needs fixing before the erratum packet goes to coauthors: the Claude solver ran with your global agent instructions loaded. It doesn't change the verdict.

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Preregistration committed before scores | PASS | `c293627` was committed at 00:08:27 and pushed at 00:08:30. The first solver call started about 00:08:38 (finished 00:08:51 after 13.4 s). Experiment data and scripts are unchanged since `c293627`. |
| 2 | Headline numbers match the summary JSON and slot CSV | PASS | I recounted from `exp16_slot_scores.csv`. Opus scored 23/24 originals vs 19/24 variations, drop 16.67 points, 4 pairs went right-to-wrong and 0 the other way. Astra scored 21/24 vs 18/24, drop 12.50, 3 vs 0. Exact McNemar p is 0.125 and 0.25; after Holm correction both are 0.25. `verify_numbers.py` prints PASS and `tests/test_exp16_heldout_panel.py` passes (1 test). The README table, erratum packet and `.tex` all agree. |
| 3 | Thinking effort reported | PASS | Effort is `high` in every report, every table and all 96 raw-log rows (`verified_effort`). |
| 4 | Seat A not treated as a corrected gold release | PASS | `RESULTS_heldout_variable_variations.md:35` says "sensitivity, not a corrected score"; the erratum packet says the figures "do not authorize a key release". All three swapped keys are Seat A `ACCEPT` rows in the Experiment 12 ledger (V:060, V:335, V:495). |
| 5 | `data/` untouched | PASS | `git status` shows nothing under `data/`. The SHA-256 hashes of the original set, Variations v4 `test.json` and `tasks_48_heldout.jsonl` match `PREREG.md:27-33`. |
| 6 | `MIXED_OR_UNDERPOWERED` follows the preregistered rule | PASS | Neither Holm p is below 0.05, and both drops are above 5 points, so neither confirmed nor null applies. That leaves mixed, per `PREREG.md:61-63`. |
| 7 | No claim that the gap is confirmed | PASS | Every document says the Holm tests did not confirm it. |

## Findings

1. **Major: the Opus solver ran with your global instructions loaded, and this isn't disclosed.**
   - **Where:** `run_heldout_eval.py:90` and `PREREG.md:42,47`.
   - **What happened:** the script sets `CLAUDE_CONFIG_DIR=~/.claude-su`, so your global `CLAUDE.md` (the agents-config rules) went into the solver's context. 47/48 Opus outputs end with a `**TLDR-end:**` line. The `2023_B3` variation answer even says "I could not read `~/agents-config/INDEX_RULES.md` because no file tools are available."
   - **What it didn't affect:** Astra was clean (0/48). Only one Opus output (`1993_B2` original) has a `\boxed` inside that trailing line, and it repeats the same answer (0), so no score changed. The extra context was the same on both sides of each pair.
   - **Why it still matters:** this departs from the frozen "four-shot prompt only" condition. Experiment 13's Opus and Gemini raw outputs show the same problem.
   - **Fix:** add a deviation note to the limits section of the `RESULTS_` report, to `results.md` and to the `.tex` caveats. Future runs should use a config directory with no global `CLAUDE.md`.

2. **Minor: README ranked table, row 2 links the preregistration-only commit.** At `README.md:33`, `c293627` contains no results, yet the table promises each commit links to its evidence. All Experiment 16 results are still uncommitted. Update the hash once the results land.

3. **Minor: "Seat A keys removed most of the gap" overstates it for Opus.** Opus went from 16.67 to 8.33, which is exactly half; Astra went from 12.50 to 4.17, about two-thirds. The phrase appears at `README.md:5`, `README.md` (experiment):5, `results.md:16`, `RESULTS_…md:5`, `ERRATUM_PACKET_12-30-2026.md:34` and `16_heldout_variable_variations.tex:5`. Say "half (Opus) and two-thirds (Astra)" instead.

4. **Minor: the Seat A sensitivity is not independent of the solvers, and this isn't disclosed.** Per the Experiment 12 ledger, `claude-opus-5-5` wrote the draft keys and `gpt-6-astra` (ultra) checked them as Seat A. Those are the same two model IDs being graded here. Add one sentence at `RESULTS_…md:35`.

5. **Minor: no script generates the Seat A sensitivity file.** `exp16_seat_a_sensitivity.json` has hardcoded replacements, and `score_and_analyze_exp16.py` has no Seat A code. `verify_numbers.py:41` only compares against hardcoded expected values rather than recomputing from the raw outputs.

6. **Minor: Opus's confidence interval excludes zero but its McNemar test isn't significant, and nothing explains this.** The bootstrap interval is [4.17, 33.33], while Holm p is 0.25. With only 4 one-sided discordant pairs, the smallest possible two-sided exact p is 0.125, and a percentile bootstrap is optimistic at n = 24. Add a sentence near `RESULTS_…md:22` saying the preregistered test governs.

7. **Minor: the checkpoint suggests running pairs the preregistration reserves.** `CKPT_exp16_heldout.md:11` proposes the remaining 18 clean pairs, but `PREREG.md:36` says they "stay unused". That would have to be a new, separately preregistered experiment, not an extension of Experiment 16.

**TLDR-end:** [putnam-axiom: Experiment 16 light QA] PASS_WITH_FIXES. All seven checks pass and the recount matches: 23/24 vs 19/24 and 21/24 vs 18/24, Holm p = 0.25 for both, verdict `MIXED_OR_UNDERPOWERED`. One major fix: disclose that the Opus solver ran with your global instructions loaded (47/48 outputs show it; no score changed). Six minor fixes cover wording, commit links and reproducibility.
