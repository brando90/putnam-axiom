# Folder 12 — PROTOCOL (LOCKED before any expensive run)

This file freezes the protocol before any large language model (LLM) budget-spending or subscription-consuming verification run begins. It is written PRIOR to seeing any cross-family audit results. Any deviation observed during execution is documented in `RESULTS_rule43_draft_key_verification.md`, not by silently altering this contract.

## Scientific question (locked)

1. **Primary benchmark-reference validity question (H12a):** Among the `130` draft answer-key edits (`37` Originals in `Putnam_AXIOM_Original_v3.json` and `93` Functional Variations across `24` template groups in `Putnam-AXIOM_Variations_v4/test.json`) introduced on `origin/audit/dataset-key-text-fixes-2026-12-10` (`9ce5bf2`, originally adjudicated and patched by `claude-opus-5-5` without strongest opposite-family `gpt-6-astra` `ultra` or strongest Anthropic `claude-fable-5-1` `max` review), plus the `5` Experiment 09 `K2` Original patches, what fraction pass independent strongest-model mathematical verification (`ACCEPT` vs. `ACCEPT_WITH_CONVENTION_CAVEAT` vs. `REJECT_*`), particularly on the `64` text-unchanged comparable slots (`19` Originals + `45` Variations; `1` Original + `9` Variations in the matched-100 panel)?
2. **Downstream Experiment 11 sensitivity question (H12b & H12c):** When Experiment 11's fixed response archive (`15` models on `200` matched-100 slots; `7` models on all `522` Originals + `500` Variations = `10,154` slot-rows) is re-scored on comparable (`text_same == 1`) slots using **only verified-accepted key edits**:
   - **H12b (Rank Stability):** Does rank correlation (`Spearman`) remain `>= 0.95` on all four panel-splits?
   - **H12c (Matched-Pair Drop Survival vs. Collapse):** Does the matched-pair Original-minus-Variation median drop (`10.77` percentage points [pp] under released `K0` keys vs. `0.00 pp` under unreviewed `K1` draft keys across the `65` text-unchanged pairs) remain collapsed (`median <= 2.0 pp` and `0/15` models with paired 95% bootstrap confidence interval [CI] lower bound `> 0`), or does stripping rejected draft edits restore a statistically positive reasoning drop?

## Locked parameters

- **Pinned repository inputs:**
  - `K0` (released benchmark): `origin/main` at `0c4e988` (`data/Putnam_AXIOM_Original_v3.json`, `data/Putnam-AXIOM_Variations_v4/test.json` — identical `data/` blobs to `9cf2872`).
  - `K1` (audit-branch draft): `origin/audit/dataset-key-text-fixes-2026-12-10` at `9ce5bf2` (`37` Originals + `93` Variations where `lastbox(K1_solution) != lastbox(K0_solution)`).
  - `K2` (Experiment 09 proposals overlay): `K1` plus the `5` proposed Original patches (`1940_3`, `1947_12`, `2022_B1`, `1962_11`, `1938_13`) in `9ce5bf2:experiments/09_lean4_statement_and_key_verification_522_originals_100_templates_start_17Dec2026/expt_v1/proposals/patches.json`.
- **Declared verification manifest:** `130` primary `K1` items (`37` Originals + `93` Variations across `24` template groups) + `5` `K2` Original overlay items = `135` item cells partitioned into `8` fixed blind packets (`orig_b1`..`orig_b4`, `var_b1`..`var_b4`). Every single cell (`135/135`) must receive an explicit structured verdict; failures or missing items remain in the denominator (`130` for `K1`, `5` for `K2`).
- **Blindness / anti-circularity:** Verification packets include ONLY `K0` problem text, `K0` boxed key, `K0` stored solution, `K1` (or `K2`) problem text, `K1` (or `K2`) boxed key, `K1` (or `K2`) stored solution, `audit_2026-12-10` changelog reason, and deterministic `mv_v2` self-parse metadata. **Zero** archived model outputs or model-consensus counts from Experiment 11 are exposed to the checkers.
- **Trigger Rule 43 producer & checker seats:**
  - **Recorded `K1` draft producer:** `claude-opus-5-5` via Claude Code (`Stanford grant`), recorded in `9ce5bf2:experiments/02_frontier_models_original_vs_variations_nov2026/audit_2026-12-10/changelogs/changelog_{originals,variations}.csv` (`Thinking effort`: not `claude-fable-5-1` `max`).
  - **Seat A (OpenAI opposite-family strongest checker):** `gpt-6-astra` at `Thinking effort: ultra`, executed via `env -u OPENAI_API_KEY -u OPENAI_BASE_URL -u CODEX_API_KEY codex exec --dangerously-bypass-approvals-and-sandbox -m gpt-6-astra -c 'model_reasoning_effort="ultra"'` on `personal-codex` (`~/.codex`, included subscription, `$0.00` cash spend). Runtime model and effort must be verified from `~/.codex/sessions/2026/12/28/rollout-*.jsonl` `turn_context`.
  - **Seat B (Anthropic strongest checker):** `claude-fable-5-1` at `Thinking effort: max`, probed via `clauded-vals` (`~/.claude-vals`) after its `18:40 CST` 5-hour window reset and/or `clauded-su` (`~/.claude-su`) after its `19:10 CST` 5-hour window reset with `ANTHROPIC_API_KEY` unset (`$0.00` cash spend). **Never** invoke `clauded` (`~/.claude`, personal account on Claude hold). Per Hard Rule 8 and Trigger Rule 43, **never** substitute `claude-opus-5-5`, `claude-sonnet-5-5`, or `agy`/Gemini as a Rule 43 Seat B replacement. If `vals-claude` and `stanford-claude` do not grant `claude-fable-5-1` on included subscription without paid credits, record the exact CLI preflight output, report Seat B as `PENDING`, and report `Rule 43 two-family acceptance: 1/2 seats complete (gpt-6-astra ultra complete; claude-fable-5-1 max pending)`.
- **Hard gate on `data/`:** Keep all files under `data/` (`0` bytes changed) strictly untouched regardless of item verdicts.
- **Locked verdict taxonomy (per item):**
  - `k0_status` $\in$ `{K0_VALID, K0_WRONG_KEY, K0_INCOMPLETE_OR_EDGE_CASE, K0_TYPO_OR_MALFORMED_LATEX, K0_AMBIGUOUS_OR_ILL_POSED}`
  - `verdict` $\in$ `{ACCEPT, ACCEPT_WITH_CONVENTION_CAVEAT, REJECT_K0_ALREADY_CORRECT, REJECT_K1_WRONG_OR_INCOMPLETE}`
- **Locked re-scoring key policies (`mv_v2` primary, `em_v2` secondary, `BOOT = 10,000`, `SEED = 20261220` matching Experiment 11):**
  - `K0`: Released `main` keys on comparable slots.
  - `K1_strict`: Substitute `K1` key on comparable (`text_same == 1`) slots **iff** `verdict == "ACCEPT"` (by all completed Rule 43 seats; when Seat B is pending, labeled `Seat-A Astra-Ultra Strict`); otherwise retain `K0`.
  - `K1_lenient`: Substitute `K1` key on comparable (`text_same == 1`) slots **iff** `verdict in {"ACCEPT", "ACCEPT_WITH_CONVENTION_CAVEAT"}`; otherwise retain `K0`.
  - `K1_clean_excl`: Use `K1_lenient`, and **exclude** from the comparable denominator any slot where `verdict == "REJECT_K1_WRONG_OR_INCOMPLETE"` AND `k0_status != "K0_VALID"` (i.e., both `K0` and `K1` are defective on that unchanged question text). For paired drops on the matched-100 panel, retain pairs where both the original and variation remain valid under `K1_clean_excl`.
  - `K1_draft`: Unreviewed `K1` on all comparable slots (must reproduce Experiment 11's `model_summary.csv` and `paired_drop_matched100.json` with `0` discrepancies).
  - `K2_strict` / `K2_lenient`: Analogous rules including the `5` `K2` Original overlay items.
- **Statistical intervals:**
  - Proportion confidence intervals: exact two-sided Clopper-Pearson 95% intervals (`CP95`).
  - Panel A (`A_matched100`): `10,000`-draw paired bootstrap (`seed = 20261220`) over comparable items (accuracies) and retained matched pairs (Original-minus-Variation drop).
  - Panel B (`B_full`): `10,000`-draw template-cluster bootstrap (`seed = 20261220`) resampling the `5` variations of each original template together (primary, matching Experiment 11 post-QA fix), plus row-level paired bootstrap (secondary).

## Scale verification (no further normalization)

- Per-slot `mv_v2` and `em_v2` scores are binary `{0, 1}`. Accuracies and accuracy deltas are reported in percentage points (`0.00` to `100.00`, i.e., mean $\times 100$), matching Experiment 07 and Experiment 11 without secondary rescaling.

## Verified data layout

- `experiments/02_frontier_models_original_vs_variations_nov2026/data/tasks.jsonl.gz`: `1,022` tasks (`522` `orig` with `O:<year>_<id>`, `500` `var` with `V:<000..499>`, `matched100` boolean flag).
- `experiments/11_old_vs_corrected_key_rescoring_of_archived_outputs_start_20Dec2026/expt_v1/results/slot_scores.csv`: `10,154` rows (`15` models $\times$ `200` matched-100 slots = `3,000` rows; `7` full models $\times$ `1,022` slots = `7,154` rows) with columns `panel,model,model_id,thinking_effort,split,key,eligible,key_changed_K1,text_same_K1,key_changed_K2,text_same_K2,mv_K0,mv_K1,mv_K2,em_K0,em_K1,em_K2`.

## Pre-conditions for run

- Isolated worktree `~/.worktrees/putnam-axiom/exp12-rule43-1228` detached at `origin/main` (`0c4e988`); free disk `>= 15 GiB` verified (`29 GiB` free).
- Python 3.12 (`~/.local/bin/python3.12`) via `uv run` with `sympy==1.14.0`, `math-verify==0.9.0`, `antlr4-python3-runtime==4.11.0`, `scipy`, `numpy`, `pytest` (`50 passed, 1 skipped` verified at baseline).
- `personal-codex` (`codexd`, `99%` weekly left) preflighted with `model=gpt-6-astra`, `effort=ultra` verified in `turn_context`; all paid API key environment variables unset (`$0.00` spend).

## Estimated wall-clock

- Manifest & blind packet generation: `~1 min` (CPU).
- Seat A (`gpt-6-astra` `ultra` across `8` packets, `4` concurrent $\times$ `2` waves, plus Python/SymPy checks inside each worker): `~15–22 mins`.
- Seat B (`claude-fable-5-1` `max` subscription probe after `18:40 CST` reset, and `8` packets if entitled): `~1–15 mins`.
- Verified-key CPU re-scoring (`10,154` slot-rows, `10,000`-draw cluster & pair bootstraps) + report + `mega_tech_report.pdf` + QA: `~10–15 mins`.

## Pass/fail / abort rules

- **Preflight pass:** `turn_context` of `codex exec` confirms `model == "gpt-6-astra"` and `effort == "ultra"` (verified `18:08 CST`).
- **Completeness gate:** All `130/130` `K1` items and `5/5` `K2` items must have schema-valid JSON records for every completed seat. Any failed or timed-out packet is retried at most once under the identical model/effort pin; uncompleted items remain in the `130` denominator as `UNRESOLVED` (never dropped).
- **Abort / zero-spend hard stop:** Stop any seat immediately if it requests paid API keys, credit top-ups, or overage billing, or if a profile falls below its `round-robin` reserve; preserve completed receipts and record the blocked seat as `PENDING`. Never modify `data/`.

## Identity / contact crib (verified)

- Owner: Brando Miranda (`brando90`, `brando.science@gmail.com`, `brandojazz@gmail.com`, `brando@vals.ai`, `brando9@stanford.edu`).
- Repository: `brando90/putnam-axiom` (`https://github.com/brando90/putnam-axiom`).
