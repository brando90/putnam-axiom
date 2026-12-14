# Experiment 07 Mega QA Reconciliation (12-14-2026)

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/07_lm_harness_rylan_math_verify_and_reasoning_replay_start_12Dec2026/qa/RECONCILIATION_14Dec2026.md>

**TLDR:** Two rounds of independent `mega_qa_runner.py` reviews across `agy` (`gemini-4-neon-xhigh`, `gemini-4-carbon-high`) and `codex` (`gpt-6-astra` `ultra`) confirmed all numerical tables, SHA-256 digests, bootstrap CIs, McNemar p-values, rank correlations, untouched benchmark data, and `0` remaining credentials, and caught 19 concrete scorer/doc edge cases; every confirmed finding has been fixed and deterministically verified (`50 passed, 1 pre-existing skip, 0 failed`, `0/3,000` `em_v1` disagreements). Official 4-seat status remains **`INCOMPLETE` (`2/4` seats `ok` in Round 2; missing: `claude` CLI [5-hour limit until 1:30pm PST] and `cursor-grok` [900s timeout]; only Brando can waive or re-run after 1:30pm PST)**.

## Four-Seat Status Table (`mega_qa_runner.py`)

| Seat | Round 1 (`f8fe372`, `--timeout 600`) | Round 2 (`931291f`, `--timeout 900`) | Notes |
|---|---|---|---|
| `agy` (Google Gemini) | `gemini-4-neon-xhigh` (`1.5.30`): `timeout` at `600.5s` (17.8 KB full review captured in `round1_f8fe372_collated.md`) | `gemini-4-carbon-high` (`1.5.30`): **`ok`**, `DO-NOT-MERGE` (`784.7s`) | All Round-1 & Round-2 findings fixed & verified. |
| `claude` (Anthropic Claude Code) | `opus` `max` (`2.1.347`, `.claude-su`): `crash` (`exit 1`, 5h limit resets `1:30pm PST`) | `opus` `max` (`2.1.347`, `.claude-su`): `crash` (`exit 1`, 5h limit resets `1:30pm PST`) | Missing seat (`.claude-vals` also at 5h limit until `2:40pm PST`; SNAP & local `.claude` unauthenticated). Only Brando can waive or re-run after `1:30pm PST`. |
| `codex` (OpenAI Codex) | `gpt-6-astra` `ultra` (`0.177.4`, `.codex`): **`ok`**, `DO-NOT-MERGE` (`272.0s`) | `gpt-6-astra` `ultra` (`0.177.4`, `.codex`): **`ok`**, `DO-NOT-MERGE` (`270.5s`) | All Round-1 & Round-2 findings fixed & verified. |
| `cursor-grok` (xAI Grok via Cursor `agent`) | `grok-4.7-xhigh` (`2026.12.14-b001b4d`): `timeout` at `600.7s` (`0B`) | `grok-4.7-xhigh` `--mode plan`: `timeout` at `900.5s` (`0B`) | Missing seat (timed out in headless print mode on full repo snapshot). Only Brando can waive or re-run. |

## Deduplicated Findings and Verified Resolutions

### Round 1 (`f8fe372` -> fixed in `931291f`)

1. **Chained equalities rejected as `[invalidanswer]`** (`agy` Blocker 1): Replaced raw `parse_latex("A=B=C")` with `_split_top_level(..., "=")` + pairwise `_has_contradictory_chain`.
2. **Contradictory conjunctions/symbolic equalities bypassed** (`agy` Blocker 2, `codex` Major 1): Added recursive `sympy.And` traversal and constant-difference symbolic contradiction check (`not diff.free_symbols and diff.is_number and diff != 0`) using `SympyBoolean = BooleanAtom`.
3. **Comma-separated `is_equiv` false positives (`1,3` vs `1,2`, `1,2` vs `1`)** (`codex` Major 2): Added top-level and matching-parenthesis elementwise comma splitting in `is_equiv`. Fixed 1 archived `astra62` Variation FP (`72.0% -> 71.0%`).
4. **Frozen Experiment 02/03 `pax_utils.py` mutated in-place** (`agy` Major 2): Reverted `experiments/02_frontier_models_original_vs_variations_nov2026/code/pax_utils.py` to `bd15a79` and added `test_frozen_exp02_pax_utils_untouched`.
5. **`strip_thinking_trace` leaked rejected pre-`</think>` guesses** (`agy` Blocker 3, `codex` Major 4): Tightened `has_answer_after` and restricted pre-`</think>` recovery.
6. **`last_boxed_only_string` whitespace (`\fbox {7}`), prose `\boxed format.`, `\boxed\frac{1}{2}`, escaped `\{`** (`agy` Major 3, `codex` Major 3): Rewrote scanner with reverse regex iteration and `_is_escaped` brace matching.
7. **`src/util.py` regex & timeout parity, `timeout` signal restoration & thread safety, multi-word units (`5 square meters`), trailing operators (`1^+`, `1\cdot`, `1,`)** (`agy` Majors 1, 4, 5; `codex` Minor 1): Fixed across all 4 canonical `src/` modules.
8. **Report wording, `\path{}` wrapping, `guard.txt` & common-random-number bootstrap CIs** (`agy` Minors 1–3, `codex` Minor 2): Fixed across reports, `run_rylan_harness_replay.py`, and `.tex`.

### Round 2 (`931291f` -> fixed in final commit)

1. **`math-verify` default `units=True` truncated `1947_11` `\boxed{a + b + c + d}` to `['a + b +']`** (`codex` Major 1): Configured `NormalizationConfig(basic_latex=True, units=False, malformed_operators=True, nits=True, boxed="all", equations=False)` in `LatexExtractionConfig` across all 4 `src/` modules. Recovered `+1 pp` on `mv_v2` Original across 8 models (`claude-fable-5-2` `92.0/80.0`, `gemini-4-argon-high` `91.0/80.0`, etc.) while rejecting `\boxed{a + b + q + d}`.
2. **`_has_contradictory_chain` false rejection on `x=1, y=2`, `S=a+1=3`, `0.1+0.2=0.3`, and missed `x=1 \land x=2`** (`agy` Blocker 1, `codex` Majors 2 & 5): Split clauses on top-level `,`/`;`/`\text{and}` before checking chained `=`; added `1e-9` float-roundoff guard `_is_nonzero_constant_diff`; added `\land`/`\wedge` and `sympy.And` variable-assignment contradiction check.
3. **Raw `"a "`/`"an "` substitution corrupted 10/522 Original and 5/500 Variation gold answers; skipped post-space `\text{ m}`/`\text{ and }`; `\left(...\right)` tuple asymmetry** (`agy` Major 2): Replaced raw `"a "`/`"an "` `.replace` with `(?<![a-zA-Z\\])(?:an|a)\s+(?=[a-zA-Z]{2,})`, re-applied post-space `\text{and}`/`\text{m}` substitutions, and added `\left(...\right)` support in `_strip_outer_parens`.
4. **Interleaved `<think>...</think>` wiped earlier boxed answer; `\boxed{5}. No, that is wrong.</think>` leaked** (`agy` Major 1, `codex` Major 3): Strip matched `<think>...</think>` pairs first; restrict unmatched `</think>` answer-first fallback strictly to standalone boxed-only prefixes (`re.fullmatch(r"[\s\$.,;:!]*", remainder)`).
5. **Truncated `\boxed{7` fell back to earlier `\boxed{5}`; `\boxed 5!`, `\boxed (x+1)`, `\boxed \pi/2`, `\boxed \sin(x)`, and prose `\boxed -style` / `\boxed a`** (`agy` Major 3, `codex` Major 4): Return `None` on unclosed `{`, preserve `!` and `)`, capture math-mode macro expressions, and reject prose tokens outside `$ ... $`.
6. **Outer `ITIMER_REAL` deadline preservation, duplicate defs in `src/util.py`, `guard.txt` temp-file validation, and `CKPT` scope update** (`agy` Minors 1–2, `codex` Minors 6–8): All fixed and verified (`50 passed, 1 pre-existing skip, 0 failed`).

## Raw Receipts

- [`PROMPT_14Dec2026.md`](PROMPT_14Dec2026.md) & [`round1_f8fe372_collated.md`](round1_f8fe372_collated.md) / [`round1_f8fe372_summary.json`](round1_f8fe372_summary.json)
- [`PROMPT_round2_14Dec2026.md`](PROMPT_round2_14Dec2026.md) & [`round2_931291f_collated.md`](round2_931291f_collated.md) / [`round2_931291f_summary.json`](round2_931291f_summary.json)
