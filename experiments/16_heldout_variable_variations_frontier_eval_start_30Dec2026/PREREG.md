# Held-out variable variations of matched Putnam pairs • 12-30-2026

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/16_heldout_variable_variations_frontier_eval_start_30Dec2026/PREREG.md>

**TLDR:** Freeze a 24-pair held-out test of current frontier models on released snapshot-1 variable variations that Experiment 13 did not cover. No model responses exist at freeze.

## Why this test

Experiment 13 found no original-minus-variation drop on 23 selected constant or significant templates. That panel is small and near ceiling. The Wave 3 readiness verdict named the outstanding `claude-fable-5-1` (max) review as the first blocker. A 12-31-2026 00:04 CST re-probe still returned `Usage credits are required for this model.` This experiment is the next scientific test that does not edit gold keys.

The 24 pairs are released Variations v4 snapshot-1 items. They have been public since 2025, so this is a held-out template test, not an unseen-parameter test.

## Frozen panel

Selection, using only released files and the Experiment 13 manifest:

1. Start from the 100 matched originals in `experiments/02_frontier_models_original_vs_variations_nov2026/data/tasks.jsonl.gz`.
2. Drop the 23 Experiment 13 templates and the 14 Experiment 13 excluded templates.
3. Keep snapshot-1 variations with a boxed key on both sides.
4. Drop pairs whose problem texts have `difflib.SequenceMatcher` ratio `>= 0.95`, and drop identical whitespace-normalized texts.
5. Rank remaining identifiers by SHA-256 of `exp16_heldout_matched_20261231:<pair_id>` and take the first 24.

Frozen identifiers, in hash order:

`2013_B6`, `1965_A1`, `1939_5`, `1993_B2`, `2023_B2`, `1971_B4`, `1947_11`, `2023_A3`, `2023_A2`, `2016_A1`, `2017_B2`, `1948_11`, `1969_B5`, `2019_A2`, `1971_A5`, `2023_B3`, `2014_B5`, `2016_A2`, `1965_A2`, `1946_5`, `2021_A5`, `1967_A3`, `1948_2`, `2023_B1`.

Pinned `tasks_48_heldout.jsonl` SHA-256: `5385cb0255829ffccac0adf14593b05d06ff22a8f256bc9058a684dc4e5119d7`.

Source hashes:

- `data/Putnam_AXIOM_Original_v3.json`: `b763cba941864a53557d603634dd519f2f9edb9eda342fe9cf4826b67da3d00b`
- `data/Putnam-AXIOM_Variations_v4/test.json`: `76c46b3626a8e8c4f09ad3431dc3add7a1e4a4a467064226ebfc0fe957dae96f`
- matched-100 `tasks.jsonl.gz`: `6aeab1547d33bb6054c4fc0c8ce4084c06dce50a15663c0b618d5c196cf6f956`
- few-shot file: `33426deabdfb2d98d5e51ffdab8e2a0b59b079bd5743a5b6a7e0b5d3144f8d42`

No expansion after seeing scores. The unused 18 clean pairs stay unused.

## Models, prompts, decoding

Two models, included subscriptions, `$0.00` paid API spend, paid keys unset:

1. `claude-opus-5-5`, thinking effort `high`, via Stanford Claude (`CLAUDE_CONFIG_DIR=$HOME/.claude-su`), `claude --dangerously-skip-permissions -p --model claude-opus-5-5 --effort high --tools "" --no-session-persistence --output-format json`. Personal Claude stays on hold. Vals Claude is not used.
2. `gpt-6-astra`, thinking effort `high`, via personal Codex (`CODEX_HOME=$HOME/.codex`), `codex exec --dangerously-bypass-approvals-and-sandbox --skip-git-repo-check -C <empty /tmp dir> -m gpt-6-astra -c model_reasoning_effort="high" --json`. Verify `turn_context` model and effort.

Gemini is not called. `claude-fable-5-1` is not substituted.

Prompt: the Experiment 02 / Experiment 13 four-shot Putnam-AXIOM prompt (`DESC` + `fewshot.json` + `Problem:` + problem + `Solution:`). Codex receives the prefix `Answer directly in a single response with no tool calls, file reads, or shell commands.` Single turn, no tools. Temperature and other decoding knobs are the CLI defaults for these subscriptions; they are recorded from logs when present, otherwise `default (unset)`.

One attempt per task. Retry at most once only on empty transport failure. Timeouts, tool use, missing boxes and remaining failures score 0 and stay in the 24-pair denominator. 48 tasks × 2 models = 96 declared slots.

## Scoring and hypotheses

Primary grader: production `mv_v2` (`score_math_verify(..., require_boxed=True)`). Secondary: `em_v2`. Released K0 keys only. Seat A verdicts may be reported as a sensitivity table and cannot change the primary score. `data/` stays untouched.

Gap for model `m`: original accuracy minus variation accuracy on the 24 pairs, in percentage points.

**H16a (primary, K=2):** for each model, exact two-sided McNemar test on discordant pairs. Holm-Bonferroni across the two models at family-wise α = 0.05. Uncertainty: 10,000-draw paired bootstrap 95% interval, seed `20261231`.

Decision:

- `HELDOUT_GAP_CONFIRMED`: at least one model has drop `> 0` and Holm `p < 0.05`.
- `NULL_OR_SATURATED_HELDOUT`: neither model reaches Holm `p < 0.05` with a positive drop, and both absolute drops are `<= 5.0` points.
- `MIXED_OR_UNDERPOWERED`: every other outcome.

**H16b (descriptive):** report `em_v2` agreement and list every discordant pair. No extra confirmatory family.

**H16c (descriptive):** if Experiment 12 Seat A reviewed a variation key on this panel, recompute the drop after substituting only Seat A `ACCEPT` keys. Label this sensitivity, not a corrected score.

No optional stopping. No post-hoc panel change. Power is limited: with 24 pairs, only large gaps are reliably detectable.

## ICML 2027 p-hacking form

Did you pre-register hypotheses and the analysis plan before collecting the new model evaluation data? **Yes** (this repository freeze, before any Experiment 16 model call). Earlier Experiments 11, 12 and 15 re-scored archived outputs. Experiment 13 collected a different 23-template panel. This freeze covers only Experiment 16. No anonymous public registration URL is claimed.
