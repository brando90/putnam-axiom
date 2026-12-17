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
