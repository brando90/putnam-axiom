# PREREG NOTE: variation-guard override for preregistered v4 evaluations (12-05-2026, 12:40 PT)

At 11:32 PT a separate audit added `src/variation_guard.py` (commit 1a9c8af). It makes `eval_run_snap.py` refuse
`Putnam-AXIOM_Variations_v4` because of its near-copies. That audit owns the root cause.

The guard stopped A11's training-template cells for variation sets 2 to 5 (`A11T-r2-v2..v5` FAILED at about 11:5x PT).

A11, A12, A13 and A14 are preregistered on v4: it is the published dataset the paper's numbers come from. They therefore pass
`--allow-near-copies`. Each override is logged to `dispatch/variation_guard_overrides.log` on skampere1.

Near-copies are not hidden. A14 (b) reports every variation score split into near-copy, changed-answer and the rest, with the
always-\boxed{0} baseline alongside. If a cleaned v5 set appears, it is scored as an additional, separately labelled readout.

`run_a11.sh` was running when the guard landed. It is not edited in place; the failed cells rerun through `run_a11b.sh`, a copy with
the flag.
