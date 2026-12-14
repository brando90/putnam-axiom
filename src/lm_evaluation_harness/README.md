# Putnam-Axiom integration with the Language Model Evaluation Harness

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/src/lm_evaluation_harness/README.md>

**TLDR:** Maintain Putnam-specific task definitions here and install EleutherAI's harness as a dependency. A second project clone or submodule is unnecessary; `v2.0` adds Rylan Schaeffer and Brando Miranda's `math_verify` + reasoning fixes (`#3210`, `#3259`, `max_gen_toks: 2048`, `db75c5f2`) and official upstream normalizer fixes (`#4034`, `#4037`, `#4039`) while preserving historical Minerva functions for replay.

## Source and status

| Directory | Source revision | Role |
|---|---|---|
| [`tasks/putnam_axiom/`](tasks/putnam_axiom/) | `559bd28095842311d62c9ccdf85687f281d80de4` + `v2.0` (12-14-2026) | Four task definitions plus helper code and documentation, updated to `v2.0` with Rylan Schaeffer & Brando Miranda's math/reasoning fixes and upstream normalizer fixes (`#4034`, `#4037`, `#4039`). |
| [`tasks/putnam_axiom_zipfit/`](tasks/putnam_axiom_zipfit/) | `5a2fbe7e4f7e1beb6ffaffaac9d1d1ebea6a752f` + `v2.0` (12-14-2026) | Four separately named task configurations from the historical `zip_fit` branch, updated to `v2.0` with the same math/reasoning and normalizer fixes. |
| [`archive/preview-main/`](archive/preview-main/) | `6af252af7849dcdf2d350c9011de05555ca7e2e4` | Earlier preview documentation, runner and task implementations, including the 53-problem configuration. Historical evidence; excluded from the active include path. |

All original source revisions belong to [the historical fork](https://github.com/brando90/lm-evaluation-harness). Its old `putnam-axiom-preview-lm-evaluation-harness` address redirects there. The original [submission #2946](https://github.com/EleutherAI/lm-evaluation-harness/pull/2946) was superseded by [#3998](https://github.com/EleutherAI/lm-evaluation-harness/pull/3998), merged on 08-14-2026.

[`LICENSE.md`](LICENSE.md) preserves the harness's license. Exact historical import paths and SHA-256 (Secure Hash Algorithm, 256-bit) fingerprints from the 10-04-2026 baseline remain immutable in the [consolidation manifest](../../paper_latex_and_notes/consolidation/manifest.json).

### Version 2.0 math and reasoning fixes (12-14-2026)

- **Gold `\boxed{...}` preservation for `math_verify`** (`EleutherAI/lm-evaluation-harness#3210`, `#3259`, Rylan Schaeffer & Brando Miranda): preserves `\boxed{...}` when parsing reference answers so `math_verify.parse` does not return `[]` on bare LaTeX expressions such as `\dfrac{9}{7}`.
- **Reasoning generation budget** (`#3210#issuecomment-3193885294`): sets `max_gen_toks: 2048` in `putnam_axiom_original.yaml` and `putnam_axiom_zipfit.yaml` so reasoning models are not silently truncated at the harness default `256` tokens.
- **Thinking-trace stripping & boxed-required `math_verify` guard** (`RylanSchaeffer/KoyejoLab-Test-Set-Contam-Generative-Evals@db75c5f2`): strips `<think>...</think>` traces (while preserving pre-`</think>` boxed answers in raw 4-shot stutter), unwraps `\fbox{...}`, and requires `\boxed{...}` or an explicit `Final Answer:` template before calling `math_verify.parse` to prevent bare-number false positives from truncated reasoning.
- **Official upstream normalizer/equivalence fixes**: `#4034` (`is_equiv` non-empty string identity fast-path), `#4037` (LaTeX-command-safe unit removal and indexed `\sqrt[n]{x}` preservation), and `#4039` (thousands-only comma stripping via `-?\d{1,3}(,\d{3})+`). Historical `normalize_final_answer_minerva` and `is_equiv_minerva` are preserved verbatim for controlled comparisons.

## Use from this repository

Install the upstream harness in the environment for an authorized experiment, following its [installation instructions](https://github.com/EleutherAI/lm-evaluation-harness#install). Record the exact installed version or commit in that experiment. Dataset downloads and model execution are separate from installation and offline configuration validation.

The harness supports external task directories. From `~/putnam-axiom`, pass:

```text
--include_path src/lm_evaluation_harness/tasks
```

Use `putnam_axiom_original`, `putnam_axiom_variations`, or `putnam_axiom_variations_org` as appropriate; `putnam_axiom` is the original-task alias. Historical split configurations are `putnam_axiom_zipfit_train`, `putnam_axiom_zipfit_val`, and `putnam_axiom_zipfit_test`; their base `putnam_axiom_zipfit` supplies shared configuration.

For Python callers, construct `lm_eval.tasks.TaskManager(include_path="src/lm_evaluation_harness/tasks")` and pass that manager to the evaluator. Resolve this path against the repository root when running from an experiment directory. See the [official task guide](https://github.com/EleutherAI/lm-evaluation-harness/blob/main/docs/new_task_guide.md).

Do not include `archive/` in task discovery: it contains earlier definitions with overlapping names. Do not rewrite dataset splits, prompts, reference answers or scoring during organizational work. An authorized experiment must first follow the [experiment conventions](../../experiments/README.md) and global model-execution rules.
