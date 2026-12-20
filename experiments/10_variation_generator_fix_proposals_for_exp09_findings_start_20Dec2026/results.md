# Experiment 10 Live Results: variation-generator fix proposals

**Status:** COMPLETE for the seven proposals (started 12-20-2026 00:26 CST, last updated 12-20-2026 00:45 CST).
**Predicted vs actual time:** no estimate was given for this overnight task; actual about 20 minutes of agent time.
**Thinking effort:** patches drafted with Claude Sonnet 5.5 at high; checks are deterministic code.

| Generator (problem) | Thinking effort | Wrong cases before | Wrong cases after | Oracle |
|---|---|---:|---:|---|
| G045 (1973_A1) | n/a (code) | 1 of 1 (ill-posed question) | 0 | grid minimum 1/4 |
| G047 (1975_B5) | n/a (code) | 1 of 1 (recursion misprinted) | 0 | sum equals e^{p e} |
| G070 (2014_B2) | n/a (code) | 30 of 59 (all even k) | 0 | closed form plus linear program |
| G072 (2015_A2) | n/a (code) | 68 of 101 | 0 | exact recurrence, smallest odd prime factor |
| G081 (2018_B6) | n/a (code) | 1 of 1 (asks cardinality, key is a bound) | 0 | c = 1009/1024 verified, tight to 1.5% at k = 2000 |
| G091 (2021_B6) | n/a (code) | 1 of 1 (no fixed answer) | 0 | nondecreasing ratio, minimum 1/4 |
| G092 (2023_A1) | n/a (code) | 20 of 3000 (square pyramidal c) | 0 | brute-force least n |

Existing tests on the patched copy: 28 passed, 1 skipped. Details: [RESULTS_generator_fix_proposals.md](expt_v1/results/RESULTS_generator_fix_proposals.md). Diffs: [patches/](expt_v1/patches/).

**Companion Google Doc:** <https://docs.google.com/document/d/1UPyupDD6hjH2ITmZ2heQGHsqkPHm3oi_LTPI6LnVrMU/edit>

**TLDR-end:** [putnam-axiom: generator-fixes] Seven proposed generator patches each reach zero wrong cases on independent oracles and keep the existing tests passing; nothing is landed and none has been human-reviewed.
