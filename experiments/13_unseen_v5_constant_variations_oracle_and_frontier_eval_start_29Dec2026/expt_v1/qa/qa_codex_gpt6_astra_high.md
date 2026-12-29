# Wave 2 Read-Only QA Report

| Field | Value |
|---|---|
| Reviewer Model | Codex, GPT-6; exact deployment identifier unavailable |
| Date | 12-29-2026 |
| Scope | Experiment 13, Experiment 12 Wave-2 refresh, requested README/errata/assessment/abstract/LaTeX deliverables |
| Review | 1 model, 1 stage |
| **Overall Verdict** | **FAIL** |

**The saved scores reproduce, and I found no incorrect final numerical key among the 23 frozen pairs. However, the deliverables overstate novelty, exhaustiveness, oracle certification, protocol compliance, and statistical conclusions. The abstract also contains a demonstrably false confidence-interval statement.**

No files were modified, created, or deleted.

For references below, the experiment directories are:

- **E13:** `/Users/brandomiranda/putnam-axiom/experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/`
- **E12:** `/Users/brandomiranda/putnam-axiom/experiments/12_rule43_cross_family_verification_of_exp11_draft_keys_start_28Dec2026/`

## CRITICAL

None identified. No suspected credentials were found in the scoped scan, and no Wave-2 changes to root `data/` or `src/` were detected.

## MAJOR

### M1. “Strictly unseen” is false for `2018_A3`

**Locations:** E13 [`build_and_verify_v5_candidate.py`](/Users/brandomiranda/putnam-axiom/experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/expt_v1/scripts/build_and_verify_v5_candidate.py:682), lines 682–705 and 884–886; [`variations_v5_candidate_23.json`](/Users/brandomiranda/putnam-axiom/experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/expt_v1/data/variations_v5_candidate_23.json:175), lines 175–183. Comparison: [`data/Putnam-AXIOM_Variations_v4/test.json`](/Users/brandomiranda/putnam-axiom/data/Putnam-AXIOM_Variations_v4/test.json:3558), lines 3558–3570.

**Evidence:** Released v4 snapshots 1 and 2 already ask for the minimum of
\(\sum_{i=1}^{10}\sin(3x_i)\), subject to \(\sum_{i=1}^{10}\sin(x_i)=0\), with answer \(-480/49\). The v5 item changes wording and variable names but retains the mathematical instance and parameters.

The overlap check compares whitespace-normalized strings, so it does not detect this reuse. Consequently, “0 overlap” is true only for exact normalized text—not mathematical instances.

**Concrete fix:** Preserve the frozen dataset and disclose the reused instance. Report a clearly labeled, post-hoc 22-pair sensitivity analysis if desired. Replace claims of guaranteed unseen instances with the narrower verified property, and implement parameter/semantic overlap checks for future candidates.

### M2. The 23-template set is not exhaustive under the stated exclusion rationale

**Locations:** E13 [`build_and_verify_v5_candidate.py`](/Users/brandomiranda/putnam-axiom/experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/expt_v1/scripts/build_and_verify_v5_candidate.py:50), lines 50–64, particularly line 63; [`PROTOCOL.md`](/Users/brandomiranda/putnam-axiom/experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/PROTOCOL.md:8), line 8. Supporting generator: [`src/variations/putnam2015.py`](/Users/brandomiranda/putnam-axiom/src/variations/putnam2015.py:10), lines 10–36.

**Evidence:** `2015_A2` is excluded as answer-invariant, qualified by `gcd(num,6)=1`. The actual generator samples `num` from `0..100`, multiplies it by five, and does not enforce that restriction.

Direct recurrence calculations give:

- \(a_{10}=262087=7\cdot37441\): least odd prime factor **7**, not 181.
- \(a_{15}=189750626=2\cdot13\cdot61\cdot181\cdot661\): least odd prime factor **13**.

These are clean, numerical, answer-changing parameter choices. The set partition assertion verifies bookkeeping, not the mathematical validity of the exclusions.

**Concrete fix:** Describe the existing experiment as a frozen, selected 23-template panel. Correct the exclusion rationale and remove “all/exhaustive” claims throughout the reports. Any expanded panel requires a separately documented protocol; do not silently alter the preregistration.

### M3. `oracle_verified=True` does not certify the supplied Original key

**Locations:** E13 [`build_and_verify_v5_candidate.py`](/Users/brandomiranda/putnam-axiom/experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/expt_v1/scripts/build_and_verify_v5_candidate.py:175), lines 175, 198–205, 884–893 and 919; [`tests/test_exp13_v5_candidate_and_oracles.py`](/Users/brandomiranda/putnam-axiom/tests/test_exp13_v5_candidate_and_oracles.py:17), lines 17–30 and 57–71.

**Evidence:** An in-memory negative control replaced the `1946_1` Original solution with `\boxed{999}`. The builder still completed and returned:

```text
orig_boxed_key = 999
oracle_verified = True
```

The branch computes the expected Original answer, but never compares it with the supplied Original key. Self-parse and Original/Variation separation do not establish correctness.

Other limitations include:

- `1966_B1`, lines 224–228: checks attainment by the square, not the universal upper bound.
- `2001_A4`, lines 528–541: algebraically rewrites an assumed geometric formula.
- `2011_A1`, lines 597–615: verifies reachable witnesses but assumes the unreachable classification.
- `2014_A4`, lines 639–648: finite-support linear programming does not prove the unrestricted Original bound; the variation LP uses index 5 rather than the drawn 490.
- `2018_A3`, lines 695–705: enumerates a restricted candidate family without establishing exhaustiveness; the advertised SLSQP verification is absent.
- `2019_B5`, lines 728–736: tests degrees 2–8, not the actual degree 7973.

**Concrete fix:** Compare independently computed answers against the actual supplied keys. Separate exact certificates, analytical proofs, numerical checks, and small-case tests in the manifest. Add negative controls that reject wrong keys. Replace “proved every key via independent deterministic oracles” until those checks are complete.

### M4. Actual retry behavior violates the frozen attempt policy

**Locations:** E13 [`PREREG.md`](/Users/brandomiranda/putnam-axiom/experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/PREREG.md:41), line 41; [`run_v5_frontier_eval.py`](/Users/brandomiranda/putnam-axiom/experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/expt_v1/scripts/run_v5_frontier_eval.py:239), lines 239–251 and 271–297; [`claude_opus55_high.jsonl`](/Users/brandomiranda/putnam-axiom/experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/expt_v1/results/raw_outputs/claude_opus55_high.jsonl:13), lines 13–46; [`CKPT_exp13_v5_frontier_eval.md`](/Users/brandomiranda/putnam-axiom/experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/CKPT_exp13_v5_frontier_eval.md:7), line 7.

**Evidence:**

- OpenAI log: 46 successful records.
- Google log: 46 successful records.
- Claude log: **80 records: 46 successes and 34 failures**.
- The first 12 Claude slots succeeded; the remaining 34 exhausted a runner invocation and were subsequently resumed.
- The runner retries every failure, not only eligible transient failures. It records only the final attempt within each invocation and resets the attempt allowance on resume.

There are **172 saved records**, not 138 calls. Given the frozen runner’s two-attempt loop, the 34 failed invocations imply **at least 206 CLI invocations** overall. These are invocation counts, not successful model generations.

Under the frozen exhausted-failure policy, Claude’s initial result would retain 34 zeros: **6/23 = 26.09% on each split**, still with zero paired drop. The later 22/23 result is a recovery result.

**Concrete fix:** Disclose the deviation, separate invocation attempts from completed slots, preserve an immutable attempt ledger, and report the initial-policy and recovered results separately. Replace “0 failures” with “0 unresolved failures after recovery.”

### M5. No-tool enforcement and full prompt isolation are weaker than reported

**Locations:** E13 [`run_v5_frontier_eval.py`](/Users/brandomiranda/putnam-axiom/experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/expt_v1/scripts/run_v5_frontier_eval.py:123), lines 123–185, 215–229 and 256–262; [`claude_opus55_high.jsonl`](/Users/brandomiranda/putnam-axiom/experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/expt_v1/results/raw_outputs/claude_opus55_high.jsonl:1), lines 1–12.

**Evidence:**

- Codex explicitly bypasses sandbox restrictions. Its directory is created but never made read-only.
- Gemini accepts missing `num_turns` as compliant and infers zero tool calls from that field. Missing model identity defaults to the requested model.
- Claude responses contain injected local-agent behavior, including `TLDR-start` and references to `~/agents-config/INDEX_RULES.md`. Thus the effective context includes more than the canonical four-shot mathematics prompt.

Positive verification: all **46 Codex rollouts** contain the expected user prompt, report the intended model and high effort, and contain **zero tool-call events**. No actual tool violation was established.

**Concrete fix:** Distinguish observed compliance from enforced restrictions. Preserve tool-event evidence, fail closed on missing provenance, and isolate or document global instructions. Describe the run as using the canonical prompt body with CLI-specific surrounding context.

### M6. Saturation/equivalence claims and the power estimate exceed the evidence

**Locations:** E13 [`PREREG.md`](/Users/brandomiranda/putnam-axiom/experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/PREREG.md:25), lines 25–26; [`RESULTS_exp13_v5_frontier_eval.md`](/Users/brandomiranda/putnam-axiom/experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/expt_v1/results/RESULTS_exp13_v5_frontier_eval.md:45), line 45; root [`README.md`](/Users/brandomiranda/putnam-axiom/README.md:13), lines 13–15 and 27; [`Honest Assessment`](/Users/brandomiranda/putnam-axiom/docs/HONEST_VENUE_ERRATA_AND_AWARD_ASSESSMENT_12-29-2026.md:6), lines 6, 16–21 and 31; [`Erratum draft`](/Users/brandomiranda/putnam-axiom/docs/ERRATUM_AND_HF_DATASET_ADVISORY_DRAFT_12-29-2026.md:21), lines 21 and 35.

**Evidence:**

- The implemented paired bootstrap correctly returns `[0,0]` because every observed pair difference is zero. This degenerate empirical interval does not establish population equivalence or saturation across unseen parameter draws.
- Only one variation per selected template was evaluated.
- The 69 model-pair observations share 23 templates; pooling them does not create 69 independent problems.
- The stated **15–20 percentage-point minimum detectable drop at 80% power** is incorrect. Even assuming all discordance favors Originals, exact two-sided McNemar testing requires approximately **32.20 pp** for 80% power at unadjusted 0.05, or **36.79 pp** at the first Holm threshold, 0.05/3.

**Concrete fix:** Retain the preregistered outcome label, but describe it as **no observed drop on this frozen panel**. Remove “proved completely saturated” and “closed both confounds decisively.” Correct the power calculation and explain the degenerate interval and shared-template dependence.

### M7. The shortened abstract falsely says all variation intervals include zero

**Location:** [`abstract_1920_option.txt`](/Users/brandomiranda/putnam-axiom/experiments/06_sec34_final_verdict_13Dec2026/arxiv_bundle/abstract_1920_option.txt:1), line 1.

**Evidence:** The abstract says “all 95% CIs include 0.” The bundled [`tab_var_delta.tex`](/Users/brandomiranda/putnam-axiom/experiments/06_sec34_final_verdict_13Dec2026/arxiv_bundle/source/generated/tab_var_delta.tex:15), line 15, includes variation intervals **[-16.3, -2.7]** and **[-20.7, -3.3]**. Experiment 06’s [`README.md`](/Users/brandomiranda/putnam-axiom/experiments/06_sec34_final_verdict_13Dec2026/README.md:43), lines 43–49, contains additional significant decreases.

The abstract also combines the older 15-cell panel with later A13/A15 findings without identifying which denominator each statement uses.

**Concrete fix:** Say “no variation cell showed a statistically significant increase,” identify the relevant panels, and retain the significant-decrease caveat.

**Length check passes:** 1,619 characters excluding the final newline; 1,620 including it—both below 1,920.

## MINOR

### m1. README incorrectly reports zero positive point estimates

**Locations:** [`README.md`](/Users/brandomiranda/putnam-axiom/README.md:16), lines 16 and 28.

**Evidence:** “`0/15` models > 0” is false. The saved paired results contain **12/15 positive strict point estimates** and **7/15 positive lenient point estimates**. Zero refers to confidence-interval lower bounds exceeding zero.

**Fix:** Write “0/15 models had a 95% confidence-interval lower bound above zero.”

### m2. Explicit `Thinking effort` coverage is incomplete

**Locations:** E13 [`RESULTS_exp13_v5_frontier_eval.md`](/Users/brandomiranda/putnam-axiom/experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/expt_v1/results/RESULTS_exp13_v5_frontier_eval.md:34), lines 34–38; E13 [`README.md`](/Users/brandomiranda/putnam-axiom/experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/README.md:5), line 5; [`Erratum draft`](/Users/brandomiranda/putnam-axiom/docs/ERRATUM_AND_HF_DATASET_ADVISORY_DRAFT_12-29-2026.md:27), lines 27–35; [`Honest Assessment`](/Users/brandomiranda/putnam-axiom/docs/HONEST_VENUE_ERRATA_AND_AWARD_ASSESSMENT_12-29-2026.md:19), line 19.

**Evidence:** Main results tables, CSV, summary model objects, checkpoint, and LaTeX table record effort. The item-level evaluation table lacks it; several standalone reports list model suffixes or parenthetical effort without the required explicit field.

**Fix:** Add the field to each evaluation table/report, using verified values and explicitly marking unavailable historical settings.

### m3. Seat B remains correctly pending, but the receipt does not substantiate every checkpoint claim

**Locations:** E12 [`CKPT_exp12_rule43_draft_key_verification.md`](/Users/brandomiranda/putnam-axiom/experiments/12_rule43_cross_family_verification_of_exp11_draft_keys_start_28Dec2026/CKPT_exp12_rule43_draft_key_verification.md:4), lines 4 and 16–22; [`fable51_max_preflight_receipt.json`](/Users/brandomiranda/putnam-axiom/experiments/12_rule43_cross_family_verification_of_exp11_draft_keys_start_28Dec2026/expt_v1/results/raw_reviews/fable51_max_preflight_receipt.json:2), lines 2–26.

**Evidence:** The receipt contains two failed profile probes timestamped **12:59:14** and **12:59:19**, without explicit model/effort fields. The checkpoint says **12:52**, has a last-update time of **12:55**, and claims probes of both Fable 5.1 and 5.2. The saved receipt does not demonstrate four profile/model combinations.

**Fix:** Correct timestamps and scope claims to saved evidence; preserve complete structured model/effort/status receipts for subsequent probes. Keep Seat B `PENDING`.

### m4. The `1985_B5` false positive reproduces, but its mechanism is misstated

**Locations:** E13 [`RESULTS_exp13_v5_frontier_eval.md`](/Users/brandomiranda/putnam-axiom/experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/expt_v1/results/RESULTS_exp13_v5_frontier_eval.md:42), line 42; [`build_and_verify_v5_candidate.py`](/Users/brandomiranda/putnam-axiom/experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/expt_v1/scripts/build_and_verify_v5_candidate.py:235), lines 235–237; [`Erratum draft`](/Users/brandomiranda/putnam-axiom/docs/ERRATUM_AND_HF_DATASET_ADVISORY_DRAFT_12-29-2026.md:18), line 18.

**Evidence:** The memorized Original expression scores correct against **5/5** v4 variation keys. However, literal `\boxed{0}` scores **incorrect against all five** in the inspected environment. The relevant symbolic-expression comparison uses `evalf(chop=True, n=numeric_precision)`, distinct from six-decimal float rounding.

**Fix:** Preserve the verified false-positive finding but describe the specific numeric-chopping path and package version. Remove the unsupported general explanation “0.0 == 0.0 under a 1e-6 tolerance.”

### m5. Stale descriptions and overly broad publication claims

**Locations:** E13 [`renamed_allowlist.json`](/Users/brandomiranda/putnam-axiom/experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/expt_v1/data/renamed_allowlist.json:2), lines 2–27; [`build_and_verify_v5_candidate.py`](/Users/brandomiranda/putnam-axiom/experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/expt_v1/scripts/build_and_verify_v5_candidate.py:14), line 14; [`Erratum draft`](/Users/brandomiranda/putnam-axiom/docs/ERRATUM_AND_HF_DATASET_ADVISORY_DRAFT_12-29-2026.md:7), line 7.

**Evidence:**

- Allowlist description says “1966_B1 only,” but contains five entries.
- Builder advertises a full 100-template × five-draw readiness census that it does not implement.
- The erratum says every number is anchored to committed scripts/logs, although the inspected Wave-2 result files, scorer, and several documents remain untracked.

**Fix:** Correct these descriptions and distinguish committed preregistration artifacts from current working-tree deliverables.

### m6. Venue probabilities are unsupported numerical judgments

**Locations:** [`Honest Assessment`](/Users/brandomiranda/putnam-axiom/docs/HONEST_VENUE_ERRATA_AND_AWARD_ASSESSMENT_12-29-2026.md:29), lines 29–35; [`README.md`](/Users/brandomiranda/putnam-axiom/README.md:13), lines 13 and 19.

**Evidence:** Acceptance/award figures such as 5%–12%, 70%–85%, and <0.1% have no documented estimator, calibration, or supporting evidence. They cannot be verified as research measurements.

**Fix:** Label them explicitly as subjective editorial estimates or remove the percentages.

## NOTE

### N1. Experiment 12 arithmetic and the release boundary check out

**Locations:** E12 [`RESULTS_rule43_draft_key_verification.md`](/Users/brandomiranda/putnam-axiom/experiments/12_rule43_cross_family_verification_of_exp11_draft_keys_start_28Dec2026/expt_v1/results/RESULTS_rule43_draft_key_verification.md:184), lines 184–197; [`rescore_verified_keys.py`](/Users/brandomiranda/putnam-axiom/experiments/12_rule43_cross_family_verification_of_exp11_draft_keys_start_28Dec2026/expt_v1/scripts/rescore_verified_keys.py:436), lines 436–469.

Every saved stratum count, median, and mean reproduced from the Experiment 11 slot CSV and Experiment 12 verdict ledger—including **16 pairs, 31.25 → 0.00 pp**, with corrected mean **0.42 pp**.

Qualification: “changed answer” is determined by boxed-string inequality, not semantic equivalence. The 16-pair stratum includes the symbolic probability identity `1968_B1`; it is not identical to Experiment 13’s 16 v4-comparable pairs.

Seat B is explicitly pending, and root `data/` and `src/` show no changes relative to the pre-Wave-2 commit `585cb28` or in the working tree. No release-gate breach was found.

**Action:** Preserve the pending status and describe the stratification operationally.

### N2. Preregistration timing and headline score arithmetic are supported

**Locations:** E13 [`PREREG.md`](/Users/brandomiranda/putnam-axiom/experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/PREREG.md:4), lines 4–5; [`score_and_analyze_exp13.py`](/Users/brandomiranda/putnam-axiom/experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/expt_v1/scripts/score_and_analyze_exp13.py:53), lines 53–82.

The preregistration matches commit `0d184d3` byte-for-byte. Its commit time is **13:05:25 CST**; earliest inferred saved-call starts are approximately **13:06:29 CST**. The frozen task SHA-256 matches.

All selected scores reproduce:

| Models | Thinking effort | Original `mv_v2` | Variation `mv_v2` | `em_v2`, each split | Paired drop | McNemar / Holm |
|---|---|---:|---:|---:|---:|---:|
| All three requested models | high | 22/23 | 22/23 | 23/23 | 0.00 pp | 1.0 / 1.0 |

The bootstrap, exact McNemar test, and Holm adjustment implementations are correct for these observed arrays. The six `2014_B2` discrepancies reproduce as natural-log answers compared against base-10 parsing of bare `\log`.

**Action:** Preserve these results while correcting their interpretation and execution provenance.

## Mathematical verification summary

All 23 builder branches executed successfully **in memory** and reproduced the frozen candidate records exactly. The following checks support the frozen final answers; they do not remove M3’s certification defect. **★ identifies each of the 14 candidate fixes.**

| Template | Builder lines | Verification |
|---|---:|---|
| ★ `1946_1` | 182–207 | Quadratic derivative interpolation bound and extremizer: **4 → 80**. |
| ★ `1966_B1` | 209–232 | Convex-edge projections give \(4s^2\): **4 → 12100**. |
| `1985_B5` | 234–260 | Gaussian substitution with reciprocal symmetry: \(\sqrt{\pi/a}e^{-2a}\), candidate \(a=3\). |
| `1986_A1` | 262–290 | Factored feasible intervals and monotonicity: **18 → 7940**. |
| `1988_B3` | 292–319 | Nearest-lattice bound and irrational-rotation density: \((1+\sqrt D)/2\). |
| ★ `1989_A1` | 321–345 | Geometric-series factorization; base 23 has composite \(23^2+1\): **1 → 0**. |
| ★ `1992_A2` | 347–370 | Product derivative and endpoint evaluation for even exponent: **1992 → 968**. |
| ★ `1993_A1` | 372–405 | Equal-area integral: \((m/3)\sqrt{2m/(3n)}\), candidate \(20\sqrt{195}/117\). |
| ★ `1993_B1` | 407–441 | Exact minimum-denominator checks at both actual parameters: **3987 → 2423**. |
| `1994_A2` | 443–470 | Ellipse-to-circle area transformation: **2/9 → 47/529**. |
| ★ `1998_A1` | 472–498 | Similar triangles and positive solution \(2hr/(2r+h\sqrt2)\). |
| `1998_B5` | 500–522 | Exact scaled integer square root: **1000th digit 1 → 259th digit 3**. |
| ★ `2001_A4` | 524–543 | Independently solved midpoint-incidence equations and area determinant: ratio \((7-3\sqrt5)/4\). |
| `2002_B1` | 545–574 | Uniform Pólya-urn distribution, including induction boundaries: **1/99 → 1/249**. |
| ★ `2011_A1` | 576–617 | Reachable constructions plus alternating-coordinate exclusion argument: **10053 → 3518**. |
| `2014_A4` | 619–649 | Exact moment witness and unrestricted dual inequality using \((k-1)(k-2)(k-3)\): **1/3 → 0**. |
| ★ `2014_B2` | 651–680 | Midpoint bang-bang extremizer: \(\ln((k+1)^2/(4k))\), candidate \(\ln(34969/744)\). |
| `2018_A3` | 682–706 | Global cubic bound using positive-mass bounds and Jensen’s inequality: **480/49 → -480/49**; novelty fails M1. |
| ★ `2019_B5` | 708–738 | Exact finite-difference identity independently checked at **degrees 1008 and 7973**, beyond builder spot checks. |
| ★ `2020_A1` | 740–780 | Divisibility conditions and residue-class counting: **508536 → 50984802**. |
| ★ `2021_A1` | 782–815 | Parity/coordinate-sum lower bound and explicit legal-hop witness: **578 → 1078**. |
| ★ `2023_A1` | 817–846 | Second derivative is the sum of squares; exact threshold equality handled: **18 → 48**. |
| `2023_A5` | 848–879 | Finite-difference degree reduction and symmetry/Vieta root sum: \(-(3^{n+1}-3)/2\). |

Additional verification completed:

- Re-scored all **138 selected responses**: **zero CSV score mismatches**.
- Recomputed all five Experiment 13 subgroup aggregates per model: matched saved JSON.
- Executed all **four existing Experiment 13 test functions**: passed.
- Checked the canonical prompt body against Experiment 02: identical.
- Inspected all **46 Codex rollouts** for prompt, model, effort, and tool events.
- Recomputed all Experiment 12 stratified summaries independently.
- Confirmed **13 ranked-guide rows**, correct “Miranda” spelling in the reviewed material, and month-day-year dates in new document headings. Checkpoint time inconsistencies are identified above.
- Scanned **83 scoped text files** for credential patterns: no candidates.
- `git diff --check` passed; initial and final repository status listings matched.

**TLDR-end:** [putnam-axiom: Wave 2 read-only QA] **FAIL.** The frozen answers and selected-response scores check out, but publication claims require substantial corrections to novelty, coverage, oracle certification, retries, statistical interpretation, and abstract wording.