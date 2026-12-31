# Experiment 16 protocol • 12-30-2026

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/16_heldout_variable_variations_frontier_eval_start_30Dec2026/PROTOCOL.md>

**TLDR:** Locked execution contract for the 24-pair held-out variable-variation evaluation. Matches `PREREG.md`. No gold-key edits.

## Locked inputs

- Panel builder: `expt_v1/scripts/build_heldout_panel.py`
- Tasks: `expt_v1/data/tasks_48_heldout.jsonl` SHA-256 `5385cb0255829ffccac0adf14593b05d06ff22a8f256bc9058a684dc4e5119d7`
- Prompt source: `experiments/02_frontier_models_original_vs_variations_nov2026/data/fewshot.json`
- Grader: `src/lm_evaluation_harness/tasks/putnam_axiom/utils.py`

## Locked models

| Role | Model | Thinking effort | Route |
|---|---|---|---|
| Solver | `claude-opus-5-5` | high | Stanford Claude `~/.claude-su` |
| Solver | `gpt-6-astra` | high | personal Codex `~/.codex` |
| Rule 43 Seat B | `claude-fable-5-1` | max | re-probe only; still credit-gated |

## Abort rules

- Stop a route if it requests paid credits or keys.
- Do not substitute Fable, Gemini, or personal Claude.
- Do not write `data/` or `src/`.
- Keep every declared slot in the denominator.

## Commands

```bash
python3 experiments/16_heldout_variable_variations_frontier_eval_start_30Dec2026/expt_v1/scripts/build_heldout_panel.py
python3 experiments/16_heldout_variable_variations_frontier_eval_start_30Dec2026/expt_v1/scripts/run_heldout_eval.py --parallel-models --concurrency 4
python3 experiments/16_heldout_variable_variations_frontier_eval_start_30Dec2026/expt_v1/scripts/score_and_analyze_exp16.py
```
