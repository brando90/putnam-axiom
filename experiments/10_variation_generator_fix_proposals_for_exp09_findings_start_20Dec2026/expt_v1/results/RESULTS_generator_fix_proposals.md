# Seven proposed generator fixes, checked against independent oracles (12-20-2026)

**TLDR:** All seven patches (after a light QA by one Codex reviewer, verdict MERGE as proposals) pass their key and rendering checks (before: 30 of 59 keys wrong for G070 plus TeX and domain defects, 68 of 101 inputs for G072 plus one wording defect, 20 of 3000 for G092, and one ill-posed question each for G045, G047, G081, G091). The checks do not certify question wording. They are proposals only: nothing in `src/` or `data/` changed, and no human has reviewed them. A four-seat mega QA of the first version returned DO-NOT-MERGE; this version fixes its Exp 10 findings (see [qa/MEGA_QA_12-20-2026.md](../qa/MEGA_QA_12-20-2026.md)).

## What each patch does
| Generator | Defect (from Experiment 09) | Patch |
|---|---|---|
| G045 (1973_A1) | Asks for the "lowest non-zero value of n"; key is 1/4 | Asks for the largest n guaranteed for every choice of points |
| G047 (1975_B5) | Prints f_n = x f_n', which contradicts f_0 = e^x | Prints f_{n+1} = x f_n' |
| G070 (2014_B2) | Switch point uses integer division, wrong for even k; substituted multi-digit limits lose their TeX braces (`\int_1^10`); stale `dx`; k = 1 crashes | Key is the reduced log((k+1)^2/(4k)); switch point (k+1)/2 shown as a fraction when k is even; braced limits; the differential follows the drawn variable; k drawn from 2 |
| G072 (2015_A2) | Key 181 holds only when gcd(num, 6) = 1; text hard-codes k = 403 | Moves num up to the next value coprime to 6 (and at least 1); text uses that multiplier and the drawn sequence name, and argues that every zero index of a_n mod an odd prime below 181 is even or divisible by 3 (computed over a full period; the table itself is not printed) |
| G081 (2018_B6) | Question asks a cardinality; key is the bound 2^M (2018/2048)^L | Asks for the upper bound on the set size obtained by summing the weights 2^{-s}; the induction is replaced by the weight identity (first draft rejected by the second-family review and rewritten). Caveat: a redraw can describe an empty set (196 of 4,000 draws for seeds 0..3999, when the sum exceeds 10 times the length; the weighted-bound key is unaffected) |
| G091 (2021_B6) | "Smallest possible value of mu" has no fixed answer; key was (1/4)(2/3)^c; solution defines mu as E[X-1/2], which is 0 by symmetry | Asks for the largest C with mu_n >= C (2/3)^n for n = 0..c; key 1/4; mu uses the absolute value; consecutive triplets; c_2021 drawn from 1 |
| G092 (2023_A1) | Loop uses < where the problem says > (off by one at square pyramidal c) | Loop uses <= |

## Evidence
Before/after counts are in [verify_before.json](verify_before.json) and [verify_after.json](verify_after.json). The existing tests `tests/test_variation_generators.py` and `tests/test_variation_not_near_copy.py` give 28 passed, 1 skipped on a copy with the seven patches and `putnam2022.py` left excluded ([transcript](pytest_patched_seven_12-20-2026.txt)). `apply_patches.py` leaves 2022 untouched unless `--include-2022` is passed; with it the exclusion test fails.

## Caveats
- **`putnam2022.py` is not recommended.** [putnam2022.py.diff](../patches/putnam2022.py.diff) only resolves the merge conflict (keeping the round()-based side). The file then compiles, but its solution text is still wrong (Experiment 08 proposed ln(4/a^2) - 2 for the original 2022_A1 key but marked it to investigate; it is unproven), and the exclusion test fails until it is un-excluded. Leave it excluded until the solution is rewritten.
- G072's fix changes the meaning of `num` (it is moved to a valid value), so a redraw is not a plain uniform draw over 0..100.
- G081 and G091 are rewordings of the question. Whether they still match the intended Putnam problem is a human decision.
- G081's check is exact: the weight identity sum_n a(L,n) 2^{-n} = (1009/1024)^L is verified with fractions for L = 1..8, and the exact count a(7,11) = 210 is below the bound 1847.0.
- G072: no odd prime below 181 divides a_{5k} for any k coprime to 6 (period check modulo each prime), so 181 is the smallest odd prime factor for every allowed multiplier.
- A second-family review (GPT-6 Astra, ultra) is in [qa/](../qa/README.md). It rejected my first G081 patch and required changes to G072 and G091; all three are revised. The Claude Fable 5.1 max half is pending.
- Released rows and `data/` are unaffected; these change only what a future redraw would produce.
