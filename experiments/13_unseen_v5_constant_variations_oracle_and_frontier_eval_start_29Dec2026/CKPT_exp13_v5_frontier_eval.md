# Checkpoint: Experiment 13 — Clean Unseen `Variations_v5` Constant-Perturbation Candidate & Frontier Evaluation

- **Created:** 12-29-2026 13:02 CST
- **Last updated:** 12-29-2026 14:12 CST
- **Canonical repo path:** `/Users/brandomiranda/putnam-axiom`
- **Task & cleanup owner:** Antigravity conversation `081fe791-7fe8-483d-8707-fd68c2df57dc`
- **Current state:** `COMPLETE & DUAL-QA RECONCILED (138/138 recovered single-call frontier slots across 172 saved records [34 pre-reset 5h-quota fails on vals-claude, >= 206 CLI invocations], 0 unresolved failures after recovery, 0 observed tool calls, $0.00 paid spend; H13a verdict: NULL_OR_SATURATED_CONSTANT_PERTURBATION [no observed drop on frozen 23-pair panel & 22-pair strictly parameter-unseen subset]; data/ & src/ untouched)`
- **Notifier:** Antigravity conversation `081fe791-7fe8-483d-8707-fd68c2df57dc` (`[RUN DONE]` email To `brando.science@gmail.com` ONLY, no Cc/Bcc).

## Account & Round-Robin Routing Receipt (`$0.00` Paid API Spend)

- `vals-claude` (`~/.claude-vals`): `claude-opus-5-5` at `Thinking effort: high` — `80` saved records (`46` successes + `34` pre-reset 5-hour quota failures before `1:40 PM CST`; `0` unresolved failures after recovery; `0` tool calls via `--tools ""`, `1` turn, `modelUsage` verified `claude-opus-5-5`; note CLI loaded local `~/agents-config/INDEX_RULES.md` context around the canonical 4-shot math prompt body). Initial pre-reset policy: `6/23` vs `6/23` (`0.00 pp`); recovered: `22/23` vs `22/23` `mv_v2` (`23/23` `em_v2`, `0.00 pp`). `personal-claude` (`~/.claude`) strictly excluded on hold (`0` calls).
- `personal-codex` (`~/.codex`): `gpt-6-astra` at `Thinking effort: high` — `46` saved records (`46/46` initial successes, `0` fails, `0` observed tool-call events verified across all `46/46` rollouts by independent Codex QA, `1` turn, rollout `turn_context` verified `model=gpt-6-astra`, `effort=high`).
- `personal-google-agy` (`agy`): `gemini-4-carbon-high` at `Thinking effort: high` — `46` saved records (`46/46` initial successes, `0` fails, `0` observed tool calls, `num_turns == 1` verified across `46/46` calls; `--new-project` never used).
- Dual-family read-only QA (`expt_v1/qa/QA_RECONCILIATION_12-29-2026.md`): `personal-codex` (`gpt-6-astra`, `high`, `$0.00`) + `personal-google-agy` (`gemini-4-carbon-high`, `high`, `$0.00`). All verified Major & Minor findings reconciled.

## Exact Resume Command

```bash
cd ~/putnam-axiom
~/.local/bin/python3.12 experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/expt_v1/scripts/run_v5_frontier_eval.py --models all --concurrency 4
~/.local/bin/uv run --python ~/.local/bin/python3.12 --with sympy==1.14.0 --with "antlr4-python3-runtime==4.11" --with "math-verify[antlr4_11_0]" --with numpy --with scipy python experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/expt_v1/scripts/score_and_analyze_exp13.py
```
