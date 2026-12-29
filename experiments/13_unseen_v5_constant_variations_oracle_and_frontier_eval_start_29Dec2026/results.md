# Experiment 13 Live Results: Clean Unseen `Variations_v5` Constant-Perturbation Candidate & Frontier Evaluation

**Status:** COMPLETE (started 12-29-2026 13:02 CST; completed & dual-QA reconciled 12-29-2026 14:09 CST)
**Last updated:** 12-29-2026 14:09 CST
**Predicted vs actual time:** predicted `18 mins (± 8 mins)` for `138` frontier slots; completed after `vals-claude` 5-hour quota reset (`1:40 PM CST`) plus dual-family QA reconciliation.
**Thinking effort:** Candidate construction & deterministic checks `n/a (code)`; frontier models under test: `claude-opus-5-5` (`high`), `gpt-6-astra` (`high`), `gemini-4-carbon-high` (`high`).

| Phase / Metric | Thinking effort | Status | Verified Measurement |
|---|---|---|---|
| Phase 1–2: Frozen `23`-pair (`46`-task) `v5` candidate & `PREREG.md` (`0d184d3`) | `n/a (code)` | `DONE` | `23/23` final keys verified (plus dual-QA independent verification); `46/46` `mv_v2` self-parse; `0/23` exact string overlap (`22/23` strictly parameter-unseen, `2018_A3` param reused from `v4`); `0` unallowed `variation_guard` fails; `14/23` generator bugs fixed in candidate; `data/` & `src/` `0` bytes touched |
| Phase 3: `claude-opus-5-5` (`vals-claude (~/.claude-vals)`) | `high` | `DONE` | `46/46` recovered (`80` saved rec, `$0.00`, `0` observed tool calls; initial pre-reset `6/23` vs `6/23` (`0.00 pp`, `34` quota fails)); Orig `22/23` (`95.65%`) vs. VarV5 `22/23` (`95.65%`), drop `0.0 pp` `[0.0, 0.0]`, McNemar `p=1.0000` (`p_Holm=1.0000`); `em_v2` `23/23` both splits |
| Phase 3: `gpt-6-astra` (`personal-codex (~/.codex)`) | `high` | `DONE` | `46/46` recovered (`46` saved rec, `$0.00`, `0` observed tool calls); Orig `22/23` (`95.65%`) vs. VarV5 `22/23` (`95.65%`), drop `0.0 pp` `[0.0, 0.0]`, McNemar `p=1.0000` (`p_Holm=1.0000`); `em_v2` `23/23` both splits |
| Phase 3: `gemini-4-carbon-high` (`personal-google-agy (agy)`) | `high` | `DONE` | `46/46` recovered (`46` saved rec, `$0.00`, `0` observed tool calls); Orig `22/23` (`95.65%`) vs. VarV5 `22/23` (`95.65%`), drop `0.0 pp` `[0.0, 0.0]`, McNemar `p=1.0000` (`p_Holm=1.0000`); `em_v2` `23/23` both splits |
| Phase 4: Pre-registered `H13a` Verdict (`K=3` Holm) & Post-QA `n=22` Sensitivity | `n/a (code)` | `DONE` | **`NULL_OR_SATURATED_CONSTANT_PERTURBATION`**: no observed drop on frozen 23-pair panel (`0.00 pp` median/mean, `0/3` Holm-sig, `0/69` discordant `p=1.0000`); post-hoc strictly parameter-unseen `n=22` identical (`21/22` `mv_v2`, `22/22` `em_v2`, `0.00 pp`) |

Canonical report: [`expt_v1/results/RESULTS_exp13_v5_frontier_eval.md`](expt_v1/results/RESULTS_exp13_v5_frontier_eval.md). Summary JSON: [`expt_v1/results/exp13_summary.json`](expt_v1/results/exp13_summary.json). Dual-family QA reconciliation: [`expt_v1/qa/QA_RECONCILIATION_12-29-2026.md`](expt_v1/qa/QA_RECONCILIATION_12-29-2026.md).

**Companion Google Doc (12-29-2026):** <https://docs.google.com/document/d/1NeeI1e_hxXlgHIR7XnevfhIgBL_q_AecLArc890Gz-M/edit>

**TLDR-end:** [putnam-axiom: exp13-v5-frontier-eval] Prospective pre-registered evaluation (`138/138` recovered slots across `172` saved records, `$0.00` spend, `data/` and `src/` untouched) on the frozen `23`-template `Variations_v5` constant/significant panel (`22/23` strictly parameter-unseen) yields **`NULL_OR_SATURATED_CONSTANT_PERTURBATION`** — no observed drop (`0.00 pp` median/mean `mv_v2`, `0/3` Holm-significant, `0/69` discordant model-pairs `p=1.0000`; `23/23` on both splits under `em_v2`).
