# Seven proposed generator fixes, checked against independent oracles (12-20-2026)

**TLDR:** All seven patches reach zero wrong cases on their oracle (before: 30 of 59 for G070, 68 of 101 for G072, 20 of 3000 for G092, and one ill-posed question each for G045, G047, G081, G091). They are proposals only: nothing in `src/` or `data/` changed, and no human has reviewed them.

## What each patch does
| Generator | Defect (from Experiment 09) | Patch |
|---|---|---|
| G045 (1973_A1) | Asks for the "lowest non-zero value of n"; key is 1/4 | Asks for the largest n guaranteed for every choice of points |
| G047 (1975_B5) | Prints f_n = x f_n', which contradicts f_0 = e^x | Prints f_{n+1} = x f_n' |
| G070 (2014_B2) | Switch point uses integer division, wrong for even k | Key is log((k+1)^2/(4k)); switch point (k+1)/2 shown as a fraction when k is even |
| G072 (2015_A2) | Key 181 holds only when gcd(num, 6) = 1; text hard-codes k = 403 | Moves num up to the next value coprime to 6 (and at least 1); text uses that multiplier |
| G081 (2018_B6) | Question asks a cardinality; key is the bound 2^M (2018/2048)^L | Asks for the smallest constant c in |S| <= 2^M c^L and the bound |
| G091 (2021_B6) | "Smallest possible value of mu" has no fixed answer; key was (1/4)(2/3)^c | Asks for the largest C with mu_n >= C (2/3)^n for n = 0..c; key 1/4 |
| G092 (2023_A1) | Loop uses < where the problem says > (off by one at square pyramidal c) | Loop uses <= |

## Evidence
Before/after counts are in [verify_before.json](verify_before.json) and [verify_after.json](verify_after.json). The existing tests `tests/test_variation_generators.py` and `tests/test_variation_not_near_copy.py` give 28 passed, 1 skipped on the patched copy.

## Caveats
- **`putnam2022.py` is not recommended.** [putnam2022.py.diff](../patches/putnam2022.py.diff) only resolves the merge conflict (keeping the round()-based side). The file then compiles, but its solution text is still wrong (Experiment 08 found the 2022_A1 key should be ln(4/a^2) - 2), and the exclusion test fails until it is un-excluded. Leave it excluded until the solution is rewritten.
- G072's fix changes the meaning of `num` (it is moved to a valid value), so a redraw is not a plain uniform draw over 0..100.
- G081 and G091 are rewordings of the question. Whether they still match the intended Putnam problem is a human decision.
- The oracle for G081 shows the constant is tight to within 1.5% at k = 2000, and the bound holds strictly; the exact value 1009/1024 follows from the generating function but was not machine-proved.
- Released rows and `data/` are unaffected; these change only what a future redraw would produce.
