# Putnam-AXIOM Variations v5 (12-05-2026)

v4 (`../Putnam-AXIOM_Variations_v4/`) and the Hugging Face dataset are **unchanged**. v5 = v4 with 88 rows rewritten; see `CHANGELOG.md`
(old v4 row hash -> new row, old/new gold answer, code verification, model QA). Why: `docs/reproduction/VARIATION_LEAKAGE_AUDIT.md`,
`docs/lessons/variation_near_copies.md`.

Every row has `split`:
| split | rows | set 1 | meaning |
|---|---|---|---|
| rewritten | 88 | 17 | genuine functional variation (changed constants/structure, new answer verified by sympy / brute force / Monte Carlo; independent model QA) |
| renamed | 112 | 22 | still >= 0.95 similar to the original; 92 letter renames (`rename_only: true`), 20 small constant changes with a different answer (`near_copy_kind: small_constant_change`). Listed in `renamed_allowlist.json`. **Report separately, never pool.** |
| rest | 300 | 61 | unchanged from v4, passes the guard |

Check: `python3 src/variation_guard.py --variations data/Putnam-AXIOM_Variations_v5/test.json --originals data/Putnam-AXIOM_Variations_v5/original.json`
(auto-loads the allowlist; PASS = 0 failing rows). `pytest tests` asserts it.

Rebuild (needs sympy, numpy): `python3 scripts/build_v5.py <repo> <out> scripts/core82.json && python3 scripts/fix_defects.py <out> && python3 scripts/tag_split.py <repo> <out> && python3 scripts/make_changelog.py <out> scripts/qa_merged_grok45.json`.

QA: every rewritten row was solved independently by Cursor CLI with `cursor-grok-4.5-high` (the strongest model this account can run; GPT-5.6 / Opus 5
are not included in the plan) - 88/88 agree. Gemini via agy (plan router) was blocked by a subscription-entitlement check and was not run.
Known notes: 1975_A4 set 1 wording got a cosmetic fix (duplicated `a_2` term) after QA; 1955_6 asks a different question than the original
(sum of roots via Vieta) because the original answer `n = 1` is invariant under every constant change (x = c*y scaling).
The published original solution of 1970_A6 is unnormalized (it gives L1 L2 L3 E[X]); the v5 rows use the normalized expectation.
