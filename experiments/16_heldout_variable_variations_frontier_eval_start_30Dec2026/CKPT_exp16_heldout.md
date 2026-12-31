# Checkpoint: Experiment 16 held-out variable variations

- **Created:** 12-31-2026 00:07 CST
- **Last updated:** 12-31-2026 00:08 CST
- **Canonical repo path:** `/Users/brandomiranda/putnam-axiom`
- **Worktree:** `/Users/brandomiranda/.worktrees/putnam-axiom/wave4-exp16`
- **Goal:** Test whether current frontier models drop on 24 held-out released variable variations after Experiment 13's constant-panel null.
- **What ran:** Fable re-probe; panel freeze. No solver calls yet.
- **Results:** none yet. Thinking effort for planned solvers: high.
- **Stuck / blocked:** Rule 43 Seat B `claude-fable-5-1` max still credit-gated. `data/` untouched.
- **Next steps:** `[p 10/10]` commit and push `PREREG.md` before any solver call. Then run `python3 experiments/16_heldout_variable_variations_frontier_eval_start_30Dec2026/expt_v1/scripts/run_heldout_eval.py --parallel-models --concurrency 4`.
- **Brando to-do:** none for this CPU/CLI evaluation. Fable credits remain a human billing gate.

## Log

- 12-31-2026 00:04 CST -- Stanford `claude-fable-5-1` max re-probe: usage credits required.
- 12-31-2026 00:08 CST -- froze 24-pair panel, tasks SHA-256 `5385cb0255829ffccac0adf14593b05d06ff22a8f256bc9058a684dc4e5119d7`.
