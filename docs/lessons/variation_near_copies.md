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
3. `tests/test_variation_not_near_copy.py` asserts that v5 passes (when present) and that v4 still fails with the audited counts, so a quiet edit of a published set is noticed. The repo has no CI workflow today; run the test by hand and add it to CI when one exists.
4. Do not regenerate a whole set to fix a few rows. The generator is not reproducible from `--seed` (set iteration order depends on `PYTHONHASHSEED`): rerunning changed 445 of 500 rows between two commits of the same code. Fix rows individually, keep a per-item CHANGELOG (old text hash, new text, old and new gold answer, how the new answer was verified), and publish as a new version, never over an old one.
5. Fix the generator, not only the data: exclude the original letter, `sorted()` before `random.choice`, derive a seed per item and snapshot, and assert `problem != original`.
6. When you quote variation results, say which version of the set was used (v4 as published, v4 with the 3 identical rows excluded, or v5), and report both when they differ.

## Why it matters for the fine-tuning result
A near-copy of a trained original is a training item. It can only make fine-tuned models look better on variations, so it works against the paper's conclusion ("fine-tuning inflates originals, variations stay robust"), but a benchmark that cannot separate recall from reasoning on a third of its rows is a weaker test than it looks. See the audit, sections 2.3 and 4.
