# Second-family sign-off (Codex half), 12-20-2026

**TLDR:** GPT-6 Astra at ultra reviewed UB9's 5 proposed data fixes, his 6 unclear items and my 7 generator patches. Four of the five data fixes were accepted as written (`1940_3` needs one change), my first G081 patch was rejected and G072 and G091 needed corrections. I revised all three afterwards; **Codex has not reviewed the revised versions**. The Claude Fable 5.1 max half is still pending, so nothing is signed off.

- **Reviewer:** `codex exec`, runtime `gpt-6-astra`, effort `ultra`, read from the session's turn context in `~/.codex/sessions/2026/12/20/rollout-2026-12-20T10-52-34-*.jsonl` (the model could not see its own identifier). Personal Codex plan, no paid API. 1 model, 1 stage; the review report says items were split among same-family Codex reviewers.
- **Report:** [codex_signoff.md](codex_signoff.md); prompt: [prompt.md](prompt.md).
- **Trigger Rule 43 status:** Codex half done. The Claude half (Fable 5.1 at max) has not run: the personal Fable meter showed 8% left, resetting 12-21 23:00 PT, and Vals and Stanford Claude need paid credits for Fable. Nothing is landed.

| Item | Codex verdict |
|---|---|
| Data `1940_3` | ACCEPT_WITH_CHANGE (put the n=1 case in the final box) |
| Data `1947_12`, `2022_B1`, `1962_11`, `1938_13` | ACCEPT |
| Unclear `1940_12`, `1941_2`, `1941_4`, `2005_A2` | PATCH |
| Unclear `1969_B4`, `1982_A5` | RECLASSIFY as proof |
| Generators G045, G047, G070, G092 | ACCEPT (G092: loop correction only; G070's TeX braces were found later by mega QA) |
| G072 | ACCEPT_WITH_CHANGE (revised by me; not re-reviewed) |
| G091 | ACCEPT_WITH_CHANGE (revised by me; not re-reviewed) |
| G081 | REJECT as first written; rewritten by me, not re-reviewed |
| `putnam2022.py` merge resolution | NOT CERTIFIED (unverified) |

## What the review changed here
- G081: my first patch printed a literal `|S|`, fixed L and M while asking for a universal constant, and kept "maximum" wording. It now asks for the weighted-sum upper bound and the solution states the weight identity. My own checker caught the repeated `|S|` slip after the first rewrite.
- G072: the "checked for 1..100" claim is replaced by an all-k check modulo every odd prime below 181.
- Oracles: the checks now fold the linear-program and exception results into the wrong counts, compare the generated boxed answers for G047 and G081, and exit non-zero on a failure.
- The `verify_after.json` hash caveat is fair: the file records `/tmp/pa10_work`, not source hashes.
