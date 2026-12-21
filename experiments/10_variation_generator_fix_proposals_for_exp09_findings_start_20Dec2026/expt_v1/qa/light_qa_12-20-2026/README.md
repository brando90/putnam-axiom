# Light QA of the revised Experiment 10 patches (12-20-2026)

**TLDR:** One Codex review (opposite family to the Claude builder) found no blocker or major defect in the seven patches as revised after mega QA round 1: verdict MERGE as proposals. Six minor findings; four are fixed, one is relabeled and one is disclosed. This is `1 model, 1 stage`, not a mega QA and not the Rule 43 sign-off.

- **Reviewer:** `codex exec` with `-m gpt-6-astra`, effort `ultra`; the session's turn context records model `gpt-6.3-astra`, effort `ultra` (the CLI alias resolved to the newer model). Personal Codex plan, no paid API. Input: a scratch copy of the original and patched generators, diffs, checker and the ledgers ([prompt.md](prompt.md)); reply: [light_qa.md](light_qa.md).
- **Scope limit:** the reviewer saw only that scratch folder, so it could not verify the README, protocol, Experiment 08/09 files or repository state. Items it marked "not checkable" are checked by the mega QA ledger instead.

| Finding | Disposition |
|---|---|
| 1. Boxes and formulas outside math mode (G045 box, G047 question sum, G081 box) | **Fixed** (wrapped in `$...$`); verified in generated text |
| 2. G092 solution prints the literal `f` instead of the drawn function name | **Fixed** (`{f}`) |
| 3. G081 empty-set rate "193/4,000" not reproducible | **Relabeled**: seeds 0..3999 give 196/4,000 (about 4.9%); empty sets do not affect the weighted-bound key |
| 4. Earlier review's model and effort not established by its own report | **Qualified**: they come from my reading of that session's turn context (`gpt-6-astra`, `ultra`), not from the reviewer |
| 5. Verifier trusted an existing hash manifest | **Fixed**: hashes are recomputed from the sources and compared to the manifest; a mismatch fails the run |
| 6. G072 solution does not print the modular table | **Disclosed** (the check is computed and the reviewer reproduced it: 40 primes, 13 nonempty zero-residue rows); not printed |

After the fixes: checker after-run exit 0 with every check at 0 failures and the manifest matching; existing tests 28 passed, 1 skipped (new transcript).
