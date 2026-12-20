# PROTOCOL (recorded 12-20-2026, after development; not a pre-registration)

**Inputs.** The seven generators named in `PROPOSAL_LIST.md` "Generator fixes" (Experiment 09, commit 9ce5bf2) at `main` 3348511.
**Models and spend.** None. Pure CPU checks, Python 3.12.3, numpy, sympy, scipy. Thinking effort: n/a (no model calls in the checks; the patches were drafted by Claude Sonnet 5.5 at high effort).
**Oracles.** G092: least n with n(n+1)(2n+1)/6 > c for c = 1..3000. G070: closed form log((k+1)^2/(4k)) for k = 2..60 plus a linear-programming cross-check on a 4,000-cell grid for six k values. G072: smallest odd prime factor of a_{5*num} from the exact recurrence for num = 0..100. G047: truncated double sum equals e^{p e} for p = 1, 2, 3. G045: grid minimum of the area ratio is 1/4. G081: (updated) exact weight identity sum_n a(L,n) 2^{-n} = (1009/1024)^L for L = 1..8 and a(7,11) = 210 below the bound. G091: mu_n (3/2)^n is nondecreasing with minimum 1/4 at n = 0, over 25 levels.
**Pass criterion.** Zero wrong cases for the patched copy, and all existing generator tests pass with `putnam2022.py` left excluded.
**Not claimed.** Faithfulness to the original Putnam problems; that is a human decision.

**Honesty note.** The oracles were written alongside the patches. Two thresholds changed after first runs: the G081 tightness bound moved from 1% at k = 300 to 1.5% at k = 2000 (the first value was too tight for finite k), and the G070 check compares the boxed value numerically rather than as text. One earlier threshold was relaxed after a first run (the 1% bound, since retired).

**Update 12-20-2026 11:40 CST.** A GPT-6 Astra (ultra) review found my oracles inadequate for G081, G047 and parts of G072, and rejected my first G081 patch. The G081 oracle is now exact (weight identity, exact count, generated question and box), G072 has an all-k modular check, G047 compares the generated box, and the checker exits non-zero on a failure. The earlier "tight to 1.5%" G081 check is retired.

**Update 12-20-2026 13:10 CST.** After a four-seat mega QA: G070 checks rendered TeX and the k domain; G072 checks the index mapping, variable names and every zero index of a_n modulo odd primes below 181, and counts exceptions as failures; G081 uses an in-range instance and requires the induction to be gone; the checker records source hashes; it exits non-zero on any failure or wording defect. These checks test keys and listed phrases only, not whether a question matches the intended problem.
