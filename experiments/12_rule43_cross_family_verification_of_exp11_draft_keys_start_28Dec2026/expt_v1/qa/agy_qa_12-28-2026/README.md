# Independent `agy` (`gemini-4-carbon-high`) Adversarial Quality Assurance (QA) Audit (12-28-2026)

- **Reviewer:** `agy -p --dangerously-skip-permissions --model gemini-4-carbon-high` (`1` model, `1` stage, read-only isolated `/tmp` workspace, `$0.00` paid application programming interface [API] spend).
- **Scope:** Experiment 12 (`experiments/12_rule43_cross_family_verification_of_exp11_draft_keys_start_28Dec2026/`), Experiment 11 post-fix reconciliation (`experiments/11_old_vs_corrected_key_rescoring_of_archived_outputs_start_20Dec2026/`), root `README.md`, and `docs/HONEST_VENUE_ERRATA_AND_AWARD_ASSESSMENT_12-28-2026.md`.
- **Independent Verification Outcome:**
  - `0` bytes modified in `data/` gold files (`Putnam_AXIOM_Original_v3.json`, `Putnam-AXIOM_Variations_v4/*`).
  - `8/8` blind `gpt-6-astra` (`Thinking effort: ultra`) `turn_context` receipts verified; live `18:40` Central Standard Time (`CST`) Hypertext Transfer Protocol (`HTTP`) `429` Seat B (`claude-fable-5-1`, `Thinking effort: max`) preflight receipt verified.
  - `0` arithmetic mismatches across all `10,154` re-scored slots, `264` model-policy summaries, `27` Clopper-Pearson 95% confidence intervals (`CP95`), `24` Spearman/Kendall correlations, and `60` paired-drop records; `0` broken links; `15/16` spot-checked mathematical problem families (`21` rows) agreed (`1/16` disagreed with `K0_VALID` on `1975_A4` unbound proof variable, `0/63` `mv_v2` score impact).
- **Disposition of Findings (`0` Critical/Blocker, `2` Major -> Fixed, `5` Minor -> Fixed):**
  1. **`Major 1` (Fixed):** Added explicit disaggregation in `rescore_verified_keys.py`, `RESULTS_rule43_draft_key_verification.md`, and `12_rule43_cross_family_verification_of_exp11_draft_keys.tex` separating `14/23` `K0_VALID` rows from `9/23` unfaithful-rewrite rows where `K0` had `K0_WRONG_KEY`, and documenting the `6` unbound-proof-symbol rows (`K1:O:1975_A4`, `K1:V:230..233`, `K1:O:1971_B5`; `0/63` `mv_v2` score differences on `1975_A4`).
  2. **`Major 2` (Fixed):** Reported exact `6/9` (`66.67%`) strict / `8/9` (`88.89%`) lenient Matched-100 Comparable Variation counts alongside `6/10` (`1` Original + `9` Variations), and replaced `"65 doubly clean pairs"` with `"65 retained unchanged-text pairs (0 mutually defective audited edits)"`.
  3. **`Minor 1` (Fixed):** Recorded actual `31 mins` wall-clock runtime (`18:10`–`18:41 CST`) in `results.md` and parsed the JSON `HTTP 429` `result` field in the Seat B preflight summary.
  4. **`Minor 2` (Fixed):** Suffixed explicit `(strict)` and `(len.)` labels in `12_rule43_cross_family_verification_of_exp11_draft_keys.tex`.
  5. **`Minor 3` (Fixed):** Added explicit `Thinking effort` columns/cells across H12a, item-level, and H12b tables in `RESULTS_rule43_draft_key_verification.md`, `experiments/11_.../results.md`, and `experiments/README.md`.
  6. **`Minor 4` (Fixed):** Expanded all first-use acronyms (`ICML`, `PMLR`, `TMLR`, `NeurIPS`, `CP95`, `CI` vs. Continuous Integration, `LoRA`, `LR`, `SFT`, `TT`/`P`/`H`, `LP`, `SNAP`) and replaced ellipsis-shortened experiment folder names with full directory names across `README.md`, `docs/HONEST_VENUE_ERRATA_AND_AWARD_ASSESSMENT_12-28-2026.md`, and Experiment 12 docs.
  7. **`Minor 5` (Fixed):** Clarified `29` variation-hygiene `pytest` checks (`54` total collected; `51 passed, 3 skipped` in Continuous Integration) and gave each policy its own deterministic `np.random.default_rng` stream in `rescore_verified_keys.py`.

## Artifacts

- [`agy_qa_report.md`](agy_qa_report.md) — full unmodified `gemini-4-carbon-high` adversarial QA report (`18:42 CST` pre-remediation snapshot).
- [`qa_prompt.md`](qa_prompt.md) — exact prompt dispatched to `agy`.
- [`verify_math_21_items.py`](verify_math_21_items.py) — independent Python 3.12 + `SymPy` mathematical verification of `21` ledger items across `16` problem families.
- [`audit_all_numbers_and_links.py`](audit_all_numbers_and_links.py) — deterministic cross-check of all numeric tables, correlations, intervals, blindness invariants, and local Markdown links.
