# Experiment 13 Live Results: Clean Unseen `Variations_v5` Constant-Perturbation Candidate & Frontier Evaluation

**Status:** PRE-REGISTERED & FROZEN (started 12-29-2026 13:02 CST; `0/138` model calls executed yet)
**Last updated:** 12-29-2026 13:02 CST
**Predicted vs actual time:** predicted `18 mins (± 8 mins)` for `138` concurrent single-call frontier evaluations + grading + report.
**Thinking effort:** Candidate construction & deterministic oracles `n/a (code)`; frontier models under test: `claude-opus-5-5` (`high`), `gpt-6-astra` (`high`), `gemini-4-carbon-high` (`high`).

| Phase / Metric | Thinking effort | Status | Verified Measurement |
|---|---|---|---|
| Phase 1: `23`-pair (`46`-task) unseen `v5` candidate & deterministic oracles | `n/a (code)` | `DONE` | `23/23` SymPy/LP/BFS/`isqrt` oracle PASS; `46/46` `mv_v2` self-parse PASS; `23/23` `mv_v2` orig-vs-var separated (`1985_B5` underflow trap caught & fixed); `0` unallowed `variation_guard` failures; `14/23` `src/variations/` bugs fixed in candidate; `data/` & `src/` `0` bytes touched |
| Phase 2: Pre-registration (`PREREG.md`) & manifest commit | `n/a (code)` | `DONE` | `SHA-256 ff4b5406240912500c9763efc0f4747c90aa9b0a10dca9b9196eaede383dc5d8` frozen before model calls |
| Phase 3a: `claude-opus-5-5` (`high`, `vals-claude`) | `high` | `PENDING` | `0/46` calls |
| Phase 3b: `gpt-6-astra` (`high`, `personal-codex`) | `high` | `PENDING` | `0/46` calls |
| Phase 3c: `gemini-4-carbon-high` (`high`, `agy`) | `high` | `PENDING` | `0/46` calls |
| Phase 4: `mv_v2` / `em_v2` scoring, McNemar + Holm-Bonferroni & discordance audit | `n/a (code)` | `PENDING` | Awaits Phase 3 |

**TLDR-end:** [putnam-axiom: exp13-v5-frontier-eval] Frozen and pre-registered (`PREREG.md`) `23`-pair (`46`-task) deterministically oracle-verified unseen `Variations_v5` constant/significant candidate (`0` `variation_guard` failures, `14/23` `src/variations/` bugs fixed in candidate, `data/` and `src/` untouched); launching `138` frontier single-call evaluations across `claude-opus-5-5` (`high`), `gpt-6-astra` (`high`), and `gemini-4-carbon-high` (`high`) at `$0.00` cash spend.
