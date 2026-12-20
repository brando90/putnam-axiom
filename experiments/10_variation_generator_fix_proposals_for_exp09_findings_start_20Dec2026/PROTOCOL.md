# PROTOCOL (recorded 12-20-2026, after development; not a pre-registration)

**Inputs.** The seven generators named in `PROPOSAL_LIST.md` "Generator fixes" (Experiment 09, commit 9ce5bf2) at `main` 3348511.
**Models and spend.** None. Pure CPU checks, Python 3.12.3, numpy, sympy, scipy. Thinking effort: n/a (no model calls in the checks; the patches were drafted by Claude Sonnet 5.5 at high effort).
**Oracles.** G092: least n with n(n+1)(2n+1)/6 > c for c = 1..3000. G070: closed form log((k+1)^2/(4k)) for k = 2..60 plus a linear-programming cross-check on a 4,000-cell grid for six k values. G072: smallest odd prime factor of a_{5*num} from the exact recurrence for num = 0..100. G047: truncated double sum equals e^{p e} for p = 1, 2, 3. G045: grid minimum of the area ratio is 1/4. G081: max over n of (a(2000,n)/2^n)^(1/2000) lies between 0.985 times and 1.0 times 1009/1024. G091: mu_n (3/2)^n is nondecreasing with minimum 1/4 at n = 0, over 25 levels.
**Pass criterion.** Zero wrong cases for the patched copy, and all existing generator tests pass with `putnam2022.py` left excluded.
**Not claimed.** Faithfulness to the original Putnam problems; that is a human decision.

**Honesty note.** The oracles were written alongside the patches. Two thresholds changed after first runs: the G081 tightness bound moved from 1% at k = 300 to 1.5% at k = 2000 (the first value was too tight for finite k), and the G070 check compares the boxed value numerically rather than as text. No oracle was loosened to make a failing patch pass.
