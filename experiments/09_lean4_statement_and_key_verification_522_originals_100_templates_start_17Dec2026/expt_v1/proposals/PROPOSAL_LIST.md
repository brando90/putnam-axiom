# Experiment 09 follow-up: proposal list for main

Proposals only. Nothing in `data/` is edited on this branch and PR #9 is not merged (Brando, via the coding agent, 12-18-2026: edits need the strongest Claude and Codex to sign off, Trigger Rule 43).
Each fix below was proposed by one model family and the exact text was then checked by both: Claude Opus 5.5 (Claude Code) and GPT-6 Astra high (Codex). No human has checked any of it. Raw reviews: `reviews/<item>/`.
Patches apply to the audit branch text (tip `61cba2f`). Dry run: `python3 apply_proposals_dryrun.py --data <Putnam_AXIOM_Original_v3.json> --out <copy>` (refuses to write under data/).

## Proposed fixes (5)

- 1940_3 (orig, Exp 09 `wrong_key`, label `plain_wrong_key`): Key c*A*e^{Ax} misses f = c*A*e^{-Ax} for odd n (n=3: f = -sqrt3*e^{-sqrt3 x} satisfies the condition, exact check) and the n=1 case; boxed answer in the solution is incomplete. Fix text: first version signed by Claude only; Codex asked for a scope sentence (continuous f on an open interval, n a positive integer) and the amended text was then signed by both. The patch's boxed answer covers n>=2 only; the n=1 case is in the key text.
  - Edits: 1 problem, 1 solution (see `changelog_proposed.csv`). Lean statement: `lean/1940_3_proposed.lean` (compiles with Lean 4.22 + Mathlib; the theorem is `sorry`, as in the experiment).
- 1947_12 (orig, Exp 09 `wrong_key`, label `edge_or_parameter_dependent`): Boxed key is the whole sphere; the true locus (and the solution's own text) is the sphere minus the great circles x=0 and y=0, plus the origin; empty for c=0. Counterexample: c=25, point (0,24,18) lies on the sphere but no u,v exist.
  - Edits: 0 problem, 1 solution (see `changelog_proposed.csv`). Lean statement: `lean/1947_12_proposed.lean` (compiles with Lean 4.22 + Mathlib; the theorem is `sorry`, as in the experiment).
- 2022_B1 (orig, Exp 09 `wrong_key`, label `plain_wrong_key`): Boxed key k(k-1)a_1^{k-2}a_2 is an intermediate step of the proof (an even integer), not b_k. b_k is the multinomial sum over m_1+2m_2+...+n m_n = k of prod a_j^{m_j}/m_j!. Original Putnam 2022 B1 is a prove-it problem; a human may prefer restoring that form.
  - Edits: 0 problem, 3 solution (see `changelog_proposed.csv`). Lean statement: `lean/2022_B1_proposed.lean` (compiles with Lean 4.22 + Mathlib; the theorem is `sorry`, as in the experiment).
- 1962_11 (orig, Exp 09 `problem_defect`, label `problem_defect_underdetermined`): 'Find the upper and lower bound' does not determine the key (7n+5)/(2n+2): other valid bound pairs give other sums (n=2: 3 vs 19/6). The patch names the lower bound (3n+1)/(2n+2) in the problem, keeps the key, and fixes the \binom typography in the solution (5 substitutions, every occurrence).
  - Edits: 2 problem, 5 solution (see `changelog_proposed.csv`). Lean statement: `lean/1962_11_unchanged.lean` (compiles with Lean 4.22 + Mathlib; the theorem is `sorry`, as in the experiment).
- 1938_13 (orig, Exp 09 `over_constrained`, label `edge_or_parameter_dependent`): Minor incompleteness: the key's distance part h(1-m) is negative when m>1 (a=b=c=1, A=5/3, B=C=0: true distance 0, key -2/5), while the solution's own text says 0 there. Patch boxes h*max{0,1-m}; the condition m<1 is unchanged. Claude first judged model mistake, then endorsed Codex's patch in the second round.
  - Edits: 0 problem, 1 solution (see `changelog_proposed.csv`). Lean statement: `lean/1938_13_proposed.lean` (compiles with Lean 4.22 + Mathlib; the theorem is `sorry`, as in the experiment).

## Unclear, a human decides (6)

- 1940_12 (orig, Exp 09 `wrong_key`, label `edge_or_parameter_dependent`): Director-sphere key is necessary and, under the solution's stated projective-tangency convention (asymptotic planes tangent at infinity), complete. Under strict Euclidean tangency some degenerate-hyperboloid points are excluded. Claude: convention dispute, not an error. Codex: real error, patch adds an exclusion. Needs a human ruling on the tangency convention.
- 1941_2 (orig, Exp 09 `problem_defect`, label `convention_dependent`): Both reviewers derive the nth derivative as e^{nx}(1+n+...+n^{n-1}). The stored key is the sum of the official answer's two case branches, as the dataset-wide line 'if there are ranges return their sum' asks; at n=2, x=0 the derivative is 3 and the key gives 4. Claude: real error (propose a single closed form, drop the line). Codex: key follows the stated instruction, leave. Needs a human ruling on that convention.
- 1941_4 (orig, Exp 09 `problem_defect`, label `convention_dependent`): The algebra of the key (x-b)^2(2x-a-c) is correct. The 'add all forms' instruction is representation-dependent (renaming the repeated root gives a different sum). Claude: leave, optional clarity edit. Codex: real, add a convention sentence. Needs a human choice.
- 1969_B4 (orig, Exp 09 `problem_defect`, label `problem_defect_underdetermined`): Both reviewers agree the statement is defective: it asks for a 'maximum' area but covering rectangles of any larger area also work, so there is no maximum; the source is a 'show that area 1/4 suffices' proof problem. Remedy disagrees: Claude restores the proof wording and reclassifies the item as proof; Codex sets the key to 'no maximum exists'. A human must pick.
- 1982_A5 (orig, Exp 09 `problem_defect`, label `problem_defect_underdetermined`): The source is a proof problem (show r > 1/1983^3). As 'find the lowerbound', 1/1983^3 is a valid strict lower bound but not the sharp one (exact minimum 1/1155220446 at (1321,1322,661,873843), exact search). Claude: real error, patch asks for the minimum. Codex: the key is a valid bound as stated, leave. Needs a human choice.
- 2005_A2 (orig, Exp 09 `over_constrained`, label `edge_or_parameter_dependent`): Key 2^{n-2} is right for n>=2; at n=1 the count is 1/2 (blind Mac QA also found it). Claude: the stored solution treats n=1 separately and the flag is about the Lean hypothesis 2<=n, leave. Codex: the problem includes n=1, so the key omits a valid case. Needs a human ruling on whether n=1 is in scope.

## Rejected, model mistake: released data is right (8)

- G070 (tmpl, Exp 09 `wrong_key`, label `main_only_wrong_key`): Keys on the audit branch (61cba2f) are right for all five released rows (log((k+1)^2/(4k)), exact Fraction check). Main's older keys for rows 350-352 (e.g. 35760400/11960) are wrong; the audit branch already holds the fix. The generator is wrong for even k and must be fixed before any redraw.
- G072 (tmpl, Exp 09 `wrong_key`, label `edge_or_parameter_dependent`): All five released rows have index 5m with m coprime to 6, so 181 is right (exact recurrence). Key is wrong only on unreleased generator draws (num with gcd(num,6) != 1, num=0).
- G081 (tmpl, Exp 09 `wrong_key`, label `edge_or_parameter_dependent`): Released rows 405-409 ask for the bound 2^M (1009/1024)^L and the keys match it exactly (weighted-sum identity plus 9k+1 lower bound). The flagged defects are in the generator's question text, which no released row uses.
- G092 (tmpl, Exp 09 `wrong_key`, label `parameter_dependent_generator_bug`): Keys 43, 51, 10, 60, 64 are right for all released rows (boundary sums checked). The generator's strict-inequality loop is off by one only when c is a square pyramidal number (66 values in 1..100000), none in the release.
- G045 (tmpl, Exp 09 `problem_defect`, label `generator_only_defect`): Released rows 225-229 ask for the largest universal n and every key is 1/4 (exact check). Only the generator's functional_q ('lowest non-zero value of n') is ill-posed, which no released row uses.
- G047 (tmpl, Exp 09 `problem_defect`, label `generator_only_defect`): Released rows 235-239 state f_{n+1}(x) = x f_n'(x) and keys e^{pe} are right. Only the generator's functional_q prints f_n = x f_n' (contradicts n=0), which no released row uses.
- G091 (tmpl, Exp 09 `problem_defect`, label `generator_only_defect`): Released rows 455-459 ask for the largest C with mu_n >= C (2/3)^n over a range that includes n=0; key 1/4 is right (equality at n=0). Main's older keys (1/4)(2/3)^M are wrong and the audit branch already fixed them; the generator question text is defective for new draws.
- 2006_B6 (orig, Exp 09 `over_constrained`, label `formalization_only`): Key ((k+1)/k)^k is the right limit for every admissible reading (both reviewers, exact recurrence argument); the flag is about the Lean hypothesis, not the dataset.

## Generator fixes to make before any template is redrawn (not data edits)
- G070: even k breaks the generator formula (use top (k+1)^2, denominator 4k, switch point (k+1)/2).
- G045: functional_q should ask for the largest value of n, not the lowest non-zero value.
- G047: functional_q should read f_{n+1}(x) = x f_n'(x).
- G072: draw num odd, not divisible by 3, and nonzero; do not hard-code k = 403.
- G081: bind the set name in the question and ask for the bound, not "maximum cardinality".
- G091: the question asks for the "smallest possible mu" with a key that is wrong for c >= 1; drop or fix.
- G092: change the loop condition to `<=` (off by one when c is a square pyramidal number).

## Needs Brando
- Merge to main (audit branch / PR #9): not done here.
- Send Yuval the reply: not done here.
- A ruling on the six unclear items and on the "return their sum" convention (1941_2).
