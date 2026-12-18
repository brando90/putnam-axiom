# Results ledger (Experiment 09)

Status 12-18-2026 08:40: COMPLETE for the 588 queued items (final pull 08:38; driver ended 07:37). Earlier status 12-17-2026 12:45: running on skampere1 (job-4e1c69f7, relaunched 12:38; first job-1e93bfd3 ran 11:29 to 12:34). Queue 588 items = 509 originals + 79 templates; 34 items are imported from Experiment 08's ledger and skipped. Harness: own driver (writer, Lean 4.22 compile with up to 2 fix rounds, reader of another model family, one revision, third-family adjudicator on disagreement). Models: claude-opus-5-5 (claude-su, Stanford), Codex gpt-6-astra high (Stanford), Gemini 4 Carbon high and Neon xhigh via Antigravity, no tools.

## Batch 1 (12:27 pull, first job): 31 templates finished
- 30 correct, 0 wrong_key, 0 vacuous, 0 over_constrained in 09's own count; G010 (the 1947_2 template) is owned by Experiment 08 and is not counted (this run said wrong_key: the stored key misses the zero function).
- Calls: claude-opus-5-5 (claude-su) 33, gemini-4-carbon-high 33. During this first job the Codex lanes failed (the Stanford wrapper was called wrongly, Vals Codex returns 401: its refresh token is used up) and claude-stanford failed once on a model-catalog error. Fix: Stanford Codex now runs through its wrapper, Vals and personal lanes are out of the rotation.
- Per-item rows: `expt_v1/results/items.csv`, Lean files `expt_v1/results/lean/`, summary `expt_v1/results/summary.md`.

## Batch 2 (16:42 pull): 156 items finished (78 originals, 78 templates), counts exclude 08-owned G010 and 1947_2
- Originals 78: 72 correct, 3 wrong_key, 1 over_constrained, 2 problem_defect. Templates 78: 71 correct, 4 wrong_key, 3 problem_defect.
- Examples: 1940_3 and 1947_12 are wrong_key (stored key differs from the reader's derived answer); 1938_13 over_constrained; G081, G092, G072, G070 wrong_key. These are model verdicts after reader and adjudicator, not human checks; see `expt_v1/results/items.csv` for the stage trail.
- Calls: gemini-4-carbon-high 185, claude-opus-5-5 (claude-su) 178. Only these two lanes worked in the second job: codex_stanford failed (relative working-directory path bug in my driver), claude_stanford failed (model not in that install's catalog), agy_neon failed (flag conflict). Fixed codex_stanford and agy_neon in the third job (16:46); claude_stanford stays failing and is skipped by the lane cooldown.

## Batch 3 (18:52 pull): 168 counted items finished (90 originals, 78 templates); lanes exhausted
- Originals 90: 82 correct, 3 wrong_key, 2 over_constrained, 2 problem_defect, 1 unresolved. Templates 78 unchanged: 71 correct, 4 wrong_key, 3 problem_defect. Only 12 items finished in the 2 hours since batch 2.
- Cause: real usage limits, not bugs. Stanford Codex (gpt-6-astra): "workspace is out of credits" (from 17:10, 15 OK calls); Gemini 4 Carbon and Neon (Antigravity): 429 RESOURCE_EXHAUSTED, resets in about 65 hours; claude-su (claude-opus-5-5): short rolling limit, intermittent; claude-stanford: model not in its catalog; Vals Codex: sign-in broken (401). No keys, no overage, no personal lane were used.
- Calls to date: gemini-4-carbon-high 197, claude-opus-5-5 (claude-su) 195, gpt-6-astra high (Stanford Codex) 15.
- Items whose writer lane was unavailable stay pending (not final); rerunning the driver picks them up from cached calls.

## Batch 4 (21:05 pull): 186 counted items finished (108 originals, 78 templates)
- After the compile-gate correction below: Originals 108: 78 correct, 3 wrong_key, 1 over_constrained, 2 problem_defect, 24 unresolved. Templates 78: 71 correct, 4 wrong_key, 3 problem_defect.
- Calls to date: claude-opus-5-5 (claude-su) 288, gemini-4-carbon-high 197, gpt-6-astra high (Stanford Codex) 50.
- Lanes added at 21:07 (job-1b005c25): `codex_su` and `codex_personal` (last in rotation, per Brando's Dec 16 rule). Vals Codex stays out (401).
- **Correction (21:30): compile gate.** 24 originals were finalized by the driver after 2 + 2 fix rounds with a core statement that still did not compile (one error). The reader judged them anyway; 22 had been recorded `correct`. The protocol says `correct` needs a Lean-compiling statement, so the aggregate now caps these at `unresolved` and keeps the earlier judgment in `uncompiled_judgment` (items.jsonl). The driver now adds a rescue stage (2 more fix rounds from another family, then a re-read) and caps any item without a compiling core at `unresolved`. The 24 items are rerun with the new driver at the next pull slot; they will move out of `unresolved` only if a compiling statement is produced.

## Batch 5 (00:13 pull, job-49aaa735): 223 counted items finished (145 originals, 78 templates)
- Originals 145: 130 correct, 3 wrong_key, 1 over_constrained, 3 problem_defect, 8 unresolved. Templates 78 unchanged: 71 correct, 4 wrong_key, 3 problem_defect. Core compiles: 137/145 originals, 78/78 templates.
- Why 22:07 to 23:00 produced nothing: after 21:27 the only working lane was personal Codex (writer), readers need another model family, and claude-su (5-hour limit, reset 22:50), Gemini 4 (429, resets in about 62 h) and Stanford Codex (out of credits) were all unavailable. The driver now waits for claude-su's stated reset time instead of a fixed multi-hour cooldown; claude-su resumed at about 22:52.
- Compile-gate rerun: of the 24 originals requeued, 6 failed the rescue stage and stay `unresolved` (statement never compiled after 4 fix rounds plus rescue), 18 are still running.
- Calls to date: claude-opus-5-5 (claude-su) 296, gemini-4-carbon-high 203, gpt-6-astra high personal Codex 106, Stanford Codex 33.

## Batch 6 (01:16 pull, job-49aaa735): 287 counted items finished (209 originals, 78 templates)
- Originals 209: 193 correct, 3 wrong_key, 1 over_constrained, 4 problem_defect, 8 unresolved. Templates 78 unchanged: 71 correct, 4 wrong_key, 3 problem_defect. Core compiles: 201/209 originals, 78/78 templates.
- Rate: 64 items in the last hour (claude-su and personal Codex working). Personal Codex shows transient 429 Too Many Requests (about 40 failed calls, retried by the driver); Stanford Codex and Gemini 4 are still out.
- Calls to date: personal Codex 176, Stanford Codex 77 (plus claude-opus-5-5 and gemini-4-carbon-high, see summary.md).

## Batch 7 (02:18 pull, job-49aaa735): 327 counted items finished (249 originals, 78 templates)
- Originals 249: 233 correct, 3 wrong_key, 1 over_constrained, 4 problem_defect, 8 unresolved. Templates 78 unchanged. Core compiles: 241/249 originals, 78/78 templates.
- Claude (Stanford plan, shared by claude-su and claude-stanford) hit its second 5-hour limit at 01:43; it resets 03:50. Gemini 4 resets in about 57 h, Stanford Codex is out of credits. Personal Codex keeps writing statements (cached), but readers must come from another model family, so items wait for Claude and finish in a burst after 03:50.
- Calls to date: claude-opus-5-5 557, personal Codex 217, gemini-4-carbon-high 203, Stanford Codex 77.

## Batch 8 (04:22 pull, job-49aaa735): 379 counted items finished (301 originals, 78 templates)
- Counts are in `expt_v1/results/summary.md`; Claude resumed after its 03:50 reset. About 26 items per hour since 02:18 because of the 01:43 to 03:50 pause. Gemini 4 and Stanford Codex are still out; personal Codex and Claude carry the run.

## Batch 9 (05:26 pull, job-49aaa735): 453 counted items finished
- 74 items in the last hour (Claude and personal Codex both working). Counts per set are in `expt_v1/results/summary.md`.

## Batch 10 (06:30 pull, job-49aaa735): 527 counted items finished
- 74 items in the last hour. Counts per set are in `expt_v1/results/summary.md`.

## Batch 11 (07:34 pull; driver job-49aaa735 ended 07:07): 571 counted items finished
- Originals 493 finished: 472 correct, 4 wrong_key, 3 over_constrained, 4 problem_defect, 10 unresolved; core compiles 485/493. Templates 78 finished (unchanged): 71 correct, 4 wrong_key, 3 problem_defect. Per-item rows in `expt_v1/results/items.csv`.
- 15 originals (1980_B1, 1980_B2, 1981_A1, 1981_A2, 1981_A4, 1981_A5, 1981_B1, 1981_B2, 1981_B6, 1982_A1, 1982_A3, 1982_A5, 1982_B1, 1982_B2, 1982_B3) are still pending: the driver gave up waiting for a reader lane. Relaunched as job-ba1d117f at 07:35 to finish them from cached calls.
- Of the 588 queued items, 573 now have a final result; only these 15 originals remain. The 34 items imported from Experiment 08's ledger were not queued here (see the import commit and `skip_mac33.txt`).

## Final (08:38 pull, driver finished 07:37): all 588 queued items have a final result
- Coverage of the 622 items: 586 counted verdicts here (508 originals, 78 templates), 2 run here but owned by Experiment 08 (G010, 1947_2, not counted), 34 items are Experiment 08's imported ledger rows and were not re-run here (the Mac report says it did not reassess those rows' faithfulness, so 09's checks do not cover them) (`expt_v1/inputs/mac_ledger_33_rows_commit_acc2bbc.csv`, `skip_mac33.txt`).
- Originals (508): 486 correct, 4 wrong_key, 3 over_constrained, 5 problem_defect, 10 unresolved; core compiles 500/508. Templates (78): 71 correct, 4 wrong_key, 3 problem_defect; core compiles 78/78. No vacuous verdicts.
- wrong_key originals: 1940_12, 1940_3, 1947_12, 2022_B1. wrong_key templates: G070, G072, G081, G092. over_constrained: 1938_13 and two more. The 10 unresolved originals are 1952_11, 1953_11, 1954_12, 1954_14, 1954_6, 1954_8, 1955_4, 1955_6, 2022_B5, 2023_B4: 8 never produced a compiling statement (capped by the compile gate), 2 are unresolved after the adjudicator.
- All verdicts are model verdicts (writer, reader of another family, adjudicator), checked by Lean for compilation only. Statements were not proved, and no human has checked the verdicts. The wrong_key and problem_defect rows are the ones to review first: read them in `expt_v1/results/items.csv` (final_verdict column) and the wrong_key section of `expt_v1/results/summary.md`. `flagged.csv` holds only per-instance flags (157 rows) and does not cover all of them.
- Calls: claude-opus-5-5 (claude-su) 823, gpt-6-astra high (personal Codex) 481, gemini-4-carbon-high 203, gpt-6-astra high (Stanford Codex) 77. No paid keys, no main.
