# Experiment 08 pilot repair, 12-17-2026

**Doc link** [Experiment 08](https://github.com/brando90/putnam-axiom/tree/main/experiments/08_lean4_gold_reference_and_variation_template_audit_start_17Dec2026/pilot_repair)

As of 12-17-2026 13:31 Central, work is in progress. Start was 13:27 Central at acc2bbc.
The previous terminal was at an idle prompt. One owner publishes this directory. No scheduler.
Only the first 32 records of the inherited ledger are inputs. The final original 1947_2 is
linked evidence. No waves, release changes, external messages or paid calls.

Run from this directory with both draft Git objects locally available.

```sh
python3 record.py replay_inventory uv run --offline --python 3.12 --with numpy==2.5.5 python inventory.py
python3 record.py replay_zero python3 ~/.agents/skills/proof-lean-numeric/scripts/lean_check.py --project ../expt_v1/lean --file PutnamAxiom/Resume_1947_2_Zero.lean --decl PutnamAxiom.Resume_1947_2_Zero.witness --decl PutnamAxiom.Resume_1947_2_Zero.zero_value --decl PutnamAxiom.Resume_1947_2_Zero.neg_control --decl PutnamAxiom.Resume_1947_2_Zero.refutes_unqualified_gold --timeout 120
python3 record.py replay_numeric uv run --offline --python 3.12 --with sympy==1.14.0 python ../expt_v1/scripts/check_zero_function.py
```

See logs/lean_gold_check/inventory_final.json for the six frozen hashes checked against the
manifest, generator registration, scoped coverage and remaining identifiers. Draft variation
metadata changed type and numbering and 1976_A4 became 1976_A3 outside scope, so compare
by frozen row offset, checking identifiers with that one exception. Earlier inventory attempts
record both failed alignment assumptions. All released rows stay intact, including the
198 guard failures. The logged override permits this defect audit only.

The zero function compiles with continuity and independently refutes the unrestricted formula.
No other acceptance carries over. Next, assess all exact keys and controls, plus the 11 fresh
statements selected by Python sample with seed 20261217. The old hardcoded set overlaps in
only four positions. Check the template functions and rebuild from a clean checkout.
Use the inherited five-cycle and 600-second per-problem limits. Thinking effort for deterministic
checks is n/a. Independent formalization target is Claude Opus 5.5 high via the subscription
picker. Drafts and diagnostics stay outside the benchmark. No reference acceptance is implied.

## As of 12-17-2026 13:39 Central

Inventory and zero case landed at 573a7ff. The independent arithmetic scripts returned
20 template records and 12 originals, preserving the three combined scopes. The generator
diagnostic returned 440 seeded and 97 forced cases for the 22 explicit templates plus 110
frozen cases. Another 27 checks describe the 2016_A1 generator associated with an original-only
record. Diagnostic comparisons do not certify the formulas. The main Lean work is in progress.
The first blinded request timed out. A second request asks for definitions alone.

```sh
python3 record.py replay_v uv run --python 3.12 --with sympy==1.14.0 python numeric_v.py
python3 record.py replay_o python3 numeric_o.py
(cd ../../.. && uv run --python 3.12 --with numpy==2.5.5 --with sympy==1.14.0 python experiments/08*/pilot_repair/generator.py)
```

## As of 12-17-2026 13:47 Central

The arithmetic milestone landed at affbcb4. The definitions in DualV and DualO came
from a fresh Claude Code session (claude-opus-5-5, Thinking effort high, tools off).
Session input and response are under logs/lean_gold_check. Neither earlier solutions
nor primary Lean sources were supplied. The first attempt timed out at 285 seconds.
The retry supplied definitions. Their proofs may use primary lemmas. The two
renamings and the missing log domain guard are tested explicitly.

The new files are pilot diagnostics. The released data, generator and existing
evidence remain unchanged. No benchmark acceptance or approval to scale follows.
Next run the clean replay below. It makes no model requests. Python 3.12, uv,
Git and elan with Lean 4.22.0 are required. The Lake project fetches its locked
dependencies on first use. A prebuilt Mathlib package cache is optional. The
bundled checker is byte-identical to the [public checker at e803f62](https://github.com/brando90/agents-config/blob/e803f62cc0548041e85ba81826e943bb8e9f2a6a/skills/proof-lean-numeric/scripts/lean_check.py).

```sh
cd ~/putnam-axiom/experiments/08_lean4_gold_reference_and_variation_template_audit_start_17Dec2026/pilot_repair
python3 build.py
```

## As of 12-17-2026 14:00 Central

**Stopped at the pilot boundary. Check 4 fails.** The [report](REPORT.md),
[ledger](results.csv) and [review proposals](corrections.json) replace all
earlier status claims for the inherited 32 IDs. Historical files remain unchanged.
There are 10 PROVED, 18 DISAGREES, one FORMALIZED_UNPROVED and three
UNFORMALIZABLE. The linked original 1947_2 is separate evidence.
No enrollment in later waves. No running job. No accepted reference change.

The clean checkout of origin/main at 5e26407 recompiled 433 primary declarations,
the linked counterexample and both secondary groups. All passed the core-axiom
check. Thinking effort is n/a for deterministic checks and high for the fresh
Opus 5.5 statement definitions. The full command and timing receipts are under
[logs/lean_gold_check](logs/lean_gold_check). The dated primary command lines
from the local historical log are archived in prior_times.json. The old partial
build commands above are provenance only. Use [the public replay](REPORT.md#reproduction-from-github).

The stopping reasons are the missing enclosed-area and arbitrary-polygon proofs,
impossible and unbounded templates, and unresolved variable bindings. The
report shows each disagreement and the out-of-scope changed identifiers.
The next local check requires only the tracked audit receipts and Python.

```sh
python3 report.py
```

## Published replay · 12-17-2026 14:01 Central

The [public replay receipt](logs/lean_gold_check/public_replay.json) records
a clean, detached checkout of fb79576 from origin/main. The Lean sources and
build inputs were byte-identical to the clean 5e26407 build. Isolated Python
recomputed the ledger, report and correction hashes from the tracked evidence.
All 559 generated probes were rechecked without the historical worker log or
any linked Lean package directory. Thinking effort for this replay is n/a.
The primary compiler, fresh statements and timing receipts are separate in
the [report](REPORT.md). Check 4 remains open. No changes to benchmark files.
