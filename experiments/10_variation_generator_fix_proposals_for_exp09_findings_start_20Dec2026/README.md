# Variation-generator fix proposals for the Experiment 09 findings

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/10_variation_generator_fix_proposals_for_exp09_findings_start_20Dec2026/README.md>

**TLDR:** Experiment 09's follow-up named seven variation generators (G045, G047, G070, G072, G081, G091, G092) whose question or key is wrong for some draws. This experiment proposes a text-or-logic patch for each as a reviewable diff, and checks each patch against an independent computation. `src/` and `data/` are not edited.

## Hypothesis and decision criterion
Each patch makes its generator agree with an independent oracle on every checked draw, while the 28 existing generator regression tests still pass. A patch that fails an oracle, or breaks an existing test, is not proposed.

## Dependencies
- Findings: `experiments/09_lean4_statement_and_key_verification_522_originals_100_templates_start_17Dec2026/expt_v1/proposals/PROPOSAL_LIST.md` on branch `audit/dataset-key-text-fixes-2026-12-10`.
- Generators: `src/variations/putnam{1973,1975,2014,2015,2018,2021,2023}.py` at `main`.

## Method
`expt_v1/scripts/apply_patches.py` copies `src/variations/` to a scratch folder and applies exact-string substitutions (each must match once). `expt_v1/scripts/verify_patches.py` runs the oracle checks on the original and the patched copy. The repo's `tests/test_variation_generators.py` and `tests/test_variation_not_near_copy.py` run on the patched copy.

## Structure
`expt_v1/patches/*.diff` (proposed diffs), `expt_v1/scripts/`, `expt_v1/results/verify_{before,after}.json`, `expt_v1/results/RESULTS_generator_fix_proposals.md`.

## Status (12-20-2026)
Complete for the seven proposals. See [results.md](results.md). Not landed: no human has reviewed the diffs, and the benchmark-reference two-family sign-off (Trigger Rule 43) is not done.
