"""Plain-language edition of the frozen-key ledger."""
import re
from collections import Counter
from judgments import review

def render(b,ledger,counts,interval,read):
    summary=read('generator_summary')
    numeric=read('inventory_final')['stdout'].splitlines()
    m=[k for k,g in summary.items() if g['scope']=='explicit' and all(g[w].get('mismatch') for w in ('sample','edge','frozen'))]
    assert len(m)==14
    times=[r['clean_recheck_s'] for r in ledger]
    total=sum(times)
    prior=sum(r['budget_used_sec'] for r in ledger)
    observed=read('clean_build')
    doc=f"""# Putnam-AXIOM Lean gold pilot · 12-17-2026

[Experiment 08](../results.md) · [Frozen-key ledger](results.csv) · [Proposals for review](corrections.json) · [Build receipts](logs/lean_gold_check/rebuild_20261217_134908/build.json)

**Stop at the pilot.** Of the 32 inherited records, {counts['PROVED']} are PROVED ({100*counts['PROVED']/32:.2f}%), {counts['DISAGREES']} have status DISAGREES because at least one frozen key fails, {counts['FORMALIZED_UNPROVED']} is FORMALIZED_UNPROVED and {counts['UNFORMALIZABLE']} are UNFORMALIZABLE as written. The exact 95% Clopper–Pearson interval for the proved fraction is {interval(counts['PROVED'],32)} under binomial sampling. Selection targeted known issues, so this interval does not estimate corpus quality. The earlier claim of 32 verified records is withdrawn.

The unit is an inherited identifier. Thirteen original questions and 22 explicit templates overlap at 1970_A6, 1950_9 and 2018_A1. The ledger holds all 123 frozen boxes, including five sets per template. A contradiction in any one set determines the group status. An unresolved binding or impossible hypothesis with no definite contradiction takes precedence over agreement on other sets. Only PROVED qualifies as verified under the stated readings. None of the proposed changes is approved for publication. No reference labels changed and no four-reviewer or two-family acceptance is claimed.

## What was checked

The [manifest](../expt_v1/data/inventory_manifest.json) freezes main at 47398a5. The original file `data/Putnam_AXIOM_Original_v3.json` contains 522 final boxed strings in the solution field, 318 numerical and 204 algebraic. Under `data/Putnam-AXIOM_Variations_v4/`, `original.json` holds 100 matched originals and `test.json` holds 500 final boxes, 310 numerical and 190 algebraic. Their types are 315 variable, 180 constant and 5 significant. [Inventory receipts](logs/lean_gold_check/inventory_final.json) confirm all six manifest hashes, including the alternate snapshots. The canonical generator is `src/generate_variations.py` with the registered functions in `src/variations/putnam*.py`, tree a42ffb09d90b05a8c9666a2b4bb35927a3c248f5. Of 105 registered functions, 100 are active in v4. Five have no v4 rows (2001_A6, 2001_B6, 2004_A1, 2019_A4 and 2021_A6).

The older variation directories, archives, audit draft 61cba2f and v5 draft fa39be4 are provenance only. Their answers cannot substitute for the frozen boxes. No result from another experiment enters this ledger. The inherited inventory records 295 matches to PutnamBench, all with proof holes. Searches at /tmp/PutnamBench, ~/PutnamBench, ~/compfiles and in the pinned Mathlib Archive found no local proof source to adopt. This repair builds on Experiment 08 and imports no external problem statements.

A fresh checkout of origin/main at [{b['source'][:7]}](https://github.com/brando90/putnam-axiom/commit/{b['source']}) rebuilt every pilot source with Lean 4.22.0 and Mathlib 79e94a0. The only reused Lean artifacts were public dependency packages. All nine Git revisions and tracked package files were checked against the lock. The bundled checker compiled each primary source and inspected every listed declaration with `#print axioms`. Only propext, Classical.choice and Quot.sound were allowed. The checks reject proof holes and unnamed examples. The ten positive records have actual witnesses and theorems refuting perturbed answers. The discussion below describes my reading of the English, which type checking cannot certify. [Before](logs/lean_gold_check/before_build.json) and [after](logs/lean_gold_check/after_build.json) receipts cover the data, generator and original evidence.

The linked **original** 1947_2 is evidence for P04 only. The [existing Lean file](../expt_v1/lean/PutnamAxiom/Resume_1947_2_Zero.lean) and [independent arithmetic](logs/lean_gold_check/zero_numeric.json) reproduce the zero counterexample. The original solution already notes the 0⁰ issue. There is no 33rd input.

## Evidence by record

Each heading corresponds to one CSV row. The linked source gives the exact hypotheses and the wrong-answer theorem. The [template arithmetic](logs/lean_gold_check/numeric_v.json) and [original arithmetic](logs/lean_gold_check/orig_numeric.json) retain the values and controls. A finite numerical test supplies corroboration only. Corrections retain per-set witnesses even when the group also has a matching or ambiguous set.
"""
    for i,r in enumerate(ledger,1):
        doc+=f"\n### P{i:02} · {r['id']} · {r['status']}\n\n[{r['lean_evidence']}]({r['lean_file']}) · {r['notes']}\n"
        if review[i-1][2]:
            doc+='\n'+review[i-1][2]+'\n'
    doc+="""
## Independent statements

The historical alternate list hardcodes positions 1, 6, 10, 12, 14, 17, 18, 26, 27, 30 and 32. Only 6, 10, 30 and 32 overlap the specified draw. A fresh `random.Random(20261217).sample(range(1,33),11)` gives 6, 19, 11, 13, 2, 10, 29, 32, 24, 28 and 30 when positions are numbered from one in ledger order.

Claude Code used claude-opus-5-5 with **Thinking effort** high through the eligible Stanford subscription. The first [request](logs/lean_gold_check/second_timeout.json) timed out at 285 seconds without a usable result. The fresh one-turn [input](logs/lean_gold_check/blinded_input.txt) contained the questions and keys with tools off, no prior proofs or solutions. All 11 [returned definitions](logs/lean_gold_check/second.json) match the tracked namespaces. The subsequent proofs can use primary lemmas. Independence covers statement drafting only. The final receipt audit uses deterministic checks, with Thinking effort n/a. No second model review or benchmark acceptance was run.

Both statements accept the frozen answer for P02, P10, P24 and P29 and reject the controls. The remaining seven expose contradictions, not double acceptance. The [secondary original checks](lean/DualO.lean) refute P28, P30 and P32. Even totalizing the logarithm in P32 breaks symmetry. The [secondary template checks](lean/DualV.lean) refute P11 and resolve P06 and P13 only after distinguishing renamed from literal keys. P06 accepts the sum of the four bound integers and rejects the literal free-symbol sum. P13 calls the middle radius gold, but its wrong candidate is exactly the shortest axis in frozen set 1. It rejects that candidate. P10 now counts actual permutations through a bijection. The [P19 bridge](lean/Bridge19.lean) rejects both the frozen key and a separate wrong value for the first modulus. P19's secondary definition covers only set 1. The primary proof covers all five. Earlier comments about partial checks in DualV precede the appended proofs.

## Generator checks

The released set fails the near-copy guard on 198 of 500 rows. The regression script passed the applicable tests and skipped unavailable v5. A logged defect-audit override kept those rows visible. No dataset was regenerated. For each explicit template, [generator.py](generator.py) drew 20 samples with seeds 42|identifier|1 through 42|identifier|20, forced boundary parameters and switched bindings, then read the five frozen sets. It decoded the rendered text independently of the supplied parameters. [Individual cases](logs/lean_gold_check/generator_cases.jsonl) include the emitted box, test and comparison. [Projections](projections.py) check those numerical comparators against hand translations of the Lean formulas using the supplied parameters. The parser and translations are outside Lean. See the [projection counts](logs/lean_gold_check/projections1.json).

"""
    def fields(c):
        return ' / '.join(str(c.get(x,0)) for x in ('match','mismatch','ambiguous','infeasible'))
    kinds=('sample','edge','frozen')
    totals=[sum((Counter(g[x]) for g in summary.values() if g['scope']=='explicit'),Counter()) for x in kinds]
    assert [sum(z.values()) for z in totals]==[440,97,110]
    doc+="Each cell lists matches / mismatches / ambiguous bindings / infeasible problems. The 2016_A1 row is an auxiliary check of the renaming generator for an original-only record. It is excluded from the totals.\n\n"
    doc+="| Template | Thinking effort | Lean evidence | Sample | Edge | Frozen |\n|---|---|---|---|---|---|\n"
    for k,g in summary.items():
        r=next(r for r in ledger if r['id']==k)
        doc+=f"| {k} | n/a | [{r['lean_evidence']}]({r['lean_file']}) | "+' | '.join(fields(g[x]) for x in kinds)+" |\n"
    doc+="| 22 explicit | n/a | Mixed | "+' | '.join(map(fields,totals))+" |\n"
    doc+="\nEach of these 14 templates produced at least one mismatch in each of the three groups. "+', '.join(m)+'.\n'
    doc+="""
The comparison covers 537 generated probes and 110 frozen rows for explicit templates, plus 22 generated and five frozen for 2016_A1. Of 559 generated probes, 462 check answer values, 22 check signed area only, 44 check witnesses only, 23 are infeasible and eight have ambiguous names. The parser conservatively flags the reused scalar y and the overloaded n even where a conventional reading determines the answer. P03 lacks an enclosed-area proof and P12 lacks a universal upper bound. P05 and P11 cannot supply the requested functions over the stated domains. P01, P04, P06, P13 and P23 need explicit domain or binding decisions. A comparison involving a repaired reading does not certify the original text.

## Coverage outside the pilot

Draft comparison uses file order with an identifier check. Variation labels changed and one out-of-scope identifier changed from 1976_A4 to 1976_A3. These are coverage counts only. No extra problem was solved. The full missing lists for problem text, box or any field are in the [inventory](logs/lean_gold_check/inventory_final.json). The protocol also names 1955_6 and 1971_B4, outside this cohort.
"""
    for stem,pos in [('originals',4),('variation templates',8)]:
        a=numeric[pos]
        mm=re.fullmatch(r'box rows (\d+) covered rows (\d+) distinct (\d+) covered (\d+) missing (.+)',a)
        n,c,total_k,in_k,missing=mm.groups()
        doc+=f"\nFor {stem}, the pilot covers {c} of {n} changed boxes across {in_k} of {total_k} identifiers. Outside this scope are "+missing.replace(',',', ')+'.\n'
    doc+=f"""
Counting changes to either the question or the box gives 9 of 94 original rows and 83 of 215 variation rows across 21 of 61 templates. Including any other field gives 98 original changes and 500 variation changes, including metadata.

## Time and cost

The inherited limit was 600 seconds and five compile-repair cycles per problem. The CSV sums the logged primary compiler wall times in the [prior log](logs/lean_gold_check/prior_times.json) and the repair receipts, including failures and repeated checks. It lists prior and repair invocations separately. I used failed primary compiles as the observable count of repair cycles. Successful checks and unchanged replays are also visible. The ignored historical worker log was available locally. Its dated primary command lines and file hash are preserved in prior_times.json so replay requires no local copy. The original log does not identify all source revisions, so the historical number of distinct edits is unknown. P23 reaches five cumulative failures. Some records have more than five total invocations counting successful checks. The largest cumulative primary compiler time is {max(r['budget_used_sec'] for r in ledger):.3f} seconds. The total is {prior:.3f} seconds, averaging {prior/32:.2f} per record. These process times can overlap. Drafting time and historical unlogged overhead cannot be reconstructed per item. No further proof cycles are running.

The clean build took {observed['elapsed_s']:.2f} seconds overall. Its 32 primary files took {total:.2f} seconds combined, averaging {total/32:.2f} seconds and ranging from {min(times):.2f} to {max(times):.2f}. Individual numerical timings and replay seconds appear separately in the CSV. The two shared second-statement requests took 285 seconds to timeout and 135.09 seconds to return. Secondary development compiles took 49.075 seconds combined. These shared costs are not duplicated across rows. The subscription incurred $0 in paid API charges per record. The successful response reports a list-price estimate of $0.36975 for the batch. No price was returned for the timeout and there is no measured per-item subscription charge.

For planning only, at the observed serial replay rate, 522 originals plus 105 registered templates would take about {627*total/32/3600:.2f} hours for primary checks with a warm dependency cache. At 600 seconds per cell the nominal serial proof budget would be 104.5 hours before shared checks. Drafting, review and future costs are unknown. No additional run is authorized.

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
"""
    return doc
