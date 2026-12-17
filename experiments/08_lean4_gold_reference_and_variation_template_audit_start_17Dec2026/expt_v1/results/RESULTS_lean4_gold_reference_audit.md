# Lean 4 + Mathlib Verification Report for Putnam-AXIOM Gold Reference Answers and Functional Variation Templates (As of 12-17-2026 12:42:27 CST)

## Resume validation — As of 12-17-2026 12:49:24 CST

**Status: BLOCKED — pilot faithfulness gate failed; full-corpus run incomplete.**
Deployment `deploy_34e33ccc148b4738b2035ece4e174a5d`; actual Codex model `gpt-6-astra`, **Thinking effort: high**, read from this session's turn context. The older `gpt-6.2-astra` worker description was a planned configuration, not evidence of the actual model.

The existing library builds, but this does not establish faithful benchmark verification. `P04_Var_1947_2` assumes a positive anchor and proves a proposed function satisfies an equation; it omits continuity in its specification and does not prove uniqueness. The original problem permits the continuous zero function. A new Lean 4.22.0 module, `Resume_1947_2_Zero.lean`, proves that function satisfies the exact functional equation and refutes the unqualified gold formula at zero. All four declarations pass `lean_check.py` with only core axioms. SymPy 1.14.0 independently checks one exact counterexample (zero invalid/skipped). Both systems totalize 0^0 as 1; the source solution instead calls it undefined. This exception was already acknowledged in the source solution and is not claimed as a novel mathematical discovery.

The previous 32/32 faithful-PROVED headline is withdrawn pending statement repair and reassessment. Historical compilation receipts and row statuses are preserved; `faithfulness_gate` prevents interpreting those compilation statuses as full acceptance. Other inspected reductions, including `P10_Var_1965_A5`'s binomial-sum definition instead of an explicit count of valid permutations, need a proved bridge before certification. No claim is made that all other pilot items fail.

The ledger has 33 rows: 32 inherited plus one original counterexample. No batch of ten new wave items completed. The frozen denominator remains 105 template + 522 original cells; unattempted cells remain pending, not fabricated as FORMALIZED_UNPROVED or UNFORMALIZABLE. This is an error/partial exit under runbook exit handling, not corpus completion or quota exhaustion. Weekly usage at preflight was 64%, below the 80% ceiling. No released data or generator was edited, and no paid model API calls were made.

**Evidence:** `expt_v1/logs/lean_gold_check/resume_1947_2_zero_receipt.json`, `resume_1947_2_zero_numeric.json`; command `uv run --python ~/.local/bin/python3.12 --with sympy==1.14.0 python expt_v1/scripts/check_zero_function.py`. Reproduce Lean via the checkpoint command. Deterministic full build succeeded; compilation is distinct from statement faithfulness. No statistical extrapolation is made from this single exact counterexample.

**Recovery:** fix the pilot's omitted cases and missing mathematical bridges before using its rows as a skip list; keep draft reference changes staged until the required two-family acceptance. Then resume the original wave order with per-item 600-second/five-cycle limits and fresh stop/meter checks. The companion Doc connector returned HTTP 403 permission denied; this dated section is the pending sync payload.

## Historical record (superseded acceptance and active-worker claims)

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/08_lean4_gold_reference_and_variation_template_audit_start_17Dec2026/expt_v1/REPORT.md>
**Companion Google Doc (12-17-2026):** <https://docs.google.com/document/d/17GCMGbj1tHNf34gOgPM-VgZf6vw6lKOTCYIA3T2Cbs4/edit>

**TLDR:** Machine-checked `32/32` (`100.0%`) stratified Putnam-AXIOM pilot items (`20` parameterized functional variation templates and `12` Originals) plus `11/11` independent second formalizations (`44/44` total Lean 4.22.0 + Mathlib modules, `0` `sorry`, core axioms only) and audited all `105` Python variation generators across `2,000` draws. On canonical `main`, `24/32` (`75.0%`) targeted pilot items are mathematically proved FALSE (`DISAGREES`: switched variables, `i^2 = -1` collisions, unnormalized probability integrals, missing area/radius scaling, float truncation, vacuous `|z| = r` complex domains, and upper-vs-lower bound inversions, while `8/32` controls pass on `main`), `0/24` key-buggy Python generators in `src/variations/` were patched by prior branches, and `origin/v5-release-05dec` (PR #9) still ships `74` unpatched buggy answer keys.

## 1. Inventory and Cross-Branch Audit (Step 0)

- **Pinned toolchain:** `leanprover/lean4:v4.22.0` (`Lean 4.22.0`, `arm64-apple-darwin23.6.0`, commit `ba2cbbf09d49`) with `mathlib4` `v4.22.0` in `expt_v1/lean/`.
- **Canonical `main` datasets (`47398a5`):** `522` Originals in `data/Putnam_AXIOM_Original_v3.json` (`318` numerical, `204` algebraic; `522/522` have `\boxed{...}` keys), `100` matched Originals in `data/Putnam-AXIOM_Variations_v4/original.json`, and `500` generated variations in `data/Putnam-AXIOM_Variations_v4/test.json` (`315` `variable`, `180` `constant`, `5` `significant`).
- **Python variation generator inventory (`src/variations/putnam*.py`):** `51` year modules (`putnam2022.py` excluded due to unresolved merge-conflict markers), registering **`105` templates** (`100` active in `v4`/`v5` plus `5` orphan templates missing from `Original_v3`: `2001_A6`, `2001_B6`, `2004_A1`, `2019_A4`, `2021_A6`). Requires Python 3.12 due to PEP 701 nested f-strings in `putnam1947.py`.
- **External Lean 4 formalizations (`PutnamBench` & `compfiles`):** `295/522` (`56.5%`) Putnam-AXIOM Originals match a `PutnamBench` file (`247` with `_solution` definitions, **`0/295` proved without `sorry` in PutnamBench**), while `153/522` pre-1962 Putnam-AXIOM problems (`1938`–`1961`) lie outside `PutnamBench`'s `1962`–`2023` range and `0` Putnam proofs exist in `compfiles`. Every `PROVED` item below is a complete zero-`sorry` Lean 4 proof checked against Putnam-AXIOM's exact wording.
- **Critical cross-branch gap:** `origin/audit/dataset-key-text-fixes-2026-12-10` (`61cba2f`) patched static JSON keys on `37/522` Originals and `93/500` `v4` variation rows across `24` templates, but touched **`0` lines in `src/variations/`**; meanwhile `origin/v5-release-05dec` (`fa39be4`, open PR #9) retains **`74` variation rows** with byte-identical `v4` problem statements and unpatched buggy `v4` keys.

## 2. Pilot & Parameterized Template Verification Results (Steps 1 & 2)

| Metric | Count / Rate | Notes |
|---|---:|---|
| Foreground builder model & thinking effort | `Gemini 4 Carbon (High)` (`high`) | Autonomous Wave 1–4 worker: `codex-vals` `gpt-6.2-astra` (`high`) |
| Pilot items evaluated (`20` templates + `12` Originals) | `32 / 32` (`100.0%`) | Stratified across `1938`–`2023`, 8 topic families, `variable`/`constant`/Original |
| Lean 4 `PROVED` rate (verified true answer + negative control) | `32 / 32` (`100.0%`) | Verified by `lean_check.py` (`0 sorry`, core axioms only) and full `lake build PutnamAxiom` |
| Canonical `main` key `DISAGREES` count in targeted pilot | `24 / 32` (`75.0%`) | Targeted Yuval/audit-flagged bugs (`24`) + `8` clean `main`-key controls (`2` with generator symbol-collision defects) |
| Draft `audit_2026-12-10` static JSON key agreement on pilot | `32 / 32` (`100.0%`) | Static JSON keys agree, though `2018_A1` prose sum `1705848` != `1702521` and `1966_A2` v5/generator wording remain broken |
| Independent `SymPy` / `numeric_check.py` agreement with Lean | `32 / 32` (`100.0%`) | Symbolic integrals/algebra, exact rationals, exhaustive BFS, random numeric checks |
| Dual-formalization faithfulness checks (`>= 1/3` random subset) | `11 / 11` (`100.0%`) | `11/32` (`34.4%`) re-formalized independently (`Alt_P01`–`Alt_P11`); all accept gold & reject wrong keys |
| Mean `lean_check.py` compile + axiom-check wall time per module | `27.62 s` (`$0.00` API spend) | Pre-built Mathlib `v4.22.0` cache; 6-core parallel execution |

## 3. Novel Bugs Caught by Lean 4 + Generator Verification

1. **Vacuous complex domain (`1947_10`, `PutnamAxiom/P05_Var_1947_10.lean`):** `src/variations/putnam1947.py` (`putnam_1947b4`), `main` `v4` rows `55–57, 59`, and `v5-release-05dec` ask for $a + b$ when $P(z) = r z^2 + a z + b$ satisfies $|P(z)| = r$ for every $|z| = r$ ($r \in \{38, 65, 88, 99\}$). Theorem `vacuous_generator_r_ge_2` proves in Lean 4 that **no complex pair $(a,b) \in \mathbb{C}^2$ exists for any $r \ge 2$** because $|P(r)|^2 + |P(-r)|^2 + |P(ir)|^2 + |P(-ir)|^2 = 4 r^6 + 4 r^2 |a|^2 + 4 |b|^2 > 4 r^2$.
2. **Upper-bound vs. lower-bound inversion (`1966_A2`, `PutnamAxiom/P11_Var_1966_A2.lean`):** `Original_v3`, `putnam1966.py`, and `v5` ask for the *upper bound* of $(p-a)^{-2} + (p-b)^{-2} + (p-c)^{-2}$ while boxing $1/r^2$. Theorems `lower_bound_solves` and `no_finite_upper_bound` prove $1/r^2$ is the greatest *lower* bound and the expression is unbounded above ($+\infty$) for fixed inradius $r > 0$.
3. **Bidirectional lattice hop bug (`2021_A1`, `PutnamAxiom/P20_Var_2021_A1.lean`):** `putnam2021.py` assumes symmetric $(3,4)+(4,3)$ pairing with strict `<`, overcounting by $+2$ hops on `2/7` of all integers ($n \equiv 0, 6 \pmod 7$, e.g., $N=34663 \to 9904$ via $4954(3,4)+4949(4,3)+(5,0)$, not $9906$) and undercounting by $-2$ hops on $n \in \{2,3,4,11,18\}$, while printing false inequalities (`40 > 7 \times 7`) in its generated proofs.
4. **Double arithmetic failure in `2018_A1` (`PutnamAxiom/P30_Orig_2018_A1.lean`):** Canonical `main` key `344407/1705848` (retained in `v5`) not only drops the 6th symmetric pair $(1358114, 673)$ from the numerator (`344407`), it also mis-adds the 6-pair denominator (`1705848` instead of the exact Lean-verified sum `1,702,521` = `344407 + 1358114`). By swap symmetry (`symmetry_implies_equal_sums`), the true ratio is `1`.
5. **Missing exponent & unbound variable in `1947_2` (`PutnamAxiom/P04_Var_1947_2.lean`):** `putnam1947.py` omits `^2` when `i == 1` (`f(1)^x`, refuted by `neg_control`) and emits unbound `{x}` instead of `x` for `i > 1`.
6. **Negative triangle area (`2001_A4`), wrong cone rationalization (`1998_A1`), unnormalized survival integral (`1970_A6`), linear-instead-of-quadratic polygon bound (`1966_B1`), IEEE-754 float keys (`1993_A1`, `2020_A1`), hardcoded composite-base prime count (`1989_A1`), `i^2 = -1` symbol collisions (`1939_6_i`, `1948_2`), and unrenamed parameter switches (`1938_11`, `1947_11`, `1965_A5`, `1970_A5`):** All formally refuted on `main` and proved in Lean 4 for their corrected parameterized closed forms.

## 4. Per-Item Pilot Ledger (`32` Items + `11` Dual Formalizations)

| ID | Scope | `main` Status | Lean Proof | Verified Closed Form / Value | Dual Check | Generator (`src/variations/`) |
|---|---|---|---|---|---|---|
| `1938_11` | `variation_template` | `DISAGREES` | `PROVED` ([`P01_Var_1938_11.lean`](lean/PutnamAxiom/P01_Var_1938_11.lean)) | `3 * sqrt(3) * |k| (squared length 27 * k^2 for y^2 = 2*k*x)` | `PASS` | `DISAGREES` |
| `1939_2` | `variation_template` | `PROVED` | `PROVED` ([`P02_Var_1939_2.lean`](lean/PutnamAxiom/P02_Var_1939_2.lean)) | `4^r after r >= 1 tangent steps (4 for r = 1)` | `—` | `COLLISION_DEFECT` |
| `1939_6_i` | `variation_template` | `DISAGREES` | `PROVED` ([`P03_Var_1939_6_i.lean`](lean/PutnamAxiom/P03_Var_1939_6_i.lean)) | `2 * pi * r^2` | `—` | `DISAGREES` |
| `1947_2` | `variation_template` | `DISAGREES` | `PROVED` ([`P04_Var_1947_2.lean`](lean/PutnamAxiom/P04_Var_1947_2.lean)) | `f(c)^((x / c)^2)` | `—` | `DISAGREES` |
| `1947_10` | `variation_template` | `DISAGREES` | `PROVED` ([`P05_Var_1947_10.lean`](lean/PutnamAxiom/P05_Var_1947_10.lean)) | `0 on |z| = 1; VACUOUS (no (a,b) in C^2 exists) on |z| = r when P(z) = r*z^2 + a*z + b and r >= 2` | `—` | `DISAGREES` |
| `1947_11` | `variation_template` | `DISAGREES` | `PROVED` ([`P06_Var_1947_11.lean`](lean/PutnamAxiom/P06_Var_1947_11.lean)) | `u1 + u2 + u3 + u4` | `PASS` | `DISAGREES` |
| `1948_2` | `variation_template` | `DISAGREES` | `PROVED` ([`P07_Var_1948_2.lean`](lean/PutnamAxiom/P07_Var_1948_2.lean)) | `(4 * pi / 3) * (R^2 * r^2) / (R + r)` | `—` | `DISAGREES` |
| `1952_1` | `variation_template` | `PROVED` | `PROVED` ([`P08_Var_1952_1.lean`](lean/PutnamAxiom/P08_Var_1952_1.lean)) | `0` | `—` | `COLLISION_DEFECT` |
| `1955_1` | `variation_template` | `PROVED` | `PROVED` ([`P09_Var_1955_1.lean`](lean/PutnamAxiom/P09_Var_1955_1.lean)) | `0` | `—` | `PASSES` |
| `1965_A5` | `variation_template` | `DISAGREES` | `PROVED` ([`P10_Var_1965_A5.lean`](lean/PutnamAxiom/P10_Var_1965_A5.lean)) | `2^(b - 1) for b >= 1` | `PASS` | `DISAGREES` |
| `1966_A2` | `variation_template` | `DISAGREES` | `PROVED` ([`P11_Var_1966_A2.lean`](lean/PutnamAxiom/P11_Var_1966_A2.lean)) | `1 / r^2 is the GREATEST LOWER BOUND; upper bound does NOT exist (+infinity)` | `—` | `DISAGREES` |
| `1966_B1` | `variation_template` | `DISAGREES` | `PROVED` ([`P12_Var_1966_B1.lean`](lean/PutnamAxiom/P12_Var_1966_B1.lean)) | `4 * L^2 (8464 for L = 46)` | `PASS` | `DISAGREES` |
| `1970_A5` | `variation_template` | `DISAGREES` | `PROVED` ([`P13_Var_1970_A5.lean`](lean/PutnamAxiom/P13_Var_1970_A5.lean)) | `s2 (middle semi-axis where s1 > s2 > s3 > 0)` | `—` | `DISAGREES` |
| `1970_A6` | `original_and_variation_template` | `DISAGREES` | `PROVED` ([`P14_Var_1970_A6.lean`](lean/PutnamAxiom/P14_Var_1970_A6.lean)) | `L1/2 - L1^2*(L2 + L3)/(6*L2*L3) + L1^3/(12*L2*L3)` | `PASS` | `DISAGREES` |
| `1989_A1` | `variation_template` | `DISAGREES` | `PROVED` ([`P15_Var_1989_A1.lean`](lean/PutnamAxiom/P15_Var_1989_A1.lean)) | `if Nat.Prime (B^2 + 1) then 1 else 0 (for B >= 2)` | `—` | `DISAGREES` |
| `1993_A1` | `variation_template` | `DISAGREES` | `PROVED` ([`P16_Var_1993_A1.lean`](lean/PutnamAxiom/P16_Var_1993_A1.lean)) | `(alpha / 3) * sqrt(2 * alpha / (3 * beta)) (= 4/9 for (2,3); 21*sqrt(6)/2 for (63,28))` | `—` | `DISAGREES` |
| `1998_A1` | `variation_template` | `DISAGREES` | `PROVED` ([`P17_Var_1998_A1.lean`](lean/PutnamAxiom/P17_Var_1998_A1.lean)) | `2 * R * H / (2 * R + sqrt(2) * H)` | `PASS` | `DISAGREES` |
| `2001_A4` | `variation_template` | `DISAGREES` | `PROVED` ([`P18_Var_2001_A4.lean`](lean/PutnamAxiom/P18_Var_2001_A4.lean)) | `A * (7 - 3 * sqrt(5)) / 4` | `PASS` | `DISAGREES` |
| `2020_A1` | `variation_template` | `DISAGREES` | `PROVED` ([`P19_Var_2020_A1.lean`](lean/PutnamAxiom/P19_Var_2020_A1.lean)) | `d * (2 * d - 1 + r) where k = 2^x * 5^y * 101, m = max(x, y), d = (k - m) // 4, r = (k - m) % 4` | `—` | `DISAGREES` |
| `2021_A1` | `variation_template` | `DISAGREES` | `PROVED` ([`P20_Var_2021_A1.lean`](lean/PutnamAxiom/P20_Var_2021_A1.lean)) | `2 * ceil(N / 7) for all N >= 19 (with small-N exceptions N in {2,3,4,6} -> 4, {11,13} -> 6, 18 -> 8)` | `—` | `DISAGREES` |
| `1938_3` | `original` | `DISAGREES` | `PROVED` ([`P21_Orig_1938_3.lean`](lean/PutnamAxiom/P21_Orig_1938_3.lean)) | `sqrt(2) for local max speed at t = 0 (UNBOUNDED / no global max on R for main wording)` | `—` | `n/a` |
| `1947_8` | `original` | `DISAGREES` | `PROVED` ([`P22_Orig_1947_8.lean`](lean/PutnamAxiom/P22_Orig_1947_8.lean)) | `M / (2 * n)` | `—` | `n/a` |
| `1950_9` | `original_and_variation_template` | `DISAGREES` | `PROVED` ([`P23_Orig_1950_9.lean`](lean/PutnamAxiom/P23_Orig_1950_9.lean)) | `57 / 400` | `—` | `DISAGREES` |
| `1974_A6` | `original` | `PROVED` | `PROVED` ([`P24_Orig_1974_A6.lean`](lean/PutnamAxiom/P24_Orig_1974_A6.lean)) | `25 (smallest r >= 0 with 10^6 | r!)` | `—` | `n/a` |
| `1988_A1` | `original` | `PROVED` | `PROVED` ([`P25_Orig_1988_A1.lean`](lean/PutnamAxiom/P25_Orig_1988_A1.lean)) | `6` | `—` | `n/a` |
| `1990_A1` | `original` | `PROVED` | `PROVED` ([`P26_Orig_1990_A1.lean`](lean/PutnamAxiom/P26_Orig_1990_A1.lean)) | `n! + 2^n` | `PASS` | `n/a` |
| `1996_A2` | `original` | `DISAGREES` | `PROVED` ([`P27_Orig_1996_A2.lean`](lean/PutnamAxiom/P27_Orig_1996_A2.lean)) | `1 (outer radius (3+1)/2 = 2, inner radius (3-1)/2 = 1, difference = 1)` | `PASS` | `n/a` |
| `2012_A5` | `original` | `DISAGREES` | `PROVED` ([`P28_Orig_2012_A5.lean`](lean/PutnamAxiom/P28_Orig_2012_A5.lean)) | `17 ((2+1) + (3+1) + (2+2) + (5+1) = 3 + 4 + 4 + 6 = 17)` | `—` | `n/a` |
| `2016_A1` | `original` | `PROVED` | `PROVED` ([`P29_Orig_2016_A1.lean`](lean/PutnamAxiom/P29_Orig_2016_A1.lean)) | `8 (smallest j >= 1 with 2016 | j!)` | `—` | `n/a` |
| `2018_A1` | `original_and_variation_template` | `DISAGREES` | `PROVED` ([`P30_Orig_2018_A1.lean`](lean/PutnamAxiom/P30_Orig_2018_A1.lean)) | `1 (exact solution set has 6 symmetric pairs; sum a = sum b = 1702521, NOT main's mis-added 1705848)` | `PASS` | `DISAGREES` |
| `2019_A1` | `original` | `PROVED` | `PROVED` ([`P31_Orig_2019_A1.lean`](lean/PutnamAxiom/P31_Orig_2019_A1.lean)) | `952` | `—` | `n/a` |
| `2022_A1` | `original` | `DISAGREES` | `PROVED` ([`P32_Orig_2022_A1.lean`](lean/PutnamAxiom/P32_Orig_2022_A1.lean)) | `ln(4 / a^2) - 2` | `PASS` | `n/a` |

## 5. Faithfulness Caveats and Full-Corpus Scaling

- **What `PROVED` guarantees and its boundaries:** Each `PROVED` row compiles with `0` `sorry` and only core Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), includes a non-vacuity `witness` theorem and a `neg_control` theorem rejecting wrong/pre-fix answers, and matches an independent `SymPy` or `numeric_check.py` calculation. Where geometry or calculus steps reduce a spatial configuration to an algebraic/integral relation (for example, frustum-minus-caps in `1948_2` or barycentric cevian ratio $z^2 + z - 1 = 0$ in `2001_A4`), the reduction itself is cross-checked by the second independent coordinate/integral formalizations (`Alt_P01`–`Alt_P11`) and `SymPy`, and is documented explicitly in each `.lean` module docstring.
- **Autonomous Waves 1–4 status:** Remaining `85` variation templates and `507` Originals are queued in `expt_v1/data/full_work_queue.json` and processed autonomously under `expt_v1/cc.md` (`600 s` per-problem proof budget; items exceeding budget without contradiction are recorded honestly as `FORMALIZED_UNPROVED`, never verified).
- **Open questions for Brando:** (1) Once Wave 1 finishes all remaining `24` key-changed templates and `37` key-changed Originals, should we run Trigger Rule 43 two-family (`Claude Fable 5.1 max` + `Codex gpt-6-astra ultra`) acceptance to land the staged `expt_v1/corrections.json` patches into `src/variations/` and `data/` before merging PR #9 (`v5-release-05dec`)?

**TLDR-end:** [putnam-axiom: lean4-gold-audit] Partial: pilot faithfulness failed; one additional original counterexample checked; Waves 1–4 remain incomplete.
