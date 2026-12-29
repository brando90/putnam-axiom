# Pre-Registration (PREREG.md): Experiment 13 — Clean Unseen `Variations_v5` Constant-Perturbation Frontier Evaluation (12-29-2026)

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/PREREG.md>
**Frozen before any model call:** `12-29-2026` (committed and pushed to `origin/main` prior to launching any of the `138` frontier model evaluations; `0` model responses generated or inspected at freeze time).
**Pinned candidate manifest SHA-256:** `tasks_46_v5_candidate.jsonl` = `ff4b5406240912500c9763efc0f4747c90aa9b0a10dca9b9196eaede383dc5d8` (`23` matched pairs = `46` tasks, `23/23` deterministically oracle-verified, `46/46` `mv_v2` gold self-parse PASS, `23/23` `mv_v2` orig-vs-var separated, `0` unallowed `src/variation_guard.py` failures).

---

## 1. Scientific Question & Locked Confirmatory Hypotheses

Experiments 11 and 12 proved that on `Variations_v4`'s `65` text-unchanged matched pairs, repairing independently verified variation answer-key bugs collapses the `15`-model median Original-minus-Variation accuracy drop from `10.77` percentage points (pp) to `1.54 pp` (`K1_strict`) / `0.00 pp` (`K1_lenient`), and from `31.25 pp` to `0.00 pp` on the `16` text-unchanged genuine constant-changed pairs. Two major confounds remained untested:
1. **Selection bias (`65/100`):** `35/100` matched pairs (including `7` answer-changing constant templates) were excluded because `Variations_v4` had defective wording or buggy generators.
2. **Pretraining leakage on `Variations_v4`:** `Variations_v4` has been public on Hugging Face since May 2025, so late-2026 frontier models could have memorized `v4`'s specific March-2025 parameter draws.

Experiment 13 eliminates BOTH confounds by evaluating `3` frontier reasoning models from `3` independent labs on **all `23` exhaustive, well-posed, clean-Original, numerically answer-changing constant/significant Putnam templates** paired with **brand-new, strictly unseen (`seed = exp13_v5_unseen_20261229`), `100%` deterministically oracle-verified `Variations_v5` candidate draws** (`14/23` fixing documented `src/variations/` formula/LaTeX/collision bugs inside `experiments/13_.../`; `data/` and `src/` remain `0` bytes untouched).

### Locked Primary & Secondary Hypotheses

- **H13a (Per-Model Paired Original-minus-Variation Drop on Unseen Clean Constant Perturbations — Primary Confirmatory Family, $K = 3$ models):**
  For each model $m \in \{\texttt{claude-opus-5-5 (high)}, \texttt{gpt-6-astra (high)}, \texttt{gemini-4-carbon-high (high)}\}$, test the paired difference $\Delta_m = \text{Acc}_{\text{mv\_v2}}(\text{Orig}_{23}) - \text{Acc}_{\text{mv\_v2}}(\text{VarV5}_{23})$ across all $N = 23$ matched pairs (`0` exclusions; timeouts/errors/missing boxes scored `0` in the `N=23` denominator):
  - **Statistical test:** Exact two-sided McNemar binomial test on discordant pairs $(b = n_{10}, c = n_{01})$ where $n_{10}$ counts `(Orig=1, VarV5=0)` and $n_{01}$ counts `(Orig=0, VarV5=1)`.
  - **Multiple-comparison correction:** Holm-Bonferroni step-down adjustment across the $K = 3$ primary models at family-wise $\alpha = 0.05$ (`p_Holm < 0.05`).
  - **Uncertainty interval:** `10,000`-draw paired bootstrap (`seed = 20261229`) 95% percentile confidence interval (`CI95`) over the `23` matched pairs.
  - **Decision criterion:**
    - **GENUINE_REASONING_GAP_CONFIRMED:** $\ge 2/3$ models have $\Delta_m > 0$ AND `p_Holm < 0.05` (with pooled discordant sign test $p < 0.05$).
    - **NULL_OR_SATURATED_CONSTANT_PERTURBATION:** `0/3` models reach `p_Holm < 0.05` with positive drop AND median $\Delta_m \le 5.0\text{ pp}$ (proving frontier reasoning models solve genuinely unseen, oracle-verified constant perturbations at essentially the same rate as their originals).
    - **MIXED_OR_UNDERPOWERED:** All intermediate outcomes (e.g., `1/3` models significant or point estimate $> 5.0\text{ pp}$ without reaching Holm-corrected significance due to $N = 23$ power).
- **H13b (Selection-Bias Recovery Sensitivity):** Compare $\Delta_m$ on the `7` templates previously excluded from Exp 11/12 (`text_same = 0` in `v4`: `1946_1`, `1992_A2`, `2011_A1`, `2014_A4`, `2014_B2`, `2019_B5`, `2020_A1`) vs. the `16` templates comparable in `v4` (descriptive subgroup analysis; no separate confirmatory family claim).
- **H13c (Strict Similarity `< 0.95` & Grader Sensitivity):** Report (i) `19`-pair subset strictly `< 0.95` raw character similarity (excluding the `4` `small_constant_change` items `1994_A2`, `1998_A1`, `2020_A1`, `2021_A1` whose answers all change), (ii) `em_v2` secondary grader agreement, and (iii) manual/SymPy audit of every single discordant or missed item to quantify grader false-negative/false-positive rate (`0` silent re-grading; primary automated `mv_v2` remains the headline metric).

---

## 2. Locked Prompts, Models, Decoding & Harness Settings

- **Prompt (verbatim from `experiments/02_frontier_models_original_vs_variations_nov2026/code/run_eval.py`):**
  Exact 4-shot `lm-eval-harness` `putnam_axiom` prompt (`DESC` + `fewshot.json` + `"Problem:\n" + problem + "\n\nSolution:"`), sent in a single turn with no tools, no file access, and no web search. For `agy` (`gemini-4-carbon-high`) and `codex exec` (`gpt-6-astra`), prefixed with `"Answer directly in a single response with no tool calls, file reads, or shell commands.\n\n"` and executed inside an empty read-only `/tmp` directory.
- **Locked Models & Routes (`$0.00` paid API spend; all paid API keys unset):**
  1. `claude-opus-5-5` (`Thinking effort: high`) via `vals-claude` (`CLAUDE_CONFIG_DIR=~/.claude-vals`, `claude --dangerously-skip-permissions -p --model claude-opus-5-5 --effort high --tools "" --no-session-persistence --output-format json`, `ANTHROPIC_API_KEY` unset).
  2. `gpt-6-astra` (`Thinking effort: high`) via `personal-codex` (`codex exec --dangerously-bypass-approvals-and-sandbox --skip-git-repo-check -C /tmp/pa_exp13_empty_codex -m gpt-6-astra -c 'model_reasoning_effort="high"' --json`, `OPENAI_API_KEY` / `OPENAI_BASE_URL` / `CODEX_API_KEY` unset; verified in rollout `turn_context`).
  3. `gemini-4-carbon-high` (`Thinking effort: high`) via `agy` (`agy --disable-slash-commands --model gemini-4-carbon-high --effort high --output-format json --print-timeout 600s -p`, inside empty read-only `/tmp/pa_exp13_empty_agy`, `num_turns == 1` asserted; NEVER `--new-project`).
- **Attempts & Denominator Policy:** `1` attempt per task (`138` total calls = `3` models $\times$ `46` tasks). Retry at most once ONLY on transient CLI transport/rate-limit errors (`returncode != 0` with empty output), never on wrong answers. Any remaining failure, timeout, tool violation, or missing box stays `0` in the fixed `N = 23` denominator.
- **Grader:** Production `src/lm_evaluation_harness/tasks/putnam_axiom/utils.py` `score_math_verify(..., require_boxed=True)` (`mv_v2`, primary) and `process_results` `exact_match` (`em_v2`, secondary).

---

## 3. Ready-to-Paste Anonymous OSF / AsPredicted Pre-Registration Draft

> **Title:** Do Frontier Reasoning Models Still Degrade on Unseen, Oracle-Verified Constant Perturbations of Putnam Competition Problems?
> **Data collection status:** No model responses have been collected at the time of registration. The 23 matched `(Original, Unseen Variation)` pairs (`46` problems, SHA-256 `ff4b5406240912500c9763efc0f4747c90aa9b0a10dca9b9196eaede383dc5d8`) are frozen from all 37 constant/significant Putnam-AXIOM templates by deterministically excluding 5 ill-posed originals, 8 answer-invariant templates, and 1 non-numeric symbolic identity, with every remaining key verified by independent Python/SymPy/LP/constructive oracles.
> **Main hypothesis:** After eliminating template answer-key bugs, variable collisions, LaTeX defects, near-copy leaks, and May-2025 variation leakage, we test whether each of three frontier reasoning models (`claude-opus-5-5` high, `gpt-6-astra` high, `gemini-4-carbon-high` high) exhibits a non-zero paired accuracy drop (`Original - Unseen Variation`) under the canonical 4-shot prompt and boxed-required `math_verify` v2.0 grader.
> **Primary analysis:** Exact two-sided McNemar test per model across all $N=23$ matched pairs with Holm-Bonferroni correction across the $K=3$ models ($\alpha = 0.05$), accompanied by `10,000`-draw paired bootstrap 95% confidence intervals (`seed = 20261229`). All timeouts, errors, and unboxed outputs remain `0` in the fixed denominator.
> **Secondary / exploratory analyses:** (1) Subgroup comparison of the 7 previously excluded `v4` templates vs. the 16 comparable templates; (2) strict `< 0.95` similarity 19-pair sensitivity; (3) `em_v2` exact-match agreement and manual/SymPy inspection of discordant items.

## 4. Accurate ICML 2027 Pre-Registration Form Answer (If Used in a Future Submission)

- **Did you pre-register your experimental hypotheses and analysis plan prior to collecting the new model evaluation data?** **Yes (internal repository timestamped commit prior to data collection; anonymous OSF/AsPredicted draft provided in `PREREG.md` for optional public timestamping).** Note: Earlier retrospective audit experiments (`Exps 05, 07, 11, 12`) re-scored archived November 2026 outputs; only Experiment 13 (and Experiment 04's A13/A15 grids) collected new model outputs prospectively under a locked pre-registration.
