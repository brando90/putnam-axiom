# Experiment 10 Live Results: variation-generator fix proposals

**Status:** COMPLETE for the seven proposals (started 12-20-2026 00:26 CST, last updated 12-20-2026 00:45 CST).
**Predicted vs actual time:** no estimate was given for this overnight task; actual about 20 minutes of agent time.
**Thinking effort:** patches drafted with Claude Sonnet 5.5 at high; checks are deterministic code.

| Generator (problem) | Thinking effort | Defects before | Failures in these checks after | Check |
|---|---|---|---|---|
| G045 (1973_A1) | n/a (code) | 1 ill-posed question | 0 | key 1/4 vs grid minimum; question phrase |
| G047 (1975_B5) | n/a (code) | 1 misprinted recursion | 0 | sum equals e^{pe}; generated box; question phrase |
| G070 (2014_B2) | n/a (code) | 30 of 59 keys wrong (all even k), unbraced multi-digit TeX limits, k = 1 crash, stale `dx` | 0 | key vs closed form and a linear program; rendered TeX; k domain |
| G072 (2015_A2) | n/a (code) | 68 of 101 inputs (plus 1 wording defect) | 0 | exact recurrence; all-k modular check; index mapping; variable names |
| G081 (2018_B6) | n/a (code) | 1 question asks the wrong thing | 0 | exact weight identity, exact count, generated question and box |
| G091 (2021_B6) | n/a (code) | 1 question with no fixed answer | 0 | nondecreasing ratio, minimum 1/4; question and box; c_2021 domain |
| G092 (2023_A1) | n/a (code) | 20 of 3000 inputs (square pyramidal c) | 0 | brute-force least n |

**What these checks are.** They test the generated keys and specific phrases or renderings. They do **not** certify that a rewritten question is the intended problem: a mutation test by the mega QA reviewers showed that six wording changes still pass. Question wording needs human or second-family review.

Existing tests on the patched copy (seven patches, `putnam2022.py` left excluded): 28 passed, 1 skipped; transcript in [pytest_patched_seven_12-20-2026.txt](expt_v1/results/pytest_patched_seven_12-20-2026.txt). Second-family review (GPT-6 Astra, ultra; [qa/](expt_v1/qa/README.md)): four of five data fixes accepted, my G081 rejected and rewritten, G072 and G091 corrected; Claude Fable 5.1 max half pending. Details: [RESULTS_generator_fix_proposals.md](expt_v1/results/RESULTS_generator_fix_proposals.md). Diffs: [patches/](expt_v1/patches/).

**Companion Google Doc:** <https://docs.google.com/document/d/1UPyupDD6hjH2ITmZ2heQGHsqkPHm3oi_LTPI6LnVrMU/edit>

**TLDR-end:** [putnam-axiom: generator-fixes] Seven proposed generator patches pass key and rendering checks and keep the existing tests passing; wording is not certified, nothing is landed and no human has reviewed them.

## Mega QA (12-20-2026), pinned snapshot 8fea329
Four seats requested: Claude Opus 5.5 at max, Codex (xhigh), Cursor agent (Grok 4.7), Gemini. Result: **INCOMPLETE and DO-NOT-MERGE**: Claude and Codex reported DO-NOT-MERGE, Cursor's reply ended with DO-NOT-MERGE but broke the format check, and Gemini hit its quota (rerun pending). Findings and what changed: [qa/MEGA_QA_12-20-2026.md](expt_v1/qa/MEGA_QA_12-20-2026.md).

## Light QA (12-20-2026 evening)
One Codex review (`1 model, 1 stage`) of the revised patches: no blocker or major defect, verdict MERGE as proposals, six minor findings handled ([qa/light_qa_12-20-2026/README.md](expt_v1/qa/light_qa_12-20-2026/README.md)). It does not close the mega QA, which still needs UB9's Experiment 09 fixes, all four seats and the Fable 5.1 max sign-off.
