# Experiment 13 — Clean Unseen `Variations_v5` Constant-Perturbation Candidate & Frontier Evaluation (12-29-2026)

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/README.md>

**TLDR:** Constructs an unpromoted, `100%` deterministically oracle-verified, unseen (`seed = exp13_v5_unseen_20261229`) `Variations_v5` constant/significant candidate covering all `23` clean-Original, numerically answer-changing Putnam templates (`14/23` fixing `src/variations/` formula, LaTeX, or variable-collision bugs; `0` overlap with `Variations_v4`; `0` unallowed `src/variation_guard.py` failures; `46/46` `mv_v2` gold self-parse PASS; `data/` and `src/` strictly untouched), then prospectively evaluates `3` frontier reasoning models (`claude-opus-5-5` `high`, `gpt-6-astra` `high`, `gemini-4-carbon-high` `high`) under a pre-registered protocol (`PREREG.md`) to measure the true unconfounded Original-vs-Variation reasoning gap (`$0.00` paid API spend).

- **Pre-registration:** [`PREREG.md`](PREREG.md)
- **Frozen protocol:** [`PROTOCOL.md`](PROTOCOL.md)
- **Live results:** [`results.md`](results.md)
- **Checkpoint:** [`CKPT_exp13_v5_frontier_eval.md`](CKPT_exp13_v5_frontier_eval.md)
- **Candidate data (unpromoted; `data/` & `src/` untouched):** [`expt_v1/data/manifest_exp13_v5_candidate.json`](expt_v1/data/manifest_exp13_v5_candidate.json), [`expt_v1/data/tasks_46_v5_candidate.jsonl`](expt_v1/data/tasks_46_v5_candidate.jsonl)
- **Scripts:** [`expt_v1/scripts/build_and_verify_v5_candidate.py`](expt_v1/scripts/build_and_verify_v5_candidate.py), [`expt_v1/scripts/run_v5_frontier_eval.py`](expt_v1/scripts/run_v5_frontier_eval.py), [`expt_v1/scripts/score_and_analyze_exp13.py`](expt_v1/scripts/score_and_analyze_exp13.py)
- **Rule 43 boundary:** All candidate benchmark files live strictly inside `experiments/13_.../expt_v1/data/`. Released `data/` and `src/` remain `0` bytes modified until both Trigger Rule 43 seats (`gpt-6-astra` `ultra` and `claude-fable-5-1` `max`) and Brando approve any `v5` release.
