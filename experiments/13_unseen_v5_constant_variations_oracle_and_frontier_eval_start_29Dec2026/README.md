# Experiment 13 — Clean Unseen `Variations_v5` Constant-Perturbation Candidate & Frontier Evaluation (12-29-2026)

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/README.md>

**TLDR:** Constructs an unpromoted, deterministically checked (`seed = exp13_v5_unseen_20261229`) `Variations_v5` constant/significant candidate on a frozen, selected `23`-template clean-Original, numerically answer-changing Putnam panel (`14/23` fixing `src/variations/` formula, LaTeX, or variable-collision bugs; `0/23` exact normalized text overlap with `Variations_v4`, `22/23` strictly parameter-unseen after post-QA disclosure of `2018_A3` mathematical reuse from `v4` sets 1–2; `2015_A2` omitted; `0` unallowed `src/variation_guard.py` failures; `46/46` `mv_v2` gold self-parse PASS; `data/` and `src/` strictly untouched), then prospectively evaluates `3` frontier reasoning models (`claude-opus-5-5`, `gpt-6-astra`, `gemini-4-carbon-high`, all at `Thinking effort: high`; deterministic verification `n/a (code)`) under a pre-registered protocol (`PREREG.md` @ `0d184d3`, `$0.00` paid API spend).

- **Thinking effort:** Deterministic checks & scoring `n/a (code)`; frontier models under test: `claude-opus-5-5` (`high`), `gpt-6-astra` (`high`), `gemini-4-carbon-high` (`high`).
- **Pre-registration:** [`PREREG.md`](PREREG.md)
- **Frozen protocol:** [`PROTOCOL.md`](PROTOCOL.md)
- **Live results:** [`results.md`](results.md)
- **Dual-family QA reconciliation:** [`expt_v1/qa/QA_RECONCILIATION_12-29-2026.md`](expt_v1/qa/QA_RECONCILIATION_12-29-2026.md)
- **Checkpoint:** [`CKPT_exp13_v5_frontier_eval.md`](CKPT_exp13_v5_frontier_eval.md)
- **Candidate data (unpromoted; `data/` & `src/` untouched):** [`expt_v1/data/manifest_exp13_v5_candidate.json`](expt_v1/data/manifest_exp13_v5_candidate.json), [`expt_v1/data/tasks_46_v5_candidate.jsonl`](expt_v1/data/tasks_46_v5_candidate.jsonl)
- **Scripts:** [`expt_v1/scripts/build_and_verify_v5_candidate.py`](expt_v1/scripts/build_and_verify_v5_candidate.py), [`expt_v1/scripts/run_v5_frontier_eval.py`](expt_v1/scripts/run_v5_frontier_eval.py), [`expt_v1/scripts/score_and_analyze_exp13.py`](expt_v1/scripts/score_and_analyze_exp13.py)
- **Rule 43 boundary:** All candidate benchmark files live strictly inside `experiments/13_.../expt_v1/data/`. Released `data/` and `src/` remain `0` bytes modified until both Trigger Rule 43 seats (`gpt-6-astra` `ultra` and `claude-fable-5-1` `max`) and Brando approve any `v5` release.
