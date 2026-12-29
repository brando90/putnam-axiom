# Checkpoint: Experiment 13 — Clean Unseen `Variations_v5` Constant-Perturbation Candidate & Frontier Evaluation

- **Created:** 12-29-2026 13:02 CST
- **Last updated:** 12-29-2026 13:02 CST
- **Canonical repo path:** `/Users/brandomiranda/putnam-axiom`
- **Task & cleanup owner:** Antigravity conversation `081fe791-7fe8-483d-8707-fd68c2df57dc`
- **Current state:** `PRE-REGISTERED_AND_FROZEN (0/138 model calls run; ready to launch Phase 3)`
- **Notifier:** Antigravity conversation `081fe791-7fe8-483d-8707-fd68c2df57dc` (`[RUN DONE]` email To `brando.science@gmail.com` ONLY, no Cc/Bcc).

## Account & Round-Robin Routing Plan (`$0.00` Paid API Spend)

- `vals-claude` (`~/.claude-vals`, `98%` 5h / `65%` weekly left): `claude-opus-5-5` at `Thinking effort: high` (`46` single-call no-tool tasks). `personal-claude` (`~/.claude`) strictly excluded on hold.
- `personal-codex` (`~/.codex`, `89%` weekly left; `stanford-codex` reported out of credits in live `12-29-2026` preflight): `gpt-6-astra` at `Thinking effort: high` (`46` single-call empty-sandbox tasks, `turn_context` verified).
- `personal-google-agy` (`agy`): `gemini-4-carbon-high` at `Thinking effort: high` (`46` single-call empty-sandbox tasks, `num_turns == 1` verified; never `--new-project`).

## Exact Resume Command

```bash
cd ~/putnam-axiom
~/.local/bin/python3.12 experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/expt_v1/scripts/run_v5_frontier_eval.py --models all --concurrency 4
~/.local/bin/uv run --python ~/.local/bin/python3.12 --with sympy==1.14.0 --with "antlr4-python3-runtime==4.11" --with "math-verify[antlr4_11_0]" --with numpy --with scipy python experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/expt_v1/scripts/score_and_analyze_exp13.py
```
