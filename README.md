# Putnam-AXIOM: A Functional and Static Benchmark for Measuring Higher Level Mathematical Reasoning

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/README.md>

**TLDR:** This is the canonical home for Putnam-AXIOM's datasets, evaluation code, harness integration and experiments. Use the `main` branch here and the local checkout `~/putnam-axiom`.

> **Do the paper's results reproduce?** See [REPRODUCTION.md](REPRODUCTION.md) for the verdict on Sec 3.4 (fine-tuning on originals): what holds, what does not, and why.

## Start here

```bash
git clone https://github.com/brando90/putnam-axiom.git
cd putnam-axiom
```

If you already have `~/putnam-axiom`, use that checkout instead of cloning again. No recursive clone or harness submodule is required.

| Home | Contents |
|---|---|
| [`data/`](data/) | Released original and variation datasets; existing contents preserved. |
| [`src/`](src/) | Shared evaluation, training and variation-generation code. |
| [`src/lm_evaluation_harness/`](src/lm_evaluation_harness/) | Project-owned EleutherAI Language Model Evaluation Harness task files and historical integration snapshots. |
| [`experiments/`](experiments/) | Experiment index, future numbered experiments, and preserved historical experiment work. |
| [`paper_latex_and_notes/`](paper_latex_and_notes/) | Project notes, including the [consolidation record](paper_latex_and_notes/consolidation/README.md). |

Read [`AGENTS.md`](AGENTS.md) or [`CLAUDE.md`](CLAUDE.md) before agent work. New experiments follow [`experiments/README.md`](experiments/README.md): one descriptive numbered folder owns its code, inputs, prompts and results.

The historical harness fork is archived and points here. Its Putnam contribution was merged upstream in [EleutherAI pull request #3998](https://github.com/EleutherAI/lm-evaluation-harness/pull/3998). The [integration guide](src/lm_evaluation_harness/README.md) explains how to load this repository's task definitions using an installed harness.

The launch page remains an unmerged draft in [pull request #5](https://github.com/brando90/putnam-axiom/pull/5). Its source branch is preserved; the consolidation does not publish the website.

## Verify the consolidation

```bash
python3 src/scripts/verify_consolidation.py
```

This offline check verifies imported-file hashes, preservation of the existing datasets and evaluation source, task configuration references, and the absence of tracked submodules. It does not run models or evaluate benchmark correctness. The fixed migration manifest records the 10-04-2026 baseline; intentional future changes must update its checks and provenance explicitly.

## Basic Usage and Evaluation Procedure
To perform an evaluation on Putnam-AXIOM, run `python src/eval.py`, including the appropriate arguments.

* `--data_dir` is the path to the dataset. This should either be `data/Putnam_AXIOM_Original_v3.json` to evaluate Putnam-AXIOM Original or use the appropriate variations file from the variations directories.
* `--prompt_name` specifies whether the prompt has to be modified for certain instruct models. The supported arguments are `general`, `mistral`, `llama`, or `gemma`. Defaults to `general`
* `--model_name` specifies which model to use. This parameter should be set to the Huggingface path of a model that is supported by VLLM. For instance, to evaluate Mistral-7B V0.1, one could set `--model_name` to `mistralai/Mistral-7B-v0.1`.
* `--output_dir` specifies the directory to which the evaluation results are outputted.
* `--temperature` sets the temperature for model generation, with `temperature = 0` being completely deterministic.
* `--top_p` specifies the percentage of the most common tokens that are taken into account for model generation.
* `--max_tokens` specifies the maximum number of tokens for the model generation. Defaults to `2048`.
* `--stop` specifies a stop sequence for the model. Defaults to `Problem:`
* `--repeat_eval` specifies the number of times to repeat the evaluation. Defaults to `5`.
* `--verbose` specifies whether to print a large volume of text output. Defaults to `True`.

For instance, to run Llama-3-8B on the original dataset, one would run

`python src/eval.py --data_dir data/Putnam_AXIOM_Original_v3.json --model_name meta-llama/Meta-Llama-3-8B --output_dir DIRECTORY_PATH`

## Citation

If you find Putnam-AXIOM useful in your research, please cite our ICML 2025 paper ([PMLR](https://proceedings.mlr.press/v267/gulati25a.html) · [arXiv](https://arxiv.org/abs/2508.08292) · [OpenReview](https://openreview.net/forum?id=kqj2Cn3Sxr)):

```bibtex
@inproceedings{gulati2025putnamaxiom,
  title     = {Putnam-{AXIOM}: A Functional \& Static Benchmark for Measuring Higher Level Mathematical Reasoning in {LLM}s},
  author    = {Aryan Gulati and Brando Miranda and Eric Chen and Emily Xia and Kai Fronsdal and Bruno de Moraes Dumont and Sanmi Koyejo},
  booktitle = {Proceedings of the 42nd International Conference on Machine Learning},
  pages     = {20723--20747},
  year      = {2025},
  volume    = {267},
  series    = {Proceedings of Machine Learning Research},
  publisher = {PMLR},
  url       = {https://proceedings.mlr.press/v267/gulati25a.html}
}
```

## Known inconsistencies and fixes (Nov 20 2026)

Recomputed on Nov 20 2026 from the published Table 2 counts and, for the 2026 runs, from the per-question files in `experiments/02_frontier_models_original_vs_variations_nov2026/data/scored/`. The raw per-question logs of the 2024-25 paper runs (o1-preview, GPT-4o, Claude-3.5 Sonnet and the open models) are not in this repository (any branch, any commit), so no paired test is possible for them. They are also not on Brando's Drive, and a file-name search of skampere1, skampere2 and /dfs on Nov 20 2026 (names with o1-preview, LM_outputs, Binary_Analysis) found none. Open items that the repo cannot settle are listed in [`future-work.md`](future-work.md).

| Old figure (paper v2) | Corrected figure | Source file and subset | Still open |
|---|---|---|---|
| Abstract: o1-preview "drops by 19.6% (46.8% relative decrease)" on the paired Variations | 8 points: 51/100 original vs 43/100 variation, i.e. 15.7% relative to the original (18.6% relative to the variation). The plot inputs give 50.61 vs 43.20 (7.41 points, 14.6% relative) | Paper Table 2 (100 matched originals vs the variations, mean of 5 snapshots); `src/data_visualization/interval_gen.py` (Figure 3 inputs). 19.6 / 41.95 = 46.7%, so the 46.8% divides by the 522-problem accuracy (219/522, Table 1) | Where 19.6 comes from. The repo's 100 originals and 500 variations contain no binary answers, so the Appendix A.4 non-binary subset cannot produce it, and a 522-vs-variation drop would be negative for GPT-4o (19.35% vs 22/100). Needs the raw o1-preview logs |
| Sec 4.1: steepest drops "37.5%, 36%, 17%" (R1-Distill-Qwen-32B, GPT-4o, o1-preview) | These are the drop divided by the variation score: 9/24 = 37.5%, 8/22 = 36.4%, 7.41/43.2 = 17.1%. Relative to the original they are 27.3%, 26.7%, 14.6% (Fig 3 inputs) or 15.7% (Table 2 counts) | Paper Table 2 and `interval_gen.py` | The paper should state the denominator; the Introduction's "20-30% relative" uses the original as denominator |
| Abstract and Table 2: variation accuracy is lower for all or nearly all models | 18 of 21 Table 2 rows are lower, 2 are equal (Mistral-7B-v0.3-Base 7 vs 7, Qwen2-Math-7B-Base 9 vs 9), 1 is higher (Llama-3.1-8B 6 vs 7). Claude-3.5 Sonnet 28 vs 27 is a 1-point drop, not distinguishable from zero. Counts are out of 100 on both sides | Paper Table 2 (100 pairs). Without per-question pairing, the exact McNemar p-value is only bounded: under the most favourable pairing it is below 0.05 for 8 rows, under the least favourable for only 2 (Gemma-7B-Instruct 11 vs 2, R1-Distill-Llama-8B 19 vs 7). The conservative unpaired Newcombe 95% interval excludes 0 for 3 rows (those 2 plus R1-Distill-Qwen-7B 23 vs 12) | Per-question pairing for the paper runs, so the real McNemar p-values. The abstract's "eighteen other models" and "ten with non-overlapping intervals" do not match the 21 table rows and cannot be rechecked. The plotted intervals (half-width about 3.4 points for o1-preview) are much narrower than a binomial interval at n=100 (about 9.7 points) and their derivation is undocumented |
| Appendix A.4: binary questions are "26 of 262" originals and "8 of 60" variations | 0 binary answers in the 522 originals, the 100 matched originals and the 500 variations (answer types are only numerical and algebraic) | `data/Putnam_AXIOM_Original_v3.json`, `data/Putnam-AXIOM_Variations_v4/{original,test}.json` | The counts are stale (from the 53/60-problem version). Fig 3 and the A.4 non-binary claim cannot be reproduced without the old logs |
| Sec 3.4: "LoRA fine-tuning ... until convergence", model not named | Model named by Eric Chen (Discord, 05-29-2025) and in the rebuttal: DeepSeek-R1-Distill-Qwen-7B. He said the run was LoRA with full-text next-token loss, and that the rebuttal's "full-parameter" wording was his typo. The March 30 script is that loss (LoRA r=8, 10 epochs, lr 2e-4, no prompt mask). The May 27 script is a later full-parameter 20-epoch file and is not the rebuttal run he described. | Paper Sec 3.4; Discord `#putnam-axiom-koyejo` 05-29-2025; `experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/` (write-up: [`paper/main.pdf`](experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/paper/main.pdf), source [`paper/main.tex`](experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/paper/main.tex)) | The checkpoint, training log, and per-item file for 33% / 80% are still missing (12-04-2026). Epoch count is unresolved (rebuttal says 5, LoRA script says 10, later "until overfit"). No WandB run id is in the repo. |

### Frontier models in 2026 (different models and a different harness than the paper)

Per-question paired drop on the 100 matched originals vs their variations (paper grader, `experiments/02_frontier_models_original_vs_variations_nov2026` and `experiments/03_stair_open_and_gemini4_models_original_vs_variations_start_24Nov2026`; 5 snapshots = 500 pairs where noted, otherwise snapshot 1 = 100 pairs). Interval: bootstrap over the 100 problems (10000 resamples). GPT-4o and Qwen2-Math-7B-Instruct are the paper's models, re-run in Nov 2026.

| Model | Thinking effort | Harness | Date | Original (100) | Variation | Paired drop, points [95% interval] |
|---|---|---|---|---|---|---|
| claude-fable-5-2 (snapshot 1) | max (`--effort max`) | Claude Code 2.1.330 (`--safe-mode -p --tools ""`) | 24Nov2026 | 88.0 | 74.0 | 14.0 [8.0, 21.0] |
| gemini-4-neon-xhigh (snapshot 1) | xhigh (`--effort xhigh`, extra-high) | single-call agy 1.5.15 (`permission_mode=request-review`, `num_turns=1`) | 24Nov2026 | 87.0 | 77.0 | 10.0 [3.0, 18.0] |
| gemini-4-argon-high (snapshot 1) | high (`--effort high`) | single-call agy 1.5.15 (`permission_mode=request-review`, `num_turns=1`) | 24Nov2026 | 88.0 | 77.0 | 11.0 [5.0, 18.0] |
| gemini-4-carbon-high (snapshot 1) | high (`--effort high`) | single-call agy 1.5.15 (`permission_mode=request-review`, `num_turns=1`) | 24Nov2026 | 86.0 | 77.0 | 9.0 [2.0, 16.0] |
| GLM 5.3 (snapshot 1) | default (unset; reasoning active) | STAIR Gateway OpenAI chat API (`temp=0`, `max_tokens=8192`, 0 retries) | 24Nov2026 | 34.0 | 28.0 | 6.0 [-2.0, 14.0] |
| Kimi K3 (snapshot 1) | default (unset; reasoning active) | STAIR Gateway OpenAI chat API (`temp=0`, `max_tokens=8192`, 0 retries) | 26Nov2026 | 67.0 | 57.0 | 10.0 [2.0, 18.0] |
| DeepSeek V4.1 Flash 1017 (snapshot 1) | default (unset) | STAIR Gateway OpenAI chat API (`temp=0`, `max_tokens=8192`, 0 retries) | 27Nov2026 | 65.0 | 51.0 | 14.0 [6.0, 22.0] |
| gpt-6.2-astra | max (`reasoning.effort=max`) | OpenAI Responses API (no tools) | 20Nov2026 | 81.0 | 69.0 | 12.0 [6.4, 18.2] |
| gpt-6-astra | max (`reasoning.effort=max`) | OpenAI Responses API (no tools) | 20Nov2026 | 82.0 | 69.4 | 12.6 [7.0, 19.0] |
| gpt-5.5 | high (`reasoning.effort=high`) | OpenAI Responses API (no tools) | 20Nov2026 | 80.0 | 68.6 | 11.4 [5.6, 18.0] |
| claude-sonnet-5-5 | default (unset; no `--effort`) | Claude Code 2.1.278 (`-p --tools ""`) | 20Nov2026 | 83.0 | 71.2 | 11.8 [5.2, 18.8] |
| claude-opus-5-5 | default (unset; no `--effort`) | Claude Code 2.1.329 (`-p --tools ""`) | 20Nov2026 | 83.0 | 73.6 | 9.4 [3.2, 16.0] |
| gemini-3.8-flash (snapshot 1) | high (`thinkingLevel=high`) | Gemini API `generateContent` (no tools) | 20Nov2026 | 87.0 | 73.0 | 14.0 [7.0, 21.0] |
| gpt-4o (2026 rerun) | n/a (non-reasoning; unset) | OpenAI Responses API (no tools) | 20Nov2026 | 27.0 | 23.4 | 3.6 [-3.8, 11.2] |
| Qwen2-Math-7B-Instruct (2026 rerun) | n/a (non-reasoning; greedy) | HF `transformers` completion (`1024` tokens) | 20Nov2026 | 19.0 | 16.0 | 3.0 [-2.8, 9.2] |

### Which model was fine-tuned, and is there an evaluation harness?

The fine-tuned model in Sec 3.4 is DeepSeek-R1-Distill-Qwen-7B (see the table above).

Yes, an evaluation harness is used. The paper-era evaluation code runs the EleutherAI lm-evaluation-harness with this repo's task files in `src/lm_evaluation_harness/tasks/putnam_axiom/` (tasks `putnam_axiom_original`, `putnam_axiom_variations`, `putnam_axiom_variations_org`; grader in `utils.py`, `process_results` line 97, `is_equiv` line 188):

- `src/lm_harness_eval.py` lines 140-152: vLLM `LLM(...)` wrapped in a custom `MyLM`, then `lm_eval.simple_evaluate(...)` (second call at line 168).
- `src/hf_eval.py` lines 77-81, `src/lmh_evaluation.py` lines 186-198: the same pattern.
- `src/api_eval.py` lines 163 and 173, `src/claude_eval.py` lines 57 and 67: `evaluator.simple_evaluate` with an API-backed `LM` class.
- `src/deepseek_eval.py` lines 72-81 and 127: a vLLM-backed `LM` class passed to `evaluator.simple_evaluate`.
- `src/model_evals/test/*/run*.json` are lm-eval-harness outputs, but on `hendrycks_math` (the TFA correlation study), not on Putnam-AXIOM.

The one exception is `src/eval.py` (lines 12 and 40: vLLM `LLM` and `SamplingParams` called directly, no harness). The 2026 runs in `experiments/02_...` use the harness's 4-shot prompt and this repo's grader but their own driver scripts (`code/run_eval.py`), with no tools or agent.

## Appendix: Reproduction of the Sec 3.4 fine-tuning result (Dec 2026)

**Current verdict (PARTLY, A10 final + A12 analyzed + A11 final, 2026-12-05, 2:50 PM PT).**
- We withdraw the earlier wording that fine-tuning inflates originals in every prompt and model size. That is not true of the 4-shot harness, and it is not true of 7B in Eric's pipeline.
- The L models (7B L, 14B L) were trained on all 522 original problems, not on the 100 evaluation originals alone. Those 100 scored items are included in the 522. Evaluations use the 100 matched originals and their variations.
- In the training-format prompt, with 5 eval seeds and per-request seeds, 7B L gains +39.6 [+31.6, +47.8] and 14B L +43.8 [+35.0, +52.4]; ck800 originals 75.4, +61.8 [+53.6, +69.8]. Variations do not inflate. This inflation requires the instruction prefix: without it the gain collapses (14B L +2.6 [−4.0, +9.2]).
- In Eric's recovered April 2025 evaluation pipeline the conclusion holds for 14B only. Five-seed confirmation: 14B L +13.4 [+5.6, +21.4] (variation set 1); the A10 3-seed, five-set figure was +15.7 [+7.3, +24.0]. Variations do not inflate. 7B shows no effect (+0.8 [−5.6, +7.2]). Eric's recovered 14B checkpoint, compared with base 14B, gains +4.8 [−2.2, +11.8] in this 5-seed P run (CI includes 0).
- In the 4-shot harness the 14B gain is reversed: 14B L 13.7 vs base 14B 23.7, −10.0 [−16.0, −4.3]; ck800 −11.3 [−17.3, −5.7]. Variations also fall. This is a real scored-answer drop (fine-tuned models get shorter and box more often), supporting the narrower claim that fine-tuning shortened the reasoning and hurt accuracy on Putnam problems, not general reasoning destruction. A15 is the causal test.
- The published 80 / 33 could not be reproduced.
- A11 (closest rebuild of the historical 10-epoch scripts) is final: it does not reproduce 80 percent and 33 percent and does not inflate on the training template (16.4 percent to 14.6 percent, intervals include 0). Those runs finished at losses near 0.5, unlike stop-rule 7B L (epoch 49, loss 0.035).
- Pending: the wide learning-rate grid (A13), still queued behind remaining v5 rescores. Curves first; full map ETA Sunday Dec 6, about 8 AM to noon PT.

**On Eric's original runs.** We trust Eric's original runs and treat his recovered April 2025 evaluation as the authoritative original pipeline. Not matching 80 / 33 does not reflect doubt about his work. The gap is best explained by (not proven to be) three things: the final checkpoint is gone, the second-round training settings can't be recovered, and single runs are noisy (Eric measured up to 9 points of run-to-run variation).

**Summary of Eric's message** ([verbatim](docs/provenance/eric_discord_2026-12.md)):
- The 7B checkpoint behind 80 / 33 and its second-round ("additional tuning") training settings are unrecoverable. skampere1 storage was emptied in Aug 2025.
- The evaluation is recoverable exactly. His recovered 0-shot prompt is byte-identical to what the Jan 2025 harness (commit `157ba840`) builds.
- Base 7B in that pipeline scores 15.4 (95% CI 12.2 to 18.6) on originals vs the paper's 23, and 11.8 vs 12 on variations.
- Runs vary by up to 9 points.

**Details:**
- [REPRODUCTION.md](REPRODUCTION.md): full verdict, per-number provenance, CIs, rerun commands, status.
- [Eval prompt formats and why they matter](REPRODUCTION.md#eval-prompt-formats-and-why-they-matter).
- [Sanity checks](REPRODUCTION.md#sanity-checks) ([docs/reproduction/SANITY_CHECKS.md](docs/reproduction/SANITY_CHECKS.md)).
