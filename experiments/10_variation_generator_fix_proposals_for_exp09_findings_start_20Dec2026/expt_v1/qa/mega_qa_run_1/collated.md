# Mega QA run 20261220T181347Z-f7641151, 2026-12-20T18:13:47+00:00

**Overall: DO-NOT-MERGE** (2 of 4 seats reported; missing: agy, cursor-grok. Only Brando can waive a missing seat)

A seat whose reply failed the format check still ended with DO-NOT-MERGE: cursor-grok. It counts as a blocker; read its text below.

Model and effort below are what the runner requested; none is confirmed by the provider (unverified).

| Seat | Requested harness, model, effort | CLI version | Status | Verdict | Seconds |
|---|---|---|---|---|---|
| agy | Gemini via agy, model gemini-4-carbon, effort high (requested) | 1.6.1 | crash (exit code 3) | - | 5.5 |
| claude | Claude Code, model opus, effort max (requested) | 2.1.353 (Claude Code) | ok | DO-NOT-MERGE | 886.4 |
| codex | Codex, model_reasoning_effort=xhigh (requested) | codex-cli 0.179.0 | ok | DO-NOT-MERGE | 1183.5 |
| cursor-grok | Cursor agent, print mode (requested) | 2026.12.15-99da7c2 | no-verdict (more than one VERDICT line) | - | 649.8 |

## claude findings

**Do not land this snapshot yet.** One of the five data proposals, `1940_3`, would store an incomplete answer key; replacement text is already in the repository. The other four data patches and all seven generator keys are mathematically correct. The main claims problem is that some checks and sign-offs are described as stronger than they are.

**Reviewer:** `claude-opus-5-5` (Claude Opus 5.5), effort `max`. This is not the Claude Fable 5.1 review that Trigger Rule 43 still needs.

Paths are relative to these folders (G-numbers are generator IDs):
- **Exp 08:** `experiments/08_lean4_gold_reference_and_variation_template_audit_start_17Dec2026/`
- **Exp 09:** `experiments/09_lean4_statement_and_key_verification_522_originals_100_templates_start_17Dec2026/`
- **Exp 10:** `experiments/10_variation_generator_fix_proposals_for_exp09_findings_start_20Dec2026/`
- **Report fragments:** `paper_latex_and_notes/mega_tech_report/results/`

## Blocker

**B1. The `1940_3` patch gives a wrong key for a case it adds to the question.**
- **Text:** Exp 09 `expt_v1/proposals/patches.json` adds "Let $n$ be a fixed positive integer". The only box becomes `f(x)=Ce^{Bx}`, with `B^{n-1}=n`.
- **Counterexample:** take n=1 and f(x)=x. Every continuous f satisfies the equation at n=1, but x is not of the form Ce^{Bx}.
- **Why it would land:** `PROPOSAL_LIST.md:9` says "The patch's boxed answer covers n>=2 only; the n=1 case is in the key text."
  - Dataset rows have no key field, and Exp 09 `PROTOCOL.md:3` defines the key as the last `\boxed{}`.
  - The dry run never reads `patch.key`. When I ran it, `1940_3` was the only patch whose box differed from its own `key.after`.
- **Already flagged:** Exp 10 `expt_v1/qa/codex_signoff.md:17` asks for this exact fix. It was not applied, and `patches.json:38` still says `"both_families_endorse_final_text": true`.
- **Fix:** use the box given in `codex_signoff.md:21-30`.

## Major

**M1. Four of the Exp 10 oracles cannot detect a wrong question.**
- **Claim:** Exp 10 `results.md:21` says the patches "each reach zero wrong cases on independent oracles". The `10_*.tex` headline says the same.
- **Evidence:** for G045, G047 and G081, `verify_before.json` shows every mathematical check passing before the patch. Only phrase checks changed. G091's key is tested, but its question is checked only for phrases.
- **Test:** I wrote nine deliberately wrong questions, and the oracle reported 0 wrong for all nine. Examples:
  - G091 with 3/4 in place of 2/3
  - G081 with weights 3^{-s}
  - G045 with "at least one such choice"
- The G070, G072 and G092 oracles do test generated keys and can fail.

**M2. The second-family sign-off is overstated.**
- **Claim:** Exp 10 `expt_v1/qa/README.md:7` says "Codex half done". Line 3 says the three revised patches are "re-checked".
- **Evidence:** Codex's last decision on G081 is REJECT (`codex_signoff.md:137`). Its session log shows one turn ending at 10:58, and `PROTOCOL.md:11` dates the oracle revisions 11:40. It never saw the rewritten G081, G072 or G091.
- **Not followed:** line 133 asks for the generated sequence name (see M3). Line 145 asks to replace G081's "faulty induction", which is still there with a sentence appended.
- Codex has accepted the current text of 8 of the 12 items.

**M3. The G072 patch makes redrawn solutions cite an undefined sequence.**
- **Text:** `expt_v1/patches/putnam2015.py.diff:25` hard-codes "the sequence $a_n \bmod p$" and "$a_{5k}$".
- **Evidence:** the sampler never draws the original letter. In 400 of 400 draws the question defined a different sequence, such as `r_n`. The oracle only tests `var_a="a"`. The key, 181, is unaffected.

**M4. Four files give a false count for `2005_A2`.**
- **Text:** `PROPOSAL_LIST.md:27` says "at n=1 the count is 1/2 (blind Mac QA also found it)". The same error is in:
  - `changelog_proposed.csv:38`
  - Exp 09 `expt_v1/results/summary.md:50`
  - Exp 08 `qa_exp09_blind_codex_12-18-2026/README.md:5`
- **Evidence:** the count is 0, and 1/2 is only what the formula gives. Brute force for n=1 to 6 gives 0, 1, 2, 4, 8, 16. The stored solution, both families' reviews, the blind review and `codex_signoff.md:94` all say 0.
- A human will rule on this item from that text.

**M5. The `1962_11` proposal does not say the question becomes trivial.**
- **Evidence:** the patched question prints both bounds, "(3n+1)/(2n+2) < … < 2", and asks to "return the sum of the two".
- **Omitted caveat:** Claude's sign-off (`reviews/1962_11/c_anthropic.txt:25`) says "Consider marking this item as low-difficulty or excluding it from headline scores." `PROPOSAL_LIST.md:15` leaves that out.

## Minor

- **False heading:** `PROPOSAL_LIST.md:29` says "released data is right (8)". On `main`, G070 rows 350–352 and G091 rows 455–459 have wrong keys. The bullets below admit this; the heading and `summary.md:39` do not.
- **Inconsistent count:** the `10_*.tex:5` headline says "68/101", while its line 8 and `results.md:12` say 69. The number of wrong draws is 68; the 69th entry is a text check added at `verify_patches.py:116`.
- **Stray tag:** `08_*.tex:39` ends with `</Content>`, which would print in the report.
- **Test count:** "28 passed, 1 skipped" (`results.md:17`) holds for the seven patches alone. The copy built by the documented `apply_patches.py` also includes `putnam2022.py` and gives 1 failed, 27 passed, 1 skipped. `RESULTS_generator_fix_proposals.md:20` partly discloses this.
- **G070 typesetting (already there):** multi-digit limits have no braces, so `\int_1^76003` typesets with upper limit 7. This affects 51 of the 59 questions the oracle passes, but no released row.
- **G070 key form:** odd k now gives unreduced keys, such as log(16/12) instead of log(4/3) at k=3.
- **G081 empty sets (already there, undisclosed):** 193 of 4,000 draws describe an empty set, for example length 303 with sum 5002.
- **Contradiction:** Exp 10 `PROTOCOL.md:9` says "No oracle was loosened to make a failing patch pass", just after recording a tolerance change from 1% to 1.5%. That check is now retired.
- **Wrong number:** `summary.md:61` says "the five originals with a proposed key change". Only four change; `1962_11` keeps its key.
- **Dry-run gap:** `apply_proposals_dryrun.py:3-4` promises an "exact find-count check". The code only rejects zero matches and never compares the box with `key.after`, so B1 went unnoticed.
- **Lean scope:** `1940_3_proposed.lean` covers only n ≥ 2 on all of ℝ, not the patch's interval or n=1.
- **Stale text:** Exp 10 `results.md:3` says "last updated 12-20-2026 00:45" but reports the 10:52 review. Exp 08 `results.md:60` still ends a historical section with "Proved `32/32`".

## What held up

- **Data patches:** I re-derived `1947_12`, `2022_B1`, `1962_11` and `1938_13`, and all are correct. The dry run changes only the five intended rows.
- **Generator keys:** I found no wrong key on real draws or wide parameter sweeps. Both oracle result files reproduce exactly.
- **Unclear items:** apart from M4, the summaries match the underlying reviews.
- **Exp 08:** the 10/18/1/3 split, the 16.12–50.01% interval, 14 of 22 templates, 18 corrections and the replay exit codes all match the files. The ten PROVED Lean statements match their problems and contain no `sorry`.
- **Exp 09:** the 586 counted items and 61 key differences match.
- **Codex review:** its log confirms `gpt-6-astra` at `ultra`.

## Could not check

- **Lean compilation:** I read the files but compiled nothing. I found no local Mathlib build, and the disk has about 5.6 GB free.
- **Files missing from the snapshot:** Exp 09 `code/`, `inputs/`, `flagged.csv`, `rescore_proposed_originals.csv` and `expt_v1/results/lean/`. The re-scoring numbers and manifest hashes are therefore unverified.
- **Items marked `correct`:** I did not re-derive the 486 originals or 71 templates.
- **Other:** the companion Google Docs, the compiled report, and the mathematics of `putnam2022.py`.

I edited nothing in the snapshot; scratch files are in `/tmp/qa_claude_scratch.KPnbU9`. The `~/agents-config` refresh failed because that checkout has diverged from GitHub, so I used the local rules.

**TLDR-end:** [putnam-axiom: mega QA, Claude seat] One blocker: the `1940_3` box omits n=1, and the fix is already written. Five major findings cover overstated oracles and sign-offs, the G072 text, the `2005_A2` count and the `1962_11` caveat. The other data patches and all generator keys are correct.

VERDICT: DO-NOT-MERGE

## codex findings

# Putnam-AXIOM independent QA review — 12-20-2026

**Three blockers.** The proposed `1940_3` fix still produces an incomplete extracted answer, G070 generates mathematically incorrect rendered questions, and G072's verification script can pass despite 100 exceptions in 101 cases.

**Reviewer:** Codex, GPT-6 family. Exact runtime model identifier and thinking effort unavailable to this reviewer. One independent reviewer, one stage.

All checks were read-only. I used the supplied audit-branch JSON for the eleven originals and applied the proposed changes in memory. No files were edited, no GitHub actions were taken, and no paid APIs were called.

File references below abbreviate the experiment directories as `08/`, `09/` and `10/`. Technical-report references are relative to `paper_latex_and_notes/mega_tech_report/results/`.

## Blocker

### B1. The proposed `1940_3` correction still loses the entire \(n=1\) branch

**Files:** `09/expt_v1/proposals/patches.json:9,15,22`, `apply_proposals_dryrun.py:24–31`.

The proposed key explicitly includes “`\text{any continuous }f:I\to\mathbb R,&n=1`”. The replacement solution instead concludes “the answer for \(n\ge2\) is” and boxes only

\[
f(x)=Ce^{Bx},\qquad B^{n-1}=n.
\]

The dry-run script applies only `problem_edits` and `solution_edits`. It never applies `patch.key.after`. The supplied 522-row audit JSON has no independent answer-key field. Experiment 09's `results/summary.md:55` confirms that the last boxed answer is the key.

**Counterexample.** Take \(n=1\) and \(f(x)=x\) on \((-1,1)\). Both antiderivatives can equal \(x^2/2\). This valid function cannot equal \(Ce^{Bx}\), since it vanishes at zero without vanishing identically.

I applied every edit in memory and extracted the resulting boxes. This was the sole mismatch among the five proposals. The earlier two-family endorsement flags do exist, but the later `10/expt_v1/qa/codex_signoff.md:17–32` explicitly requires this correction.

**Required fix.** Put the complete piecewise answer in the final box and make the dry-run script assert equality with the declared replacement key.

### B2. G070's patched generator still renders the wrong integrals

**Files:** `src/variations/putnam2014.py:152–169`, `src/variations/utils.py:18–19`, `10/expt_v1/patches/putnam2014.py.diff`.

The template contains `\int_1^{k}`. `replace_map` performs `string.replace(key, str(value))`, consuming the braces surrounding the placeholder.

For \(k=10\), the patched generator actually emits

```latex
\int_1^10 f(x)\,dx = 0
\int_1^10 \frac{f(x)}{x}\,dx
```

TeX attaches only `1` to the superscript. The remaining `0` is on the baseline. The rendered integral has identical endpoints and gives zero, while the generated key is \(\log(121/40)>0\).

**Evidence.** I checked every integer \(k=2,\ldots,100000\). The numerical boxes were correct throughout. All **99,991 multi-digit values** emitted unbraced upper limits, including 51 of the 59 oracle cases. Seed 42 produced `\int_1^3280` and a stale `dx` in a solution whose integration variable was `e`.

The checker at `verify_patches.py:57` reads only the solution box. Its linear program solves the intended mathematical problem independently of the emitted question.

**Required fix.** Preserve TeX grouping around substituted limits and midpoints, substitute every differential consistently, and test the rendered expressions.

### B3. G072 can pass verification after almost total execution failure

**Files:** `10/expt_v1/scripts/verify_patches.py:88–100,115–118,224`, `10/expt_v1/qa/README.md:24`.

The review summary claims the checks “fold the linear-program and exception results into the wrong counts.”

The implementation catches exceptions, appends them to `errs`, and continues. It returns `"wrong": len(wrong)` separately from `"exceptions": len(errs)`. The final exit condition examines only `wrong`.

I wrapped the patched generator in memory so that every input except `num=7` raised `ValueError`. Seven was retained because the checker separately calls it for wording checks.

The actual checker returned

```text
cases       101
exceptions  100
wrong       0
```

With the other six generators unchanged, the after-check would exit successfully. A separate mutation forcing every input to produce index 5 also returned zero wrong cases.

The stored after-run genuinely recorded zero exceptions. The defect concerns the claimed acceptance criterion and remains reproducible.

**Required fix.** Count every failed execution, enforce complete coverage, and independently verify the mapping from requested multiplier to generated index.

## Major

### M1. G072's reported baseline mixes input failures and a wording failure

**Files:** `10/results.md:12`, `10/expt_v1/scripts/verify_patches.py:115–117`, `10_*.tex:5,8,17`.

The results table says “69 of 101”. The technical-report headline says “68/101”, while its body says “69/101”.

Exact recurrence evaluation gives 33 valid original multipliers and **68 incorrect or undefined inputs**. The checker adds a separate `("all_k_or_text", ...)` failure for the hard-coded multiplier and missing explanation, producing 69.

Report 68/101 input failures and one separate wording failure. The revised 101 inputs also correspond to only 34 distinct generated indices.

### M2. G072's required proof revision remains incomplete

**Files:** `10/expt_v1/qa/README.md:16`, `qa/codex_signoff.md:133`, `patches/putnam2015.py.diff`.

The summary says “ACCEPT_WITH_CHANGE, applied: states why 181 is smallest”. The reviewer explicitly required the modular-period table and consistent generated variable names.

The patch merely asserts that “none of its terms \(a_{5k}\) with \(k\) coprime to \(6\) is \(0\bmod p\).”

I independently checked the recurrence cycles for every odd prime below 181. The mathematical conclusion holds. The proposed solution omits the calculation establishing it. Seed 42 also asks about \(z_{25}\), then switches to the undefined sequence \(a_n\).

The trial-division helper additionally stops below 400. For original `num=48`, the least odd factor of \(a_{240}\) is 769, while the helper returns `None`.

### M3. G081 retains the induction the reviewer explicitly rejected

**Files:** `10/expt_v1/patches/putnam2018.py.diff`, `qa/codex_signoff.md:145–153`.

The reviewer requested “Replace the solution's faulty induction”. The revised solution retains “by double induction” and “used directly the induction hypothesis”, then appends the correct weight identity.

For \(k=1,n=2\), removing the final entry 2 produces the empty sequence. The asserted strict inductive bound would require \(a(0,0)<1\), although \(a(0,0)=1\).

The replacement argument is sufficient by itself:

\[
\sum_n a(k,n)2^{-n}=(1009/1024)^k.
\]

I confirmed \(a(7,11)=210\) and the stated bound \(1847.00648\ldots\). However, the checker's sole generated example uses `length=7,total_sum=4`, outside both declared sampling ranges of 100–10,000.

### M4. Six oracles accept materially incorrect generated questions

**File:** `10/expt_v1/scripts/verify_patches.py:39–72,121–204`.

`10/results.md:21` claims “zero wrong cases on independent oracles”. I reproduced all seven stored after-check outputs, then changed one mathematical condition at a time while preserving each solution.

Every following mutation still returned `wrong=0`.

| Generator | Mutation accepted by checker | Mathematical consequence |
|---|---|---|
| G045 | First `\leq` changed to `\geq` | \(X=Y=C\) becomes possible, giving area zero. |
| G047 | \(xf'_n\) changed to \(2xf'_n\) | The sum becomes \(e^{pe^2}\). |
| G070 | Integral constraint changed from 0 to 1 | The prescribed optimizer changes. |
| G081 | Weights \(2^{-s}\) changed to \(3^{-s}\) | The weight identity changes. |
| G091 | Starting index changed from 0 to 1 | The sharp constant becomes \(9/32\). |
| G092 | Strict `>` changed to `\geq` | At \(c=1\), the answer becomes 1 instead of 2. |

For G091, direct integration gives \(\mu_1=2\int_0^{1/2}(3x^2-2x^3)\,dx=3/16\), hence the ratio \(9/32\).

These are useful numerical regression checks. They cannot support blanket claims about the correctness of generated question-answer pairs.

### M5. The patched-copy test claim lacks a reproducible configuration

**Files:** `10/results.md:17`, `10/PROTOCOL.md:6`, `10/expt_v1/scripts/apply_patches.py:116–122`, `tests/test_variation_generators.py:196–203`.

The report says “28 passed, 1 skipped”. The protocol requires `putnam2022.py` to remain excluded. The patch builder unconditionally resolves its merge conflict.

The exclusion test requires `assert set(broken) == set(gv.EXCLUDED_YEARS)`. Compilation under Python 3.12.3 identified only 2022 as broken before resolution. After the eighth diff, it compiled too.

`RESULTS_generator_fix_proposals.md:20` itself acknowledges that “the exclusion test fails until it is un-excluded.”

A seven-only configuration could produce the reported passes. The snapshot supplies neither a test receipt nor a reproduction step restoring that configuration.

### M6. The scratch-copy builder can delete existing directories

**File:** `10/expt_v1/scripts/apply_patches.py:4,102–105`.

The docstring promises “Never edits ~/putnam-axiom/src/ or data/”. The implementation executes `shutil.rmtree(work)` whenever the supplied `--work` directory exists.

There is no destination validation or scratch-directory ownership check. An existing directory containing unrelated work would be recursively deleted. I established this by inspection and did not execute the destructive path.

### M7. The `2005_A2` human-review note gives an impossible count

**Files:** `09/expt_v1/proposals/PROPOSAL_LIST.md:27`, `changelog_proposed.csv:38`, `09/expt_v1/results/summary.md:50`.

All say “at n=1 the count is 1/2”.

For \(n=1\), the endpoints require \(p_1=p_3=(1,1)\), contradicting unique visitation. The count is **zero**. The old expression evaluates to \(1/2\).

My exhaustive path enumeration for \(n=1,\ldots,6\) returned \(0,1,2,4,8,16\). The supplied original solution and both round-B reviewers agree. The cited blind review also explicitly says “The corrected count is 0 for n=1.”

Only the decision about including that case remains open.

### M8. Experiment 07 infers measured truncation from insufficient evidence

**File:** `07_*.tex:8`.

The fragment says “showing the \(256\)-token harness default truncates a substantial share of solutions”.

The supplied evidence counts whitespace words and characters. It contains no tokenizer-specific lengths, generation-limit termination records, or paired 256-token replay.

The reported \(1082/2762=39.17\%\) is arithmetically correct. It establishes a response-length concern. Actual truncation frequency remains unmeasured.

The table also needs an explicit accuracy denominator. For example, GLM 5.3 has 73 eligible slots yet reports 34.0% and 28.0% accuracy. No allocation of those 73 eligible observations between the two splits reproduces all its displayed percentages through ordinary one-decimal rounding.

### M9. Experiment 08's historical buggy-key count includes valid renamings

**Files:** `08/results.md:44–45`, `08/expt_v1/data/template_audit_2100.json`, `08/expt_v1/scripts/step0_inventory_and_template_audit.py:204–212`.

The superseded record says “74 unpatched buggy keys” and “105 / 105” programmatically audited.

Row 134, `1965_A5`, counts the change from \(2^{x-1}\) to \(2^{b-1}\) as a bug. The frozen question uses \(x\). The repaired P10 proof establishes the corresponding formula, and all five frozen comparisons match.

The inventory script also samples only templates present in the originals. The receipts contain 100 sampled templates and five unsampled ones, consistent with 2,000 draws.

The corrected report appropriately describes these comparisons more cautiously. Keep these historical numbers explicitly superseded.

## Minor

- **`10/expt_v1/qa/README.md:15` — “G045, G047, G070, G092 | ACCEPT”.** The underlying review qualifies G092 acceptance as applying to the loop correction. Its full problem-level approval remains conditional. Seed 42 confirms a surviving notation error in `putnam2023.py:84`, where the question defines \(q_e\) and the solution changes to \(f_e\).

- **`10/expt_v1/results/RESULTS_generator_fix_proposals.md:20` — “Experiment 08 found the 2022_A1 key should be ln(4/a^2) - 2”.** `08/pilot_repair/REPORT.md:193` explicitly says “Investigate” and requests proof before acceptance. For the generalized generator, the two-extrema regime requires \(|a|<1/\sqrt{k}\). Its threshold sum is \(\ln(4k/a^2)-2\). At \(k=4,a=1\), the generated question allows a case with no two thresholds.

- **`08_*.tex:18,21,39` — “high”, “all 295 have proof holes”, and `</Content>`.** The corrected report labels template comparisons deterministic. The PutnamBench inventory detects `sorry` using a file-wide regular expression, which also matches comments. The 295 recorded matches support a textual inventory claim, while declaration-level proof status remains unchecked. Remove the stray closing tag.

- **`09/expt_v1/results/summary.md`, Re-scoring — “five originals with a proposed key change”.** `1962_11` has `"key": null` and retains its existing answer. There are five proposed fixes and four proposed key changes.

## Mathematical checks on the remaining originals

The other four proposed fixes have supporting mathematical evidence.

| Item | Independent evidence |
|---|---|
| `1947_12` | Orthogonality forces \(xu=yv=zc\) and \(x^2+y^2+z^2=2zc\). At \(c=25\), \((0,24,18)\) satisfies the sphere equation but cannot satisfy \(xu=zc\). The proposed exclusions are correct under the nondegenerate-line convention. |
| `2022_B1` | For \(P=x+x^2\), \(b_2=3/2\), while the old expression gives 2. The proposed multinomial expression agreed with the independent coefficient recurrence in 1,300 exact checks. |
| `1962_11` | The specified bounds sum to \((7n+5)/(2n+2)\). Exact checks passed for \(n=2,\ldots,150\). The five replacement patterns remove all 16 malformed binomial occurrences. The revised question supplies both bounds. |
| `1938_13` | The linear functional ranges over \([-m,m]\), giving distance \(h\max(0,1-m)\). For a unit sphere and \(A=5/3,B=C=0\), the old answer gives \(-2/5\), while the true distance is zero. |

The remaining five human decisions in `PROPOSAL_LIST.md:22–26` are justified, with the following additional evidence.

| Item | Evidence and recommended disposition |
|---|---|
| `1940_12` | Specify projective tangency. For \(a=b=1,c=-1/2\), the proposed sphere consists of the origin, through which no finite tangent plane passes. The solution's identity \(\sum\alpha_i^2/a=1\) also fails for \(a=2\). |
| `1941_2` | The derivative is \(e^{nx}\sum_{j=0}^{n-1}n^j\). The stored aggregate is undefined at \(n=1\) and gives 4 instead of 3 at \(n=2,x=0\). Remove the branch-summing instruction. |
| `1941_4` | The translated solution writes “\(f(x)=(x-a)(x-c)\)” and omits the factor \(x\). Specify how repeated-root expressions are represented and whether the degenerate interval is included. |
| `1969_B4` | Any covering rectangle can be enlarged indefinitely. Restore the proof that area \(1/4\) suffices. |
| `1982_A5` | I reproduced the sharp minimum \(1/1155220446\) at \((1321,1322,661,873843)\). The stored proof's \(1+bc/\lfloor b-a\rfloor\) gives nonintegral \(2102.5\) for \((a,b,c)=(1,3,1401)\). The correct minimizing denominator is \(1+\lfloor bc/(b-a)\rfloor=2102\). |

## Claims independently reproduced

| Evidence | Result |
|---|---|
| Experiment 09 patch application | All before-strings matched the supplied audit JSON. JSON and CSV edits agreed. All five Lean files compiled, with every main theorem depending on `sorryAx`. All five nonvacuity lemmas passed without it. |
| Experiment 10 oracle replay | All eight generated diffs matched the supplied diffs byte for byte. All seven before/after checker results reproduced under Python 3.12.3. |
| Expanded generator checks | G047 passed \(p=2,\ldots,1000\). G070 numerical boxes passed \(k=2,\ldots,100000\). G092 passed \(c=1,\ldots,100000\), including all 66 equality boundaries. |
| Experiment 08 Lean replay | All 32 primary files, both combined secondary groups and the linked zero-function check passed Lean 4.22 with the nine pinned dependencies and only the allowed axioms. |
| Experiment 08 corrected ledger | 32 distinct identifiers, 123 frozen boxes, 10 proved, 18 disagreements, one unproved and three unformalizable. The exact 95% interval for 10/32 is 16.12%–50.01%. |
| Experiment 08 report | Reconstructed the report, CSV and corrections JSON byte for byte from supplied receipts. Confirmed 674 comparison records, 14/22 explicit templates disagreeing in each group, 18 proposed corrections and the reported compiler-time totals. |
| Experiment 07 arithmetic | Reproduced 2,762 eligible slots, all displayed point-estimate drops, Spearman correlations 0.98654748 and 0.96490001, and the displayed Kendall and Pearson correlations. |

The corrected Experiment 08 pilot appropriately withdraws the earlier 32/32 result. Its ten positive proofs remain subject to the stated mathematical readings, including the P02 and P08 naming ambiguities and P07's specified-region limitation.

## What I could not verify

- The complete released datasets, historical branch contents, PutnamBench source files and full generator test suite. The pinned snapshot omits `data/`, `src/generate_variations.py` and `src/variation_guard.py`.
- Experiment 07's raw replay outputs, gold self-check scores, 41 false-positive examples, bootstrap intervals, tokenizer behavior and reviewer reconciliation. Its experiment directory is absent.
- Experiment 09's raw rescoring outputs and independent confirmation of every released variation's wording. The supplied comparison CSV and review transcripts provide partial evidence.
- Historical checkout provenance, subscription billing, privately recorded model settings, human approval or repository landing. I inspected the supplied receipts and reproduced the available computations locally.
- Final strongest-family approval of the revised generator patches. The supplied review explicitly records Claude Fable 5.1 as pending, and no subsequent approval of the rewritten G081 was supplied.

VERDICT: DO-NOT-MERGE

## cursor-grok reply (seat not ok: no-verdict; not counted as a verdict)

Model: Grok 4.7. Thinking effort: not exposed in this session.

The five Experiment 09 data patches were applied in scratch with `apply_proposals_dryrun.py` against `qa_input/Putnam_AXIOM_Original_v3_audit_branch_61cba2f.json`. The seven Experiment 10 diffs were checked on a scratch copy of `src/variations/`. Independent arithmetic supports the intended mathematics of `1947_12`, `2022_B1`, `1962_11`, `1938_13`, and the seven generator keys after patching. One proposed data fix still extracts an incomplete boxed key.

## Blocker

**1. `1940_3` still extracts a boxed key that omits `n=1`.**

`experiments/09_lean4_statement_and_key_verification_522_originals_100_templates_start_17Dec2026/expt_v1/proposals/patches.json` stores a fuller key:

```json
"after": "\\begin{cases}\\text{any continuous }f:I\\to\\mathbb R,&n=1,\\\\ Ce^{Bx},\\quad C,B\\in\\mathbb R,\\ B^{n-1}=n,&n\\in\\mathbb Z,\\ n\\ge2.\\end{cases}"
```

The same file’s solution edit boxes only the `n≥2` family:

```latex
\boxed{f(x)=Ce^{Bx},\qquad C,B\in\mathbb R,\quad B^{n-1}=n}
```

`apply_proposals_dryrun.py` applies only `problem_edits` and `solution_edits`. It never writes the `key` field. After the dry run, the patched problem is:

```text
Let $n$ be a fixed positive integer, and consider real-valued continuous functions $f$ on a nonempty open interval $I\subseteq\mathbb R$.
```

and the last boxed answer is `f(x)=Ce^{Bx},\qquad C,B\in\mathbb R,\quad B^{n-1}=n`.

Counterexample: for `n=1` the displayed equation is `\int f = \int f`, so every continuous `f` works, including `f(x)=x`. That function is absent from `Ce^{Bx}`. For `n=1` one also has `B^{n-1}=B^0=1` for every `B`, so the boxed formula does not even recover the `n=1` case. The dataset stores the key as the last boxed string in `solution`.

`PROPOSAL_LIST.md` records the gap and still treats the item as signed:

```text
The patch's boxed answer covers n>=2 only; the n=1 case is in the key text.
```

```text
Each fix below was proposed by one model family and the exact text was then checked by both
```

`experiments/10_.../expt_v1/qa/codex_signoff.md` later required the missing box:

```text
1940_3 — ACCEPT_WITH_CHANGE. ... the only final box still omits n=1, despite the patched question expressly including it.
```

That required change is absent from the dry-run output. `lean/1940_3_proposed.lean` also states only `hn : 2 ≤ n`.

The old key is wrong: for `n=3`, `f=-√3 e^{-√3 x}` satisfies `(h^3)'=f^3`. The patch repairs the odd-`n` branch and still leaves the extracted answer incomplete.

## Major

**2. `2005_A2` is described with a false `n=1` count.**

`PROPOSAL_LIST.md`:

```text
Key 2^{n-2} is right for n>=2; at n=1 the count is 1/2
```

`expt_v1/results/summary.md` repeats:

```text
2005_A2: key 2^(n-2) is right for n>=2; at n=1 the count is 1/2.
```

The audit-branch problem includes `n=1`. Exhaustive rook-tour enumeration on the `3×n` grid gave counts `0,1,2,4` for `n=1,2,3,4`. The stored solution already says `the answer is 0 for n=1`. The value `1/2` is `2^{1-2}`, which is the defective formula, and the count is `0`. Both family reviews in `proposals/reviews/2005_A2/` state that the count is `0`.

**3. Experiment 10 reports `69 of 101` wrong G072 cases; 68 boxed answers fail.**

`experiments/10_.../results.md`:

```text
| G072 (2015_A2) | n/a (code) | 69 of 101 | 0 | exact recurrence plus all-k period check mod primes below 181 |
```

Unpatched `putnam2015.py` boxes `181` for every `num` in `0..100`. Independent recurrence plus trial division found 68 boxed mismatches, including `num=0` (`a_0=1`) and every `num` with `gcd(num,6)≠1`. `verify_patches.py` then appends one extra wrong entry when the solution lacks the words `periodic` / `smallest odd prime factor` or still contains `k=403`:

```python
if not all_k_ok or not sentence or hard403:
    wrong.append(("all_k_or_text", all_k_ok, sentence, hard403))
```

`verify_before.json` records `"wrong": 69` and `"hardcoded_403_in_text": true`. The table line `69 of 101` counts that text flag as a 69th draw.

The technical-report fragment disagrees with itself. `paper_latex_and_notes/mega_tech_report/results/10_variation_generator_fix_proposals_for_exp09_findings.tex` headline:

```text
before: 30/59, 68/101, 20/3000
```

and body:

```text
$69/101$ (G072)
```

**4. The `28 passed, 1 skipped` claim has no log, and this snapshot cannot rerun those tests.**

`experiments/10_.../results.md`:

```text
Existing tests on the patched copy: 28 passed, 1 skipped.
```

`tests/test_variation_generators.py` imports `generate_variations` and reads `data/Putnam_AXIOM_Original_v3.json`. This snapshot has neither `src/generate_variations.py` nor that data file, and Experiment 10 stores no pytest transcript.

**5. The G070 patch leaves a generator draw that still crashes.**

`src/variations/putnam2014.py`:

```python
'k': generators.RandomInt(1, 100_000)
...
assert k > 1, f'Error: k = {k} must be a positive integer greater than 1.'
```

On the patched scratch copy, `putnam_2014b2(..., k=1)` raised `AssertionError: Error: k = 1 must be a positive integer greater than 1.` The oracle in `verify_patches.py` checks only `k` from 2 to 60. `PROPOSAL_LIST.md` says the generator `must be fixed before any redraw`.

**6. The revised G081 solution still carries the rejected induction writeup.**

`putnam2018.py.diff` changes the question and the closing sentence, and leaves the double-induction paragraph in place. After patching, a scratch render still contained `double induction`. Codex’s required repair in `codex_signoff.md` was:

```text
Replace the solution's faulty induction and “maximum” language with the weighted-sum argument.
```

The new question asks for the weighted-sum bound, and the boxed value `2^{11}(2018/2048)^7` matches that bound. The leftover induction still claims `a(k,n) < 2^n (2018/2048)^k` from the base `n-k ≤ 0` and `n=k=1`. The oracle checks one instance, `length=7`, `total_sum=4`.

**7. The G072 solution asserts minimality of 181 and omits the modular table Codex required.**

Patched scratch solution for `num=7`:

```text
For each odd prime $p<181$ the sequence $a_n \bmod p$ is periodic and none of its terms $a_{5k}$ with $k$ coprime to $6$ is $0 \bmod p$, so $181$ is the smallest odd prime factor.
```

`codex_signoff.md` required the period/zero table to be inserted. Independent modular iteration reproduced that table: every zero index for odd primes below 181 is even or divisible by 3. The mathematical claim holds. The shipped solution states it and does not show it. The patch also rewrites `num` (`0` becomes `1`, `100` becomes `101` and asks for `a_505`), which `RESULTS_generator_fix_proposals.md` discloses.

**8. Experiment 09 claims a both-family sign-off that the later Codex review withdrew for `1940_3`, and Experiment 10 still lacks the Claude half.**

`patches.json` marks `1940_3` with `"both_families_endorse_final_text": true`. The OpenAI stage-C note says `The patched solution and key agree.` The dry-run box and the unused `key` field disagree. `qa/README.md` states:

```text
Trigger Rule 43 status: Codex half done. The Claude half (Fable 5.1 at max) has not run
```

The same README says G081, G072, and G091 were revised after that Codex review and re-checked by the oracle. No second Codex pass on the revised diffs is in `expt_v1/qa/`.

**9. Experiment 08 `results.md` still publishes the withdrawn `32/32` claim.**

The file opens by withdrawing that claim, then keeps a historical table:

```text
| Step 1 & 2b: Stratified Lean 4.22.0 + Mathlib Pilot | `high` | `32 / 32` (`DONE`) | **`32/32` (`100.0%`) `PROVED`**
```

and a leftover closer:

```text
**TLDR-end:** [putnam-axiom: lean4-gold-audit] Proved `32/32` stratified Putnam-AXIOM pilot items and `11/11` dual formalizations
```

`pilot_repair/results.csv` has 10 `PROVED`, 18 `DISAGREES`, 1 `FORMALIZED_UNPROVED`, 3 `UNFORMALIZABLE`. The corrected Clopper–Pearson interval `16.12%–50.01%` for `10/32` matches a SciPy beta computation. The live headline is repaired. The historical `32/32` sentences remain in the same results file.

**10. Experiment 09 cites a rescoring file that is not in the snapshot.**

`expt_v1/results/summary.md`:

```text
`rescore_proposed_originals.csv`: the five originals with a proposed key change, scored with the Experiment 02 raw outputs of 7 models ... Strict matches: 0 of 7 for all five under the proposed keys
```

No `rescore_proposed_originals.csv` is present.

## Minor

**11. `verify_after.json` does not pin the patched sources.**

The recorded `pkgroot` is `/tmp/pa10_work`. `verify_before.json` records `/Users/brandomiranda/putnam-axiom/src`. Neither file stores source hashes. A scratch rerun reproduced the reported wrong-counts, including after-patch zeros. That rerun used the local scratch tree, and the stored JSON still does not identify the bytes that produced the committed numbers.

**12. Several human-item defects are real, and the packet leaves them unresolved.**

- `1941_2`: stored box `\frac{n^n - 1}{n - 1} e^{nx} + e^x`. At `n=2`, `x=0` that value is `4`. The derivative formula `e^{nx}∑_{j=0}^{n-1} n^j` gives `3`.
- `1940_12` solution: `\sum \frac{\alpha_i^2}{a} = \sum \frac{\beta_i^2}{b} = \sum \frac{\gamma_i^2}{c} = 1`. Orthogonal unit columns give `\sum α_i^2=1`. The later identity `OP^2 = (1/a)∑α_i^2 + ...` needs that unit-column fact.
- `1969_B4` asks `Find the maximum area covered by a closed rectangle such that any curve of unit length can be covered by it.` Any larger rectangle also covers the curve, so that covering-area set has no maximum. The stored box is `1/4`.
- `1982_A5` problem text ends with `find the lowerbound of r.\]`. The claimed sharper point `(1321,1322,661,873843)` gives `r=1/1155220446`. Maximizing Codex’s denominator `b^2(1983-b)+b` over integers `b=2..1982` also peaks at `1155220446` when `b=1322`.
- `1941_4` solution writes `f(x) = (x - a)(x - c)` after translating `b` to `0`, dropping the factor `x`.

**13. Residual generator text and oracle limits.**

- Patched G070 still contains a hard-coded `\,dx` while the integration variable is `{x}`.
- Patched G047 still says `all terms are positive`; the `k=0` term is `1`.
- G045’s oracle grid uses side fractions in `[0,1/2]` only. A finer `[0,1/2]` grid still bottomed at `1/4`, matching the midpoint construction. The finite grid is a regression check.
- G091’s coarser trapezoid recomputation gave `μ_n (3/2)^n` starting at `0.25` and increasing through `n=7`. That supports the patched constant `1/4` for the rewritten question.
- `src/variations/putnam2022.py` still contains `<<<<<<< HEAD`. The 2022_A1 box remains `2 \ln\left(2 - \frac{2}{{a}}\right) - 2`. Experiment 10 correctly declines to recommend `putnam2022.py.diff`.

**14. Proposal Lean files compile only as statements with `sorry`.**

`PROPOSAL_LIST.md` says each listed Lean file `compiles with Lean 4.22 + Mathlib; the theorem is sorry`. The files do contain `sorry`. Compilation was not rerun here.

## What checked out

- `1947_12`: `c=25`, `(0,24,18)` lies on `x^2+y^2+(z-25)^2=625`, and `xu=yv=zc` forces `0=24v=450`. The patched locus matches the solution’s own sphere-minus-circles-plus-origin description.
- `2022_B1`: for `P=x+x^2`, `b_2=3/2`, while the old box `k(k-1)a_1^{k-2}a_2` equals `2`. The patched multinomial box is the coefficient of `x^k` in `e^{P(x)}`.
- `1962_11`: the dry-run problem becomes `consider the following lower and upper bounds: (3n+1)/(2n+2) < sum < 2 and return the sum of the two`. For `n=2..20` the named bounds hold, and `n=2` sums to `19/6`. All 16 malformed `\binom` occurrences were replaced.
- `1938_13`: `a=b=c=1`, `A=5/3`, `B=C=0` gives `h=0.6`, `m=5/3`, old distance `-0.4`, true distance `0`. The patched box is `h max{0,1-m}`.
- Patched G070 boxes for `k=2,3,4,5` are `log 9/8`, `log 16/12`, `log 25/16`, `log 36/20`.
- Patched G092 returns `2` at `c=1` and `67` at `c=98021=g(66)`. There are 20 square-pyramidal values in `1..3000` and 66 in `1..100000`.
- Experiment 08 replay JSON records exit 0 for the 32 primary files, a DualV timeout at 180s, and a later DualV pass at 360s. The `14/22` explicit-template mismatch count matches `results.csv`.
- Experiment 08 `REPORT.md` mixed counts `162/256/2/20`, `42/47/5/3`, `38/63/5/4` match the replay JSON.

## Could not check

- Lean 4.22 + Mathlib compilation of the five proposal statements. The default `lean` on this machine is 4.18.0; the theorems are `sorry` in any case.
- The claimed pytest result `28 passed, 1 skipped`.
- Released variation rows and `data/` keys. The review instruction excluded `data/` for the originals, and the released v3/v4 files are absent.
- `rescore_proposed_originals.csv` and the Experiment 02 raw model outputs.
- Experiment 07 numbers in `paper_latex_and_notes/mega_tech_report/results/07_lm_harness_rylan_math_verify_and_reasoning_replay.tex`. No Experiment 07 working files are in this snapshot.
- Codex session logs, Claude Fable 5.1 max review, and any human check.
- Byte-level identity of `/tmp/pa10_work` with the committed diffs, beyond reproducing the oracle counts on a scratch apply.
- A full unrestricted integer search for the `1982_A5` minimum. The Codex reduction and the displayed attaining point were checked.
- Companion Google Docs.

The other four proposed data fixes and the seven generator keys are close to the intended mathematics. The `1940_3` proposal still lands an extracted boxed answer that omits a case the patched problem includes, after the second-family review required that box to be completed.

VERDICT: DO-NOT-MERGEThe background check that hung on the exhaustive `1982_A5` search was stopped. The review used a faster replacement run: the claimed point `(1321,1322,661,873843)` gives `r = 1/1155220446`, and the reduced denominator peaks at the same value.

The Mega QA findings from that review still stand, including the `1940_3` boxed-key gap.

VERDICT: DO-NOT-MERGE
