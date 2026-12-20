# Experiment 10 Live Results: variation-generator fix proposals

**Status:** COMPLETE for the seven proposals (started 12-20-2026 00:26 CST, last updated 12-20-2026 00:45 CST).
**Predicted vs actual time:** no estimate was given for this overnight task; actual about 20 minutes of agent time.
**Thinking effort:** patches drafted with Claude Sonnet 5.5 at high; checks are deterministic code.

| Generator (problem) | Thinking effort | Wrong cases before | Wrong cases after | Oracle |
|---|---|---:|---:|---|
| G045 (1973_A1) | n/a (code) | 1 of 1 (ill-posed question) | 0 | grid minimum 1/4 |
| G047 (1975_B5) | n/a (code) | 1 of 1 (recursion misprinted) | 0 | sum equals e^{p e} |
| G070 (2014_B2) | n/a (code) | 30 of 59 (all even k) | 0 | closed form plus linear program |
| G072 (2015_A2) | n/a (code) | 69 of 101 | 0 | exact recurrence plus all-k period check mod primes below 181 |
| G081 (2018_B6) | n/a (code) | 1 of 1 (asks cardinality, key is a bound) | 0 | exact weight identity (k = 1..8) and exact count |
| G091 (2021_B6) | n/a (code) | 1 of 1 (no fixed answer) | 0 | nondecreasing ratio, minimum 1/4 |
| G092 (2023_A1) | n/a (code) | 20 of 3000 (square pyramidal c) | 0 | brute-force least n |

Existing tests on the patched copy: 28 passed, 1 skipped. Second-family review (GPT-6 Astra, ultra; [qa/](expt_v1/qa/README.md)): four of five data fixes accepted, my G081 rejected and rewritten, G072 and G091 corrected; Claude Fable 5.1 max half pending. Details: [RESULTS_generator_fix_proposals.md](expt_v1/results/RESULTS_generator_fix_proposals.md). Diffs: [patches/](expt_v1/patches/).

**Companion Google Doc:** <https://docs.google.com/document/d/1UPyupDD6hjH2ITmZ2heQGHsqkPHm3oi_LTPI6LnVrMU/edit>

**TLDR-end:** [putnam-axiom: generator-fixes] Seven proposed generator patches each reach zero wrong cases on independent oracles and keep the existing tests passing; nothing is landed and none has been human-reviewed.
