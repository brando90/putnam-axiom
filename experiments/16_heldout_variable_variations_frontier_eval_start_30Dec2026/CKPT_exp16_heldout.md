# Checkpoint: Experiment 16 held-out variable variations

- **Created:** 12-31-2026 00:07 CST
- **Last updated:** 12-31-2026 00:21 CST
- **Canonical repo path:** `/Users/brandomiranda/putnam-axiom`
- **Worktree:** `/Users/brandomiranda/.worktrees/putnam-axiom/wave4-exp16`
- **Goal:** Test whether current frontier models drop on 24 held-out released variable variations after Experiment 13's constant-panel null.
- **What ran:** Fable re-probe; PREREG `c293627`; 96/96 solver slots; K0 scoring; Seat A sensitivity; Light QA 1 model 1 stage stanford-claude Opus 5.5 high PASS_WITH_FIXES.
- **Results:** MIXED_OR_UNDERPOWERED. Opus high 23/24 vs 19/24, drop 16.67 [4.17, 33.33], Holm p=0.25. Astra high 21/24 vs 18/24, drop 12.50 [0.00, 25.00], Holm p=0.25. Seat A sensitivity 8.33 and 4.17 points.
- **Stuck / blocked:** Rule 43 Seat B still credit-gated. Google Doc connector needs authentication.
- **Next steps:** `[p 8/10]` finish Light QA fixes, PDF rebuild, push, log, and `[RUN DONE]` mail. The unused 18 clean pairs stay unused for Experiment 16; any later test needs a new preregistration.
- **Brando to-do:** Fable usage credits if Seat B should run. Coauthor sign-off before any public erratum.

## Log

- 12-31-2026 00:04 CST -- Stanford `claude-fable-5-1` max re-probe: usage credits required.
- 12-31-2026 00:08 CST -- froze 24-pair panel and pushed PREREG `c293627`.
- 12-31-2026 00:14 CST -- 96/96 slots recovered.
- 12-31-2026 00:16 CST -- scored K0 primary and Seat A sensitivity.
- 12-31-2026 00:21 CST -- Light QA PASS_WITH_FIXES; disclosed Opus global-instruction deviation; Seat A wording and independence notes applied.
