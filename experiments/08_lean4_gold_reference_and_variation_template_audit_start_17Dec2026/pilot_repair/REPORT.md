# Putnam-AXIOM Lean gold pilot · 12-17-2026

[Experiment 08](../results.md) · [Frozen-key ledger](results.csv) · [Proposals for review](corrections.json) · [Build receipts](logs/lean_gold_check/rebuild_20261217_134908/build.json)

**Stop at the pilot.** Of the 32 inherited records, 10 are PROVED (31.25%), 18 have status DISAGREES because at least one frozen key fails, 1 is FORMALIZED_UNPROVED and 3 are UNFORMALIZABLE as written. The exact 95% Clopper–Pearson interval for the proved fraction is 16.12% to 50.01% under binomial sampling. Selection targeted known issues, so this interval does not estimate corpus quality. The earlier claim of 32 verified records is withdrawn.

The unit is an inherited identifier. Thirteen original questions and 22 explicit templates overlap at 1970_A6, 1950_9 and 2018_A1. The ledger holds all 123 frozen boxes, including five sets per template. A contradiction in any one set determines the group status. An unresolved binding or impossible hypothesis with no definite contradiction takes precedence over agreement on other sets. Only PROVED qualifies as verified under the stated readings. None of the proposed changes is approved for publication. No reference labels changed and no four-reviewer or two-family acceptance is claimed.

## What was checked

The [manifest](../expt_v1/data/inventory_manifest.json) freezes main at 47398a5. The original file `data/Putnam_AXIOM_Original_v3.json` contains 522 final boxed strings in the solution field, 318 numerical and 204 algebraic. Under `data/Putnam-AXIOM_Variations_v4/`, `original.json` holds 100 matched originals and `test.json` holds 500 final boxes, 310 numerical and 190 algebraic. Their types are 315 variable, 180 constant and 5 significant. [Inventory receipts](logs/lean_gold_check/inventory_final.json) confirm all six manifest hashes, including the alternate snapshots. The canonical generator is `src/generate_variations.py` with the registered functions in `src/variations/putnam*.py`, tree a42ffb09d90b05a8c9666a2b4bb35927a3c248f5. Of 105 registered functions, 100 are active in v4. Five have no v4 rows (2001_A6, 2001_B6, 2004_A1, 2019_A4 and 2021_A6).

The older variation directories, archives, audit draft 61cba2f and v5 draft fa39be4 are provenance only. Their answers cannot substitute for the frozen boxes. No result from another experiment enters this ledger. The inherited inventory records 295 matches to PutnamBench, all with proof holes. Searches at /tmp/PutnamBench, ~/PutnamBench, ~/compfiles and in the pinned Mathlib Archive found no local proof source to adopt. This repair builds on Experiment 08 and imports no external problem statements.

A fresh checkout of origin/main at [5e26407](https://github.com/brando90/putnam-axiom/commit/5e26407667c5b5872a9988c24e21fa1ca8c89b3f) rebuilt every pilot source with Lean 4.22.0 and Mathlib 79e94a0. The only reused Lean artifacts were public dependency packages. All nine Git revisions and tracked package files were checked against the lock. The bundled checker compiled each primary source and inspected every listed declaration with `#print axioms`. Only propext, Classical.choice and Quot.sound were allowed. The checks reject proof holes and unnamed examples. The ten positive records have actual witnesses and theorems refuting perturbed answers. The discussion below describes my reading of the English, which type checking cannot certify. [Before](logs/lean_gold_check/before_build.json) and [after](logs/lean_gold_check/after_build.json) receipts cover the data, generator and original evidence.

The linked **original** 1947_2 is evidence for P04 only. The [existing Lean file](../expt_v1/lean/PutnamAxiom/Resume_1947_2_Zero.lean) and [independent arithmetic](logs/lean_gold_check/zero_numeric.json) reproduce the zero counterexample. The original solution already notes the 0⁰ issue. There is no 33rd input.

## Evidence by record

Each heading corresponds to one CSV row. The linked source gives the exact hypotheses and the wrong-answer theorem. The [template arithmetic](logs/lean_gold_check/numeric_v.json) and [original arithmetic](logs/lean_gold_check/orig_numeric.json) retain the values and controls. A finite numerical test supplies corroboration only. Corrections retain per-set witnesses even when the group also has a matching or ambiguous set.

### P01 · 1938_11 · UNFORMALIZABLE

[P01.solves](lean/P01.lean) · For any nonzero parameter k the shortest normal chord has length 3√3 |k|, with distinct endpoints and equality attained. In set 5, y² = 2yx describes two lines. There is no unique intended parabola.

Rename the parameter in set 5 and require it to be nonzero.

### P02 · 1939_2 · PROVED

[P02.solves](lean/P02.lean) · The other point has abscissa −2a. Distinctness excludes a = 0. The actual derivatives force multiplier 4 and reject 2. In set 1 the requested multiplier y is a scalar distinct from the dummy ordinate in the curve equation.

### P03 · 1939_6_i · FORMALIZED_UNPROVED

[P03.signed_integral](lean/P03.lean) · For positive radius r the no-slip trace gives signed integral 2πr². The specification uses the measure of the bounded components off the trace. The integral-to-measure theorem remains open. On the unit circle, equal images of distinct z,w under 2z+z⁻² would force |z+w| = 2, impossible. Turning this simplicity argument and Green’s theorem into the measure identity is still needed in Lean. A disk bound rejects 10πr².

Keep the box pending the enclosed-area proof.

### P04 · 1947_2 · DISAGREES

[P04.complete](lean/P04.lean) · The continuous zero function needs value 0 at x = 0. Lean gives 1 for 0⁰ and the source treats it as undefined. Some displayed variables are free. With the arguments properly quantified, continuity and equality at any nonzero anchor determine the whole function, including the zero branch.

Bind both arguments, use the requested x and anchor c ≠ 0. Return 0 when f(c) = 0 and f(c)^((x/c)²) otherwise. Avoid f as an argument name in set 3.

### P05 · 1947_10 · UNFORMALIZABLE

[P05.impossible](lean/P05.lean) · The mean squared modulus at ±R and ±iR is at least R⁶, exceeding R² in sets 1, 2, 3 and 5. No coefficient pair exists there. Only set 4 has R = 1 and the unique pair (0,0). A conditional implication alone would pass every answer on the impossible inputs.

Review the intended radius. Restrict the input circle to radius 1 if that was intended.

### P06 · 1947_11 · DISAGREES

[P06.repaired](lean/P06.lean) · The frozen a+b+c+d uses stale symbols. The four integers 8, 9, 11, 12 admit root 10 and require 40. For set 1, taking (a,b,c,d) = (1,2,3,4) gives 10 instead of 40. The distinct signed divisors of 4 give the sum rule for the displayed integers.

Sum the four integers actually named in each question. Bind the polynomial variable and root separately.

### P07 · 1948_2 · PROVED

[P07.solves](lean/P07.lean) · For externally touching spheres with positive unequal radii the two double tangencies identify the bounding planes. Integrating the annular sections of the open region gives 4πr²R²/(3(r+R)). Equal radii would give a cylinder. Lean rejects the negative volume.

### P08 · 1952_1 · PROVED

[P08.solves](lean/P08.lean) · Clearing denominators for every reduced rational and using parity proves the root set empty, also for degree zero. The count 1 fails. The index i in set 2 is local and n in set 5 denotes a function when applied and a degree in exponents. These overloaded names need editorial review.

### P09 · 1955_1 · PROVED

[P09.solves](lean/P09.lean) · For distinct primes the only integer relation is the zero triple. All five pairs meet the hypotheses. The set after excluding zero is empty, rejecting count 1.

### P10 · 1965_A5 · PROVED

[P10.solves](lean/P10.lean) · For every positive size, valid orders are exactly the permutations whose new entry is adjacent to an earlier one. Contiguous prefixes force the final entry to be an endpoint. The two disjoint branches give 2^(n−1), excluding 4 at n = 5. Direct enumeration through 8 gives 1, 2, 4, 8, 16, 32, 64, 128.

### P11 · 1966_A2 · DISAGREES

[P11.unbounded](lean/P11.lean) · A 3–4–5 triangle has inradius 1 and attains 49/36 > 1. Lean also constructs a family unbounded at inradius 1. Set 4 reuses r as a side.

No finite upper bound exists. Change the answer accordingly and rename the colliding side. A lower-bound question would be a different problem.

### P12 · 1966_B1 · DISAGREES

[P12.refutes](lean/P12.lean) · A strictly interior square of side L−2 gives 4(L−2)² > 4L for every frozen L ≥ 5. Independent arithmetic uses side L−1. A route to the upper bound is to bound each squared coordinate increment by L times its absolute value. Convexity should bound total variation by 2L per coordinate. That step remains unproved in Lean.

Reject 4L. Investigate 4L², which the containing square attains if the boundary is allowed. Do not accept it without an upper-bound proof.

### P13 · 1970_A5 · DISAGREES

[P13.template](lean/P13.lean) · In set 1, b names the shortest axis. At semiaxes (5,3,2) a circle of radius 3 fits and no larger circle fits. Sets 2, 4 and 5 leave b unbound and set 3 collides with x. The theorem uses three ordered positive semiaxes.

Return the middle semiaxis under the displayed ordering. Rename the parameter x in set 3.

### P14 · 1970_A6 · DISAGREES

[P14.solves](lean/P14.lean) · For lengths (1,2,3) the mean minimum is 3/8. The frozen expression gives 9/4, even larger than the shortest interval. Lean integrates the joint distribution and also rejects the swapped formula.

Integrate the product of (1−t/Lᵢ) from 0 to the shortest length for positive Lᵢ. P14.answer gives the normalized polynomial.

### P15 · 1989_A1 · DISAGREES

[P15.solves](lean/P15.lean) · The alternating numeral with two ones is b²+1. All longer ones factor and the single digit 1 is not prime. For each of the five frozen bases b²+1 is composite, contradicting count 1.

Return the primality indicator of b²+1 for b ≥ 2. Use 0 for all five boxes.

### P16 · 1993_A1 · DISAGREES

[P16.solves](lean/P16.lean) · The two positive intersections of ax−bx³ with the horizontal line and the equal-area integral determine the height uniquely. At (63,28) the required 21√(3/2) differs from 27.61676392789957. All five decimals differ by more than 3/4.

Use (a/3)√(2a/(3b)) for positive a,b.

### P17 · 1998_A1 · DISAGREES

[P17.solves](lean/P17.lean) · All four upper corners on the cone force s/√2 = R(1−s/h). None of the five boxed sides satisfies this condition. The positive solution is unique and attained for a centered square.

Use √2 Rh/(h+√2 R) for positive radius R and height h.

### P18 · 2001_A4 · DISAGREES

[P18.solves](lean/P18.lean) · All boxes are negative at the five areas K. In affine coordinates the three independent side fractions satisfy the midpoint constraints only at (√5−1)/2. Their determinant gives a positive area.

Multiply the whole unit-area answer by K, giving K(7−3√5)/4.

### P19 · 2020_A1 · DISAGREES

[P19.template](lean/P19.lean) · Decimal coverage and injective counting require a multiple of four ones for the factor 101 and enough trailing zeros for 2 and 5. Sets 1, 3, 5 require 1245239249921875012, 3187804925004, 12452391867968760 respectively. Sets 2 and 4 agree.

For divisor N = 2^x 5^y 101 and digit cap N, use z = max(x,y), k = floor((N−z)/4) and k(N+1−z)−2k(k+1). Replace only sets 1, 3 and 5.

### P20 · 2021_A1 · DISAGREES

[P20.allSizes](lean/P20.lean) · Sets 2 and 3 need 9904 and 20094 jumps to (34663,34663) and (70329,70329), two fewer than the keys. The proof covers the 12 jumps, the lower bound, attainment and all small exceptions. Sets 1, 4 and 5 agree.

For nonnegative n use 2 ceil(n/7) plus 2 exactly for n in {2,3,4,6,11,13,18}. Correct only sets 2 and 3.

### P21 · 1938_3 · DISAGREES

[P21.refutes](lean/P21.lean) · At t = 2 the velocity is (11,33), so 1210 exceeds 12². The cubic derivative of y is unbounded. Refuting the maximum does not settle the separate inflection claim.

State that there is no finite maximum over the full motion. Review the inflection request separately.

### P22 · 1947_8 · UNFORMALIZABLE

[P22.negative](lean/P22.lean) · The text says closed interval (0,1) but samples f(1). With no endpoint constraint, zero inside and f(1) = 2 gives error 2 at M = n = 1. With endpoint continuity the proposed M/n is a loose bound. Integrating M times the distance to each right endpoint yields M/(2n), attained by f(x) = Mx. Lean rejects M/(3n) under both readings.

Specify [0,1], continuity at the endpoints and whether the least bound is required.

### P23 · 1950_9 · DISAGREES

[P23.template](lean/P23.lean) · N counts sampled years in the question and successful years in the solution. For 400 years beginning in 2000, Wednesday counts for the original and sets 1–5 are 57, 57, 57, 57, 56, 58. N/400 would give 1 for each.

Specify the first year and divide hits by sampled years. P23.corrected uses whole Gregorian cycles and a remainder. For a uniform 400-year cycle divide the listed counts by 400.

### P24 · 1974_A6 · PROVED

[P24.solves](lean/P24.lean) · For positive n a monic integer polynomial of degree k taking multiples of n everywhere exists exactly when n divides k!. Forward differences and a falling factorial cover negative as well as positive inputs. For one million the least degree is 25, excluding 24.

### P25 · 1988_A1 · PROVED

[P25.solves](lean/P25.lean) · With coordinates ordered (y,x), the region has width 2(1+|y|) for |y| ≤ 1. Its Lebesgue area is 6. The proposed control 4 fails.

### P26 · 1990_A1 · PROVED

[P26.solves](lean/P26.lean) · The recurrence and all three initial values determine n!+2^n by induction. The perturbation n!+3^n gives 105 instead of 40 at n = 4.

### P27 · 1996_A2 · DISAGREES

[P27.corrected](lean/P27.lean) · The midpoint radii about the midpoint of the centers cover exactly [1,2]. The frozen 2 is the outer radius. The difference is 1.

Replace 2 with 1.

### P28 · 2012_A5 · DISAGREES

[P28.refutes](lean/P28.lean) · Four distinct valid pairs have total weight at least 15, excluding 13. Exact enumeration below weight 6 and translation over the field of five elements give first weights 3, 4, 4, 6. The general classification remains open here.

Review 17 as the requested sum. Supply a separate classification proof for the full question.

### P29 · 2016_A1 · PROVED

[P29.solves](lean/P29.lean) · Factorial divisibility is necessary by a monomial and sufficient for every integer polynomial and evaluation point. The first positive order for 2016 is 8. Order 7 fails.

### P30 · 2018_A1 · DISAGREES

[P30.template](lean/P30.lean) · The six ordered pairs exhaust the positive solutions, including each reversal. Both coordinate sums are 1702521, so the ratio is 1. The stored 344407/1705848 and its reciprocal fail.

Return 1 for the original and each consistent renaming. Include all six ordered pairs from P30.pairs.

### P31 · 2019_A1 · PROVED

[P31.solves](lean/P31.lean) · Nonnegativity, the obstruction modulo 9 and explicit triples give exactly the attainable integers below 50. Summing once per value gives 952 and rejects 1225.

### P32 · 2022_A1 · DISAGREES

[P32.refutes](lean/P32.lean) · At a = 1/2 the log argument is −2. The expression is undefined. Even totalized logarithms fail the necessary reflection symmetry. At a = 3/5 the two stationary intercepts sum to log(100/9)−2.

Investigate log(4/a²)−2. Prove the two threshold inequalities and intersection counts before accepting a replacement.

## Independent statements

The historical alternate list hardcodes positions 1, 6, 10, 12, 14, 17, 18, 26, 27, 30 and 32. Only 6, 10, 30 and 32 overlap the specified draw. A fresh `random.Random(20261217).sample(range(1,33),11)` gives 6, 19, 11, 13, 2, 10, 29, 32, 24, 28 and 30 when positions are numbered from one in ledger order.

Claude Code used claude-opus-5-5 with **Thinking effort** high through the eligible Stanford subscription. The first [request](logs/lean_gold_check/second_timeout.json) timed out at 285 seconds without a usable result. The fresh one-turn [input](logs/lean_gold_check/blinded_input.txt) contained the questions and keys with tools off, no prior proofs or solutions. All 11 [returned definitions](logs/lean_gold_check/second.json) match the tracked namespaces. The subsequent proofs can use primary lemmas. Independence covers statement drafting only. The final receipt audit uses deterministic checks, with Thinking effort n/a. No second model review or benchmark acceptance was run.

Both statements accept the frozen answer for P02, P10, P24 and P29 and reject the controls. The remaining seven expose contradictions, not double acceptance. The [secondary original checks](lean/DualO.lean) refute P28, P30 and P32. Even totalizing the logarithm in P32 breaks symmetry. The [secondary template checks](lean/DualV.lean) refute P11 and resolve P06 and P13 only after distinguishing renamed from literal keys. P06 accepts the sum of the four bound integers and rejects the literal free-symbol sum. P13 calls the middle radius gold, but its wrong candidate is exactly the shortest axis in frozen set 1. It rejects that candidate. P10 now counts actual permutations through a bijection. The [P19 bridge](lean/Bridge19.lean) rejects both the frozen key and a separate wrong value for the first modulus. P19's secondary definition covers only set 1. The primary proof covers all five. Earlier comments about partial checks in DualV precede the appended proofs.

## Generator checks

The released set fails the near-copy guard on 198 of 500 rows. The regression script passed the applicable tests and skipped unavailable v5. A logged defect-audit override kept those rows visible. No dataset was regenerated. For each explicit template, [generator.py](generator.py) drew 20 samples with seeds 42|identifier|1 through 42|identifier|20, forced boundary parameters and switched bindings, then read the five frozen sets. It decoded the rendered text independently of the supplied parameters. [Individual cases](logs/lean_gold_check/generator_cases.jsonl) include the emitted box, test and comparison. [Projections](projections.py) check those numerical comparators against hand translations of the Lean formulas using the supplied parameters. The parser and translations are outside Lean. See the [projection counts](logs/lean_gold_check/projections1.json).

Each cell lists matches / mismatches / ambiguous bindings / infeasible problems. The 2016_A1 row is an auxiliary check of the renaming generator for an original-only record. It is excluded from the totals.

| Template | Thinking effort | Lean evidence | Sample | Edge | Frozen |
|---|---|---|---|---|---|
| 1938_11 | n/a | [P01.solves](lean/P01.lean) | 18 / 0 / 2 / 0 | 1 / 0 / 1 / 0 | 4 / 0 / 1 / 0 |
| 1939_2 | n/a | [P02.solves](lean/P02.lean) | 20 / 0 / 0 / 0 | 1 / 0 / 1 / 0 | 4 / 0 / 1 / 0 |
| 1939_6_i | n/a | [P03.signed_integral](lean/P03.lean) | 20 / 0 / 0 / 0 | 2 / 0 / 0 / 0 | 5 / 0 / 0 / 0 |
| 1947_2 | n/a | [P04.complete](lean/P04.lean) | 0 / 20 / 0 / 0 | 0 / 5 / 0 / 0 | 0 / 5 / 0 / 0 |
| 1947_10 | n/a | [P05.impossible](lean/P05.lean) | 0 / 0 / 0 / 20 | 2 / 0 / 0 / 3 | 1 / 0 / 0 / 4 |
| 1947_11 | n/a | [P06.repaired](lean/P06.lean) | 0 / 20 / 0 / 0 | 0 / 2 / 0 / 0 | 0 / 5 / 0 / 0 |
| 1948_2 | n/a | [P07.solves](lean/P07.lean) | 20 / 0 / 0 / 0 | 2 / 0 / 0 / 0 | 5 / 0 / 0 / 0 |
| 1952_1 | n/a | [P08.solves](lean/P08.lean) | 20 / 0 / 0 / 0 | 1 / 0 / 1 / 0 | 4 / 0 / 1 / 0 |
| 1955_1 | n/a | [P09.solves](lean/P09.lean) | 20 / 0 / 0 / 0 | 3 / 0 / 0 / 0 | 5 / 0 / 0 / 0 |
| 1965_A5 | n/a | [P10.solves](lean/P10.lean) | 20 / 0 / 0 / 0 | 2 / 0 / 0 / 0 | 5 / 0 / 0 / 0 |
| 1966_A2 | n/a | [P11.unbounded](lean/P11.lean) | 0 / 20 / 0 / 0 | 0 / 1 / 1 / 0 | 0 / 4 / 1 / 0 |
| 1966_B1 | n/a | [P12.refutes](lean/P12.lean) | 0 / 20 / 0 / 0 | 0 / 3 / 0 / 0 | 0 / 5 / 0 / 0 |
| 1970_A5 | n/a | [P13.template](lean/P13.lean) | 0 / 20 / 0 / 0 | 0 / 2 / 0 / 0 | 0 / 4 / 1 / 0 |
| 1970_A6 | n/a | [P14.solves](lean/P14.lean) | 0 / 20 / 0 / 0 | 0 / 2 / 0 / 0 | 0 / 5 / 0 / 0 |
| 1989_A1 | n/a | [P15.solves](lean/P15.lean) | 4 / 16 / 0 / 0 | 2 / 2 / 0 / 0 | 0 / 5 / 0 / 0 |
| 1993_A1 | n/a | [P16.solves](lean/P16.lean) | 0 / 20 / 0 / 0 | 0 / 5 / 1 / 0 | 0 / 5 / 0 / 0 |
| 1998_A1 | n/a | [P17.solves](lean/P17.lean) | 0 / 20 / 0 / 0 | 2 / 2 / 0 / 0 | 0 / 5 / 0 / 0 |
| 2001_A4 | n/a | [P18.solves](lean/P18.lean) | 0 / 20 / 0 / 0 | 1 / 2 / 0 / 0 | 0 / 5 / 0 / 0 |
| 2020_A1 | n/a | [P19.template](lean/P19.lean) | 7 / 13 / 0 / 0 | 4 / 4 / 0 / 0 | 2 / 3 / 0 / 0 |
| 2021_A1 | n/a | [P20.allSizes](lean/P20.lean) | 13 / 7 / 0 / 0 | 19 / 12 / 0 / 0 | 3 / 2 / 0 / 0 |
| 1950_9 | n/a | [P23.template](lean/P23.lean) | 0 / 20 / 0 / 0 | 0 / 3 / 0 / 0 | 0 / 5 / 0 / 0 |
| 2018_A1 | n/a | [P30.template](lean/P30.lean) | 0 / 20 / 0 / 0 | 0 / 2 / 0 / 0 | 0 / 5 / 0 / 0 |
| 2016_A1 | n/a | [P29.solves](lean/P29.lean) | 20 / 0 / 0 / 0 | 1 / 0 / 1 / 0 | 3 / 0 / 2 / 0 |
| 22 explicit | n/a | Mixed | 162 / 256 / 2 / 20 | 42 / 47 / 5 / 3 | 38 / 63 / 5 / 4 |

Each of these 14 templates produced at least one mismatch in each of the three groups. 1947_2, 1947_11, 1966_A2, 1966_B1, 1970_A5, 1970_A6, 1989_A1, 1993_A1, 1998_A1, 2001_A4, 2020_A1, 2021_A1, 1950_9, 2018_A1.

The comparison covers 537 generated probes and 110 frozen rows for explicit templates, plus 22 generated and five frozen for 2016_A1. Of 559 generated probes, 462 check answer values, 22 check signed area only, 44 check witnesses only, 23 are infeasible and eight have ambiguous names. The parser conservatively flags the reused scalar y and the overloaded n even where a conventional reading determines the answer. P03 lacks an enclosed-area proof and P12 lacks a universal upper bound. P05 and P11 cannot supply the requested functions over the stated domains. P01, P04, P06, P13 and P23 need explicit domain or binding decisions. A comparison involving a repaired reading does not certify the original text.

## Coverage outside the pilot

Draft comparison uses file order with an identifier check. Variation labels changed and one out-of-scope identifier changed from 1976_A4 to 1976_A3. These are coverage counts only. No extra problem was solved. The full missing lists for problem text, box or any field are in the [inventory](logs/lean_gold_check/inventory_final.json). The protocol also names 1955_6 and 1971_B4, outside this cohort.

For originals, the pilot covers 9 of 37 changed boxes across 9 of 37 identifiers. Outside this scope are 1938_13, 1938_9, 1939_11, 1941_9, 1942_4, 1948_10, 1953_10, 1954_14, 1956_4, 1960_8, 1962_11, 1969_A3, 1970_A3, 1970_B1, 1971_A3, 1971_B5, 1974_A3, 1974_B6, 1975_A4, 1989_B3, 1992_A4, 1995_B3, 1996_A1, 2007_B3, 2015_B2, 2018_B6, 2021_B6, 2023_A6.

For variation templates, the pilot covers 65 of 93 changed boxes across 17 of 24 identifiers. Outside this scope are 1972_B2, 1975_A4, 2013_B6, 2014_B2, 2021_B6, 2023_A6, 2023_B3.

Counting changes to either the question or the box gives 9 of 94 original rows and 83 of 215 variation rows across 21 of 61 templates. Including any other field gives 98 original changes and 500 variation changes, including metadata.

## Time and cost

The inherited limit was 600 seconds and five compile-repair cycles per problem. The CSV sums the logged primary compiler wall times in the [prior log](logs/lean_gold_check/prior_times.json) and the repair receipts, including failures and repeated checks. It lists prior and repair invocations separately. I used failed primary compiles as the observable count of repair cycles. Successful checks and unchanged replays are also visible. The ignored historical worker log was available locally. Its dated primary command lines and file hash are preserved in prior_times.json so replay requires no local copy. The original log does not identify all source revisions, so the historical number of distinct edits is unknown. P23 reaches five cumulative failures. Some records have more than five total invocations counting successful checks. The largest cumulative primary compiler time is 283.417 seconds. The total is 2584.263 seconds, averaging 80.76 per record. These process times can overlap. Drafting time and historical unlogged overhead cannot be reconstructed per item. No further proof cycles are running.

The clean build took 502.04 seconds overall. Its 32 primary files took 353.96 seconds combined, averaging 11.06 seconds and ranging from 2.77 to 49.34. Individual numerical timings and replay seconds appear separately in the CSV. The two shared second-statement requests took 285 seconds to timeout and 135.09 seconds to return. Secondary development compiles took 49.075 seconds combined. These shared costs are not duplicated across rows. The subscription incurred $0 in paid API charges per record. The successful response reports a list-price estimate of $0.36975 for the batch. No price was returned for the timeout and there is no measured per-item subscription charge.

For planning only, at the observed serial replay rate, 522 originals plus 105 registered templates would take about 1.93 hours for primary checks with a warm dependency cache. At 600 seconds per cell the nominal serial proof budget would be 104.5 hours before shared checks. Drafting, review and future costs are unknown. No additional run is authorized.

## Reproduction from GitHub

Use Git, Python 3.11 or newer, uv and elan. From a clean main checkout, enter this directory and run the following commands. They use only tracked sources and public dependencies. The build downloads the locked Lake packages and Mathlib cache when needed. The build records its child commands and outputs in a new timestamped folder. For a quick check of the committed receipts alone, run `python3 report.py` and `uv run --python 3.12 --with sympy==1.14.0 python projections.py`.

```sh
python3 build.py
run=$(ls -dt logs/lean_gold_check/rebuild_* | head -1)
python3 record.py "projection_$(basename "$run")" uv run --python 3.12 --with sympy==1.14.0 python projections.py "$(basename "$run")"
python3 record.py "report_$(basename "$run")" python3 report.py --replay "$(basename "$run")"
```

The prior_times.py extraction was a one-time provenance step. The optional historical inventory command in the checkpoint requires the two draft Git objects. The core build and result checks do not. [report.py](report.py) checks the frozen keys, proof hashes and declarations, the blinded source, numerical results, generator cases, status headings and correction IDs. [judgments.py](judgments.py) records the human-language interpretation used by the report.

## Decision at the pilot boundary

1. **PASS** · The ledger has exactly 32 distinct identifiers and one nonblank status each.
2. **PASS** · The [clean build](logs/lean_gold_check/clean_build.json) checks all primary sources, both secondary groups and the linked case. All ten positive claims have witnesses and core-only axiom reports.
3. **PASS** · All ten positive specifications reject actual wrong answers in Lean and the independent checks.
4. **FAIL** · The sample and edge comparisons ran. The missing area and polygon theorems, infeasible hypotheses and unbounded request prevent complete function verification.
5. **PASS** · Each of the 18 disagreements has a counterexample or independent result and a review-only proposal.
6. **PASS** · The report generator checks all 32 heading and status pairs against the CSV and recounts the four categories.
7. **PASS** · The frozen data, generator and historical proof directory have no tracked changes. See the [diff receipt](logs/lean_gold_check/after_build.json).
