# Lesson: a "variation" must differ from its original, and the pipeline must check it

**TL;DR:** The published Putnam-AXIOM variation set `Variations_v4` (and the Hugging Face split built from it) had 3 variations byte-identical to their original and 152 of 500 rows at least 95% character-similar. Nothing in the generator or the evaluation noticed. We now have a guard that fails on near-copies. Do not rerun the whole generator to fix this.

Date found: 2026-12-05 (check D3 of the ml-training-recipe skill, during the Sec 3.4 reproduction). Audit: [VARIATION_LEAKAGE_AUDIT.md](../reproduction/VARIATION_LEAKAGE_AUDIT.md).

## What happened
- `RandomVariable.sample` (`src/variations/generators.py:64-81`) picks a replacement letter from the whole alphabet and never excludes the original letter. For an item whose only perturbation is one letter, 1 draw in 26 is a no-op. Items `1970_A6`, `1938_11`, `1939_6_i` are such items and were hit in the March 30 2025 draw. Expected number of no-ops per 500 rows is 1.47; seeing 3 is ordinary luck.
- The `type: variable` label is hard-coded in each generator, so a no-op row still looks like a variation.
- 25 of the 34 items that have near-copy rows have generators with letters only and no numeric constant, so every "variation" of those items is a rename, which keeps the problem about 95% or more identical for long statements and usually keeps the gold answer.

## Rules to follow from now on
1. A variation must not be at least 95% character-similar to its original, and must not keep the original's gold answer while being at least 90% similar. Run `python3 src/variation_guard.py --variations <test.json> --originals <original.json>` before using or releasing a set. Pass means exit code 0.
2. Evaluation code calls `variation_guard.require_clean(test_json, original_json, override=<flag>)` first. The override is explicit and is logged (stderr and `variation_guard_overrides.log`). Never silence it.
3. `tests/test_variation_not_near_copy.py` asserts that v5 passes (when present) and that v4 still fails with the audited counts, so a quiet edit of a published set is noticed. CI (`.github/workflows/tests.yml`, pure CPU, no secrets) runs `pytest tests` on every push and PR.
4. Fix rows individually, keep a per-item CHANGELOG (old text hash, new text, old and new gold answer, how the new answer was verified), and publish as a new version, never over an old one. Before the 12-05-2026 fix the generator was not reproducible from `--seed` (set order depended on `PYTHONHASHSEED`; 445 of 500 rows changed between two commits); it now is, but a full rerun still changes every row, so do not regenerate a released set to fix a few rows.
5. The generator is fixed at the root (12-05-2026) and the fix is locked by tests in `tests/test_variation_generators.py`:
   - `RandomVariable` excludes every single-letter symbol of the original problem and solution (so the original letter, and fixed symbols such as 1951_14's `r`, can never be drawn): `test_new_sampler_never_returns_the_original_letter`, `test_1951_14_r_collision_is_gone`, `test_property_no_variation_equals_or_reuses_original_symbols` (25 seeds x every item).
   - `sample_variation` re-draws when the rendered problem equals the original, up to 200 times, then raises: `test_no_draw_can_reproduce_original_fails_loudly`. A frozen copy of the old sampler is kept in the test to prove the check bites: `test_old_sampler_reproduces_the_1_in_26_bug`.
   - All randomness goes through an explicit `random.Random(f"{seed}|{year}_{id}|{snapshot}")` and sorted pools; generators refuse to run without `rng`: `test_sampler_requires_explicit_rng`, `test_generation_is_byte_identical_across_pythonhashseed` (two subprocess runs, PYTHONHASHSEED 0 and 4242, byte-identical output).
   - `generate_variations.py` runs the guard before writing and refuses a failing set (logged `--allow_near_copies` writes drafts only): `test_generator_release_gate_refuses_near_copies`. It no longer swallows per-item errors.
   - Rows whose generator only renames letters are tagged `"rename_only": true`. The guard exempts a near-copy row only if it is tagged AND listed in the set's `renamed_allowlist.json`; such rows are scored and reported as their own "renamed" split. Identical rows are never exempt: `test_identical_row_is_never_exempt`, `test_rename_only_needs_tag_and_allowlist`.
   - The HF push script (`data/scripts_push_2_hf/push_variations_to_putnam_axiom.py`) calls `require_clean` before publishing.
6. When you quote variation results, say which version of the set was used (v4 as published, v4 with the 3 identical rows excluded, or v5), and report both when they differ.

## Why it matters for the fine-tuning result
A near-copy of a trained original is a training item. It can only make fine-tuned models look better on variations, so it works against the paper's conclusion ("fine-tuning inflates originals, variations stay robust"), but a benchmark that cannot separate recall from reasoning on a third of its rows is a weaker test than it looks. See the audit, sections 2.3 and 4.
