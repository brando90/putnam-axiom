# Folder 13 — PROTOCOL (LOCKED before any frontier model call)

See [`PREREG.md`](PREREG.md) for the locked confirmatory hypotheses (`H13a`, `H13b`, `H13c`), multiple-comparison correction (Holm-Bonferroni across $K=3$ models), and OSF/AsPredicted draft.

## Locked Execution Contract

- **Frozen input manifest:** `expt_v1/data/tasks_46_v5_candidate.jsonl` (`SHA-256: ff4b5406240912500c9763efc0f4747c90aa9b0a10dca9b9196eaede383dc5d8`), containing `23` matched `(O:<id>, V5:<id>)` pairs = `46` tasks.
- **Exhaustive 37-template partition:** Of all `37` constant/significant templates in `Putnam-AXIOM_Variations_v4`, `23` are included (`100%` of clean-Original, numerically answer-changing templates), `5` are excluded because the released Original problem itself is ill-posed/typo'd (`1947_2`, `1950_9`, `1975_B5`, `2018_B6`, `2021_B6`), `8` are excluded because the boxed answer is invariant to the perturbed constant (`1947_10`, `1955_1`, `1957_5`, `1957_8`, `1958_3`, `1990_B1`, `2013_B1`, `2015_A2`), and `1` (`1968_B1`) is excluded as a non-numeric symbolic probability identity.
- **Models & Thinking Efforts (`138` total single-call inferences, `$0.00` paid API spend):**
  1. `claude-opus-5-5` | `Thinking effort: high` | `vals-claude` (`~/.claude-vals`, `--tools ""`, `ANTHROPIC_API_KEY` unset)
  2. `gpt-6-astra` | `Thinking effort: high` | `personal-codex` (`~/.codex`, `codex exec` in empty `/tmp` dir, `OPENAI_API_KEY` unset, verified in `turn_context`)
  3. `gemini-4-carbon-high` | `Thinking effort: high` | `agy` (`--disable-slash-commands --model gemini-4-carbon-high --effort high`, in empty read-only `/tmp` dir, `num_turns == 1` asserted; never `--new-project`)
- **Prompt:** Exact `lm-eval-harness` `putnam_axiom` 4-shot prompt (`DESC` + `fewshot.json` + problem) from `experiments/02_frontier_models_original_vs_variations_nov2026/code/run_eval.py`.
- **Grader & Bootstrap:** Production `mv_v2` (`score_math_verify(..., require_boxed=True)`, primary) and `em_v2` (`process_results` `exact_match`, secondary); `10,000`-draw paired bootstrap (`seed = 20261229`); exact two-sided McNemar test with Holm-Bonferroni correction across $K = 3$ models.
- **Estimated wall-clock:** `~12–18 mins` running all `3` model families concurrently (`4` workers per model).
- **Hard boundaries:** `0` bytes changed in `data/` or `src/`; `$0.00` paid API spend; `0` calls to `personal-claude` (`~/.claude`, on hold); all failures/timeouts/missing boxes retained as `0` in the `N = 23` denominator.

## Post-Run Dual-Family QA Disclosures (12-29-2026, Preserving Frozen `0d184d3` Contract)

1. **`2015_A2` exclusion (Codex QA M2):** The locked partition above excluded `2015_A2` assuming `src/variations/putnam2015.py` enforced `gcd(num, 6) = 1`; QA confirmed `putnam2015.py` does not enforce that restriction (`a_10 -> 7`, `a_15 -> 13`), so Experiment 13 is reported as a **frozen, selected `23`-template constant/significant panel** rather than an exhaustive partition.
2. **`2018_A3` mathematical instance overlap (Codex QA M1):** `build_and_verify_v5_candidate.py` checked whitespace-normalized string overlap (`0/23`), missing that `Variations_v4` snapshots 1–2 already contained the same `n = 10` (`-480/49`) instance under different variable names. Thus `22/23` pairs are strictly parameter-unseen; a post-hoc `n = 22` sensitivity row is reported in `RESULTS_exp13_v5_frontier_eval.md`.
3. **Attempt ledger & recovery (Codex QA M4):** `vals-claude` hit its 5-hour quota limit after `12/46` slots (`34` quota-limit failure records logged before the `1:40 PM CST` reset; `172` total saved records across all `3` models, `>= 206` CLI invocations under the 2-attempt runner loop). Both `claude-opus-5-5`'s strict initial pre-reset score (`6/23` vs. `6/23`, `0.00 pp`) and post-reset recovered score (`22/23` vs. `22/23`, `0.00 pp`) are reported explicitly.
4. **McNemar power & CLI context (Codex QA M5–M6):** Exact two-sided McNemar `80%` power at `N = 23` requires `~32.20 pp` unadjusted (`~36.79 pp` at Holm `alpha = 0.05/3`); Codex ran with `--dangerously-bypass-approvals-and-sandbox` (all `46/46` rollouts independently verified `0` tool-call events), Gemini logged `num_turns == 1` (`46/46`), and Claude ran with `--tools ""` while loading local global agent rules (`~/agents-config/INDEX_RULES.md`) around the canonical 4-shot prompt body.
