# PREREG AMENDMENT 07: score the 14B adapter with the harness context exactly as lm-eval rendered it (12-04-2026, ~19:50 PT)

Grok Bot for Brando. Written and pushed BEFORE any cell named here has run.

## Finding that motivates it (code reading, read-only)
Eric's eval (`src/lm_harness_eval.py` @0a376c1) uses the emxia18 lm-eval fork. At d36eb095 (the version in force on Apr 1
2025), `api/task.py::fewshot_context` returns `description + sampler.get_context(...) + doc_to_text(doc)`.
`api/samplers.py::get_context` builds each shot as `doc_to_text + target_delimiter + target + fewshot_delimiter`, with defaults
`target_delimiter=" "` and `fewshot_delimiter="\n\n"`. So the real context is
`DESCRIPTION + "Problem:\n{p1}\n\nSolution: {s1}\n\n" + ... + "Problem:\n{p}\n\nSolution:"`: no separator after the
description, and a space (not a newline) before each shot's solution. Our `harness` format (eval_generate.build_prompt)
inserts "\n\n" after the description and "\n" before each solution. The grader functions are AST-identical to d36eb095
except `process_results`, whose only difference is that it takes a string instead of a vLLM output object. Sampling
(T 0.9, top-p 0.95, max_tokens 2048, stop 'Problem:\n') and data files (sha256-identical) are the same.

## Cells (3 seeds, same sampling and grader, variation snapshot 1)
`E14H-base`, `E14H-ck800` (primary), `E14H-ck700` via `eval_run_snap.py --prompt-format harness_exact`.

## Readouts (same as AMENDMENT 01)
Per-split accuracy with 95% CIs, gains vs E14H-base (paired bootstrap), gap with CI, McNemar. "Statistically compatible" =
80 inside the ck800 originals CI and 33 inside its variations CI. The comparison with `harness` (E14-*) and `eric_train`
(E14T-*) is descriptive. If the cells finish in time, the 7B base, LC-conv and MC-conv will also be scored in this format
under the same readouts; anything else needs a new amendment.
