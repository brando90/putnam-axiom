Putnam-AXIOM Experiment 10 — revised light QA, 12-20-2026

The seven mathematical changes are acceptable **as proposals**. I found no incorrect boxed key in the exercised supported domains. Residual rendering and evidence issues remain below; this is not approval to release generated benchmark rows or a replacement for the unfinished broader review. Review scope: **1 model, 1 stage**, one Codex reviewer.

**Blocker:** None found within the seven-proposal scope.

**Major:** None found within that scope. Claims concerning unavailable files remain unverified, rather than presumed fixed.

**Minor findings, with concrete evidence**

1. **Math delimiters are still missing.** `after/variations/putnam1973.py:66` emits `This gives us \boxed{\frac14}.` outside math mode. `after/variations/putnam1975.py:77`, with `p=10`, emits `Find \sum_{n=0}^\infty \frac{f_n(10)}{n!} in terms of e.` outside math mode. `after/variations/putnam2018.py:245`, with `S='T', length=100, total_sum=250`, ends with the undelimited `\boxed{2^{350} \cdot \left(\frac{2018}{2048}\right)^{100}}`. These are concrete failures of conventional delimiter-based math rendering, although the formulas and braces are correct. Add math delimiters. The verifier passes all three outputs because it extracts boxes or matches phrases without checking their math context. Accordingly, `exp10_results.md:7` should label its zero column “Failures in these checks,” not imply zero remaining defects. Its later limitation paragraph is appropriate.

2. **G092 retains the disclosed undefined function name.** `after/variations/putnam2023.py:84`: `.sample(rng=random.Random(42))` defines `q_e(b)` but displays `|f_e''(0)|` in the solution. The answer is correctly 46 for threshold 32100. Replace the literal `f` in that display with the drawn function name. This agrees with the ledger's Open/minor disposition.

3. **The G081 empty-set count lacks reproducible provenance.** `RESULTS_generator_fix_proposals.md:12` and `MEGA_QA_12-20-2026.md:29` report 193/4,000 without seeds or a sampling procedure. Running `f.sample(rng=random.Random(seed))` for each seed 0 through 3999 produces **196/4,000** empty instances in both supplied snapshots. For example, seed 10 draws length 633 and input `total_sum=7127`, so the stated sum is 7760, exceeding the maximum 6330. This does not disprove an unspecified historical draw, but 193 is not a reproduced current result. Supply its procedure or label it historical. Empty sets do not invalidate the revised weighted upper-bound question or key.

4. **The earlier review's exact model and effort are not established by its supplied report.** `RESULTS_generator_fix_proposals.md:25` and `exp10_results.md:19` identify it as GPT-6 Astra, ultra; `codex_signoff.md:204` explicitly says its exact runtime identifier and effort were unavailable. The local `codex_run.log` records Astra/ultra for this current review, not evidence of the earlier run. Distinguish requested settings from verified historical settings. The earlier report does support the substantive history: four data fixes accepted, G081 rejected, and G072/G091 requiring changes.

5. **Hash recording is present, but the verifier does not validate the manifest against current sources.** `scripts/verify_patches.py:245` copies an existing `patched_sha256.json` into its results. I independently recomputed the hashes: all seven patched hashes match both the manifest and `verify_after.json`; all 50 recorded original hashes match `before/variations`. Thus the supplied artifacts agree, but a future verifier run should recompute hashes instead of trusting an existing manifest.

6. **G072's generated proof still omits the finite-check evidence requested previously.** `after/variations/putnam2015.py:43` states that the modular property was “checked over a full period” without printing periods or zero residues. The claim is true: I independently checked all 40 odd primes below 181 and reproduced the 13 nonempty zero-residue rows in `codex_signoff.md`. This is a remaining self-contained-proof limitation, not a wrong key. The revised ledger accurately says only the names were fixed and the table remains absent.

**Execution and mathematical checks**

I used the prescribed Python 3.12/uv environment with offline mode and bytecode writes disabled. I imported the checker and called its functions without invoking its output-writing main. All seven before-results and all seven after-results reproduce their supplied JSON entries exactly. All seven in-memory patch functions reproduce `after/variations`, and all seven unified diffs match the actual before/after differences. Exactly those seven modules differ; `putnam2022.py` is unchanged.

I generated 100 seeded outputs per generator, seeds 0–99: **700 outputs, zero generation exceptions, zero unbalanced-brace cases, and zero missing extracted boxes**. Those counts do not certify rendering or wording. I read complete outputs for seeds 0, 1 and 42 and exercised additional parameters as follows.

| Generator | Additional evidence and judgment |
|---|---|
| **G045, 1973_A1** | Seeded labels include triangle `MOB` and points `J,U,T`; substitutions remain consistent. The 9,261-point checker grid has minimum 1/4. Analytically, with side fractions x,y,z in [0,1/2], the area ratio is `1-x-y-z+xy+yz+zx`; each partial derivative is nonpositive. Moving to all midpoints therefore gives the sharp minimum 1/4, agreeing with the revised universal question, proof and box. Rendering issue noted above. |
| **G047, 1975_B5** | Explicit p=1,2,9,10,99,1000 gives `e^e`, `e^{2e}`, …, `e^{1000e}`. The corrected recurrence applies x d/dx repeatedly to the exponential series, yielding the stated sum `exp(pe)`; nonnegative terms justify exchanging sums throughout the positive sampling domain. The checker's numerical series tests at p=1,2,3 also pass. There is no variable-letter parameter. Rendering issue noted above. |
| **G070, 2014_B2** | Tested k=2,3,9,10,11,60,76003,99999,100000 with `(f,x)=('q','t')` and `('z','e')`. Every box equals the exact reduced fraction inside `log((k+1)^2/(4k))`; k=10 gives `log(121/40)` and switch point 11/2. Limits are braced and differentials follow the variable. The six linear-program checks reproduce the formula. The sign-changing optimizer at (k+1)/2 proves attainability and optimality. Direct k=1 still raises the intentional assertion; the sampler now excludes it. |
| **G072, 2015_A2** | Tested input num=0,1,2,3,4,6,7,10,99,100,101,403,1000 with sequence/index pairs z,m and r,t. Generated indices include 5,25,35,55,505,2015,5005; exact recurrence values have smallest odd prime factor 181. The last three inputs include values beyond the redraw range to exercise the normalization. Independently enumerated full modular cycles exclude all smaller odd primes for every allowed positive multiplier. Odd-power divisibility supplies the factor 181. Names and the effective multiplier follow the output correctly. |
| **G081, 2018_B6** | Tested actual (length,sum) pairs (1,2), (7,11), (100,200), (100,1000), (100,1001), (100,10100), (10000,10100), (10000,20000), passing `total_sum=sum-length`. The box follows both numbers and the question uses the drawn set name. Exact dynamic programming confirms the weight identity for lengths 1–8 and `a(7,11)=210`, with bound **1847.0064815762664**. The revised identity proof is valid, including empty sets; its strict inequality holds for positive length because other sums have positive weight. No maximum-cardinality or optimal-constant claim remains. |
| **G091, 2021_B6** | Tested c=1,2,10,2021,99999,100000 with `(N,X)=('Q','Y')` and `('M','Z')`. The question specifies consecutive triplets, includes n=0, and the solution uses absolute deviation. All boxes are 1/4. Exact polynomial integration for rounds 0–4 gives increasing scaled expectations starting at 1/4 and 9/32; the checker's rounds 0–24 numerical calculation also passes. The inverse-distribution proof establishes the inequality for every round, and n=0 establishes sharpness. The sampler starts c at 1. |
| **G092, 2023_A1** | Symbolically differentiated the actual cosine products for n=1–8, confirming the sum-of-squares formula. Tested all **66** equality boundaries through threshold 100000 and adjacent valid thresholds: **197 cases**, all correct. The last boundary is 98021; it returns 67. Thresholds 1,5,14,30 return 2,3,4,5. The rewritten loop is correct; the name defect above remains. |

**Audit of every “Fixed” disposition in `MEGA_QA_12-20-2026.md`**

| Disposition | Result |
|---|---|
| G070 braced limits, variable differential, k domain; separately, reduced odd-k keys | **Verified** by source, generated outputs and exact fraction checks. |
| G072 exceptions count as failures and index mapping is checked | **Verified**, including in-memory probes: one induced exception gives `wrong=1, exceptions=1`; remapping input 1 to the otherwise valid index 25 gives `wrong=1` with expected index 5. |
| Sign-off wording fixed in `qa/README.md` | **Not checkable:** that file is absent. The two supplied results documents acknowledge revisions, but historical model provenance still needs qualification. |
| G072 drawn sequence names | **Verified.** Table omission remains expressly disclosed. |
| G081 induction replaced by weight identity | **Verified** in the active function and generated outputs. An old commented-out function remains inactive. |
| `2005_A2` corrected “in my files” | **Not checkable:** the claimed revised Experiment 08/09 files are absent. The earlier sign-off states the correct zero count at n=1, but does not establish application. |
| G072 68 versus 69 | **Verified:** 68 failing inputs plus one separate wording-check failure before; both zero after. |
| Default builder leaves 2022 untouched; test transcript saved | **Verified** for builder code, identical 2022 snapshots and transcript presence. The transcript records 28 passed, 1 skipped; the test sources are absent, so this suite was not rerun. |
| Scratch deletion guard | **Verified** by inspection and a non-destructive call rejecting this existing non-scratch directory. The destructive builder main was not run. |
| Source hashes recorded | **Verified**, with independent recomputation and the manifest-trust limitation above. |
| Experiment 08 stray `</Content>` and stale 32/32 removed | **Not checkable:** the relevant document is absent. |
| Protocol's “no oracle loosened” wording corrected | **Not checkable:** the protocol is absent. |
| G047 “positive” changed to “nonnegative” | **Verified** in code and generated text. |

**Results-document claim reconciliation and limits**

The numerical before/after claims are supported: G070 has **30 wrong keys among 59** k-values, all even; its JSON `wrong=37` additionally includes six rendering probes and one domain failure, not seven more wrong keys. G072 has **68/101** failing inputs plus a separate wording failure, and G092 has **20/3000** boundary errors. The four other original question/recurrence defects are present. Every supplied after-check returns zero. These are checker results, not a proof of defect-free text.

The G081 fractions, exact identity, count 210 and rounded bound 1847.0 are correct. However, the current `check_g081` checks the count at **(100,350)**, not (7,11); the latter is supported by the earlier review and my separate computation. G072's normalization changes the effective sampling distribution as disclosed. The G081/G091 task rewordings are explicit and mathematically aligned with their new keys.

The saved pytest transcript supports **28 passed, 1 skipped**, including 29 collected tests. I confirmed in memory that the optional 2022 conflict resolution compiles and preserves the round-based side. Its mathematical correctness, the proposed Experiment 08 formula, and the claimed exclusion-test failure with that option are not certified here.

The earlier sign-off supports the reported data-review decisions. The historical six/nine wording mutations, exact earlier model settings, Sonnet drafting settings, 00:26/00:45 timestamps and approximately 20 minutes of agent time, current Fable/Gemini status, and mega-review seat outcomes cannot be independently established from the supplied underlying evidence. The two stated times differ by 19 minutes, consistent with “about 20,” but do not establish agent time. The ledger reports the broader review as incomplete; this narrow proposal verdict does not close it.

I searched the permitted directory's file inventory, `before/`, `after/`, `patches/`, `scripts/`, supplied reports and transcript. It lacks the test sources, `qa/README.md`, raw mega-review replies, revised Experiment 08/09 documents, protocol, released data and repository history. Consequently, I cannot verify “nothing landed,” unchanged external `src/` or `data/`, human-review status, the linked Google Doc, or every externally located Fixed claim. No network, git command, paid API, external project import, or destructive builder execution was used. Rendering assessment was textual; no TeX/MathJax display engine was run. The only task output written is `light_qa.md`.

VERDICT: MERGE
