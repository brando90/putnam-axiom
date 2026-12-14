# Putnam-Axiom experiment index

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/README.md>

**TLDR:** This is the canonical index for experiments in `~/putnam-axiom`. Consolidation preserves historical material without starting a run or claiming a historical experiment is complete; new authorized work uses numbered, descriptive homes with versioned runs and live results.

## Current index

| Canonical home | Scope and provenance | Verified status |
|---|---|---|
| [`01_sft_logic_contamination_and_tfa_original_vs_variations/`](01_sft_logic_contamination_and_tfa_original_vs_variations/) | Supervised fine-tuning (SFT) logic contamination (`Epoch 0, 1, 3, 5, 10` on `Qwen/Qwen3-1.7B`, `google/gemma-2b-it`, and `deepseek-ai/deepseek-math-7b-instruct`) and reference-based Teacher-Forced Accuracy ($\text{TFA}_{\text{sol}}$, $\text{TFA}_{\text{box}}$) and Cross-Entropy ($\text{TFCE}_{\text{sol}}$) vs. free-generation Boxed-Answer Exact Match ($\text{EM}$) across 20 published baselines, 10 live open-weight models (`5` families) on SNAP (`skampere1`), and 3 evaluation splits (`orig_contaminated` [$N=100$], `func_variations` [`v1` $N=100$, `all5` $N=500$], `orig_unseen_control` [$N=100$]). | `COMPLETE` (updated `11-23-2026`; 3-stage `agy` Mega QA PASSED — cross-company Anthropic gate unmet [HTTP 429]): [`RESULTS_v1`](01_sft_logic_contamination_and_tfa_original_vs_variations/RESULTS_sft_logic_contamination_and_tfa_v1.md), [`results.md`](01_sft_logic_contamination_and_tfa_original_vs_variations/results.md), [`CKPT`](01_sft_logic_contamination_and_tfa_original_vs_variations/CKPT_sft_logic_contamination_and_tfa.md), [`QA receipt`](01_sft_logic_contamination_and_tfa_original_vs_variations/expt_v1/results/mega_qa_agy_11-23-2026.json). |
| [`02_frontier_models_original_vs_variations_nov2026/`](02_frontier_models_original_vs_variations_nov2026/) | Plain one-turn runs (no tools, no agent) of Claude Opus 5.5 and Sonnet 5.5, gpt-6.2-astra, gpt-6-astra, gpt-5.5 and Gemini 3.8 Flash on Original (522) and Functional Variations (500), with GPT-4o and Qwen2-Math-7B-Instruct reruns as pipeline checks against the paper, plus `claude-fable-5-2` (`effort=max`) on matched 100 Originals + Snapshot-1 Variations (`200` tasks). | `PARTIAL` (11-23-2026): [`RESULTS`](02_frontier_models_original_vs_variations_nov2026/RESULTS_frontier_models_original_vs_variations_nov2026.md), [`PROTOCOL`](02_frontier_models_original_vs_variations_nov2026/PROTOCOL.md), [`results.md`](02_frontier_models_original_vs_variations_nov2026/results.md), [`CKPT`](02_frontier_models_original_vs_variations_nov2026/CKPT_fable52_max_eval.md); Opus 5.5 and Gemini variation rows incomplete; Fable 5.2 Max (`200`-task matched-100 + var-1) complete (`88.0%` vs `74.0%`, drop `14.0 [8.0, 21.0]`, `p-val=0.0001221`). |
| [`03_stair_open_and_gemini4_models_original_vs_variations_start_24Nov2026/`](03_stair_open_and_gemini4_models_original_vs_variations_start_24Nov2026/) | Single-call no-tool evaluation on the `100` matched Originals vs Snapshot-1 Functional Variations (`100` pairs/model): STAIR Gateway open models (`GLM 5.3`, `Kimi K3`, `DeepSeek V4.1 Flash 1017`, `skampere1`, `240`/day cap, `$15` stop; `GLM 5.3 Flash` returned HTTP 400) and local `agy` Gemini 4 models (`gemini-4-neon-xhigh`, `gemini-4-argon-high`, `gemini-4-carbon-high`). | `IN_PROGRESS` (`11-24-2026`): [`README`](03_stair_open_and_gemini4_models_original_vs_variations_start_24Nov2026/README.md), [`PROTOCOL`](03_stair_open_and_gemini4_models_original_vs_variations_start_24Nov2026/PROTOCOL.md), [`results.md`](03_stair_open_and_gemini4_models_original_vs_variations_start_24Nov2026/results.md), [`CKPT`](03_stair_open_and_gemini4_models_original_vs_variations_start_24Nov2026/CKPT_stair_and_gemini4_eval.md). |
| [`04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/`](04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/) | Provenance of the ICML 2025 Section 3.4 fine-tune (reported 23%→80% on 100 originals, 12%→33% on 100 variations) and a locked re-run of `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B`. Thinking effort of the 12-04-2026 audit: max (`claude-opus-5-5-max`). Historical training effort: unknown (no effort field in the 2025 scripts, paper, rebuttal, or Discord). | `COMPLETE` (12-13-2026). Final verdict in [`06_sec34_final_verdict_13Dec2026/`](06_sec34_final_verdict_13Dec2026/README.md): confirmed only when LoRA training reaches loss about 0.03 and the eval prompt matches training (7B LR 1e-3: originals 16.4% → 78.4%, variations 14.0% → 12.1%); the published 23%→80% / 12%→33% pair is not reproduced. [`RESULTS`](04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/RESULTS_sec34_ft_recovery.md), [`results.md`](04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/results.md), [`PROTOCOL`](04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/PROTOCOL.md). |
| [`05_matched_grader_and_key_replay_start_11Dec2026/`](05_matched_grader_and_key_replay_start_11Dec2026/) | Fixed-response comparison of scoring policies on the November 2026 archive. | [Results](05_matched_grader_and_key_replay_start_11Dec2026/results.md) and [protocol](05_matched_grader_and_key_replay_start_11Dec2026/PROTOCOL.md). Proposed answer keys remain provisional. |
| [`06_sec34_final_verdict_13Dec2026/`](06_sec34_final_verdict_13Dec2026/) | Final verdict on the Section 3.4 hypothesis (fine-tuning on originals inflates originals, not variations) from experiment 04's A10–A15 runs, the A13 learning-rate grid and Eric Chen's recovered 14B checkpoint; Cursor and Gemini QA reviews; publishability verdict. No new GPU runs. | `COMPLETE` (12-13-2026): [`README`](06_sec34_final_verdict_13Dec2026/README.md). |
| [`07_lm_harness_rylan_math_verify_and_reasoning_replay_start_12Dec2026/`](07_lm_harness_rylan_math_verify_and_reasoning_replay_start_12Dec2026/) | Pure-CPU verification of `src/lm_evaluation_harness/tasks/putnam_axiom/` `v2.0` (Rylan Schaeffer & Brando Miranda's `math_verify` and reasoning fixes `#3210`, `#3259`, `max_gen_toks: 2048`, `db75c5f2`, plus official upstream `#4034`, `#4037`, `#4039`) on `522` Originals, `500` Variations v4, and `15` archived models (`3,000` matched-100 slots; thinking efforts recorded per model from raw logs). | `COMPLETE` (12-14-2026; 4-reviewer Mega QA `INCOMPLETE` [`2/4` seats `ok`: `agy`, `codex`; missing: `claude` CLI 5h limit until `1:30pm PST`, `cursor-grok` timeout; all `agy`+`codex` findings fixed & re-verified]): [`README`](07_lm_harness_rylan_math_verify_and_reasoning_replay_start_12Dec2026/README.md), [`PROTOCOL`](07_lm_harness_rylan_math_verify_and_reasoning_replay_start_12Dec2026/PROTOCOL.md), [`results.md`](07_lm_harness_rylan_math_verify_and_reasoning_replay_start_12Dec2026/results.md), [`RESULTS`](07_lm_harness_rylan_math_verify_and_reasoning_replay_start_12Dec2026/expt_v1/results/RESULTS_rylan_lm_harness_replay.md), [`CKPT`](07_lm_harness_rylan_math_verify_and_reasoning_replay_start_12Dec2026/CKPT_rylan_lm_harness_replay.md), [`QA`](07_lm_harness_rylan_math_verify_and_reasoning_replay_start_12Dec2026/qa/RECONCILIATION_14Dec2026.md). |
| [`archive/legacy_logic_contamination/`](archive/legacy_logic_contamination/) | Preserved experiment-specific material from the historical `logic_contamination_experiments` branch; original paths and source revisions are recorded in the [consolidation receipt](../paper_latex_and_notes/consolidation/README.md). | Historical snapshot preserved; execution and results unverified. Archival storage is not a scientific completion verdict. |

The historical snapshot includes the following legacy names. They remain identifiable without allocating new experiment numbers or rewriting their records:

| Historical path in the source branch | Scope evidenced by the files | Outcome |
|---|---|---|
| `experiments/2024/11_nov/` | Training, dataset and tokenization debugging scripts and a sweep configuration. | Unverified. |
| `experiments/logic_contamination/` | A proposed comparison involving training on 53 original Putnam-Axiom examples, with training/inference debugging material. | Hypothesis recorded; no validated outcome asserted here. |
| `experiments/putnam_human_eval_study/` | Human-evaluation preparation, including a 2023 Putnam problem document and dummy optical character recognition (OCR) data. | Preparation artifacts; study execution unverified. |
| `experiments/levenshtein_pg.py` | A small edit-distance demonstration. | Legacy scratch code; not a numbered experiment. |

The exact archived layout is recorded by the consolidation manifest. This table is a provenance index, not permission to run archived scripts. Existing filenames and dates remain unchanged.

## New authorized experiments

Read `~/agents-config/workflows/expts-and-results.md` ([online workflow](https://github.com/brando90/agents-config/blob/main/workflows/expts-and-results.md)) and the current `~/agents-config/INDEX_RULES.md` first. Before choosing the next unused number, check this index, archives, reserved numbers, active branches/worktrees and other owners. Reuse a matching existing home for a continuation.

Create `~/putnam-axiom/experiments/<NN>_<descriptive_setup>/` only for authorized work. The name should say what is compared or measured and the relevant split. Honor an exact user name or workstream label and define the label in the index. Do not preassign a number in this document.

```text
experiments/<NN>_<descriptive_setup>/
├── README.md                 # hypothesis, criterion, method, dependencies, status
├── PROTOCOL.md               # frozen before model-budget spending
├── results.md                # live result ledger, created at launch
├── CKPT_<task>.md            # dated checkpoint for long/dispatched work
└── expt_v1/                  # new setup changes get expt_v2/, and so on
    ├── cc.md                # version-specific execution prompt
    ├── scripts/             # experiment-specific implementation
    ├── data/                # inputs/derived data, subject to access rules
    └── results/             # outputs and RESULTS_<topic>.md reports
```

The tree is a convention, not a scaffold to create before work is authorized. Add a row with the canonical path, question/setup, exact model identifiers and effort when applicable, state, and report links. Preserve each version's inputs and evidence; never overwrite a frozen run to make a new attempt look like the old one.

Before measurement, name the consequential uncertainty, cheapest sufficient comparison, decision criterion and resource bound. A model-budget-spending run needs the locked protocol, complete manifest, exact settings and bounded execution/continuation rules. An evaluation covers every declared model × task × seed/repetition cell, includes the global completion reminder in initial and continuation prompts, and keeps failures, missing and interrupted cells in the full denominator. One successful example does not complete a declared evaluation.

Keep experiment-specific code, data, prompts, configurations, manifests, logs, plots, reports and source archives beneath the same canonical home. Shared production dependencies can remain in `~/putnam-axiom/src/`, and released benchmark data in `~/putnam-axiom/data/`; link them from the experiment. External storage requires an exact location, reason, version/hash where practical and retrieval instructions. Respect private-data and credential boundaries.

## Live records and reporting

Create `results.md` when execution begins. Record the actual start/update timestamps, current state, phase status, measured counts, failures and unresolved stages; commit and push meaningful updates so progress is visible from the canonical repository. Keep detailed outputs and timestamped `RESULTS_<topic>_<MM-DD-YYYY__HH-MM-SS>.md` snapshots under the active version's `results/`. Root `results.md` points to the latest authoritative reports and ends with a project-tagged `**TLDR-end:**`; do not add an opening summary to this live result ledger.

Long or dispatched work also keeps `CKPT_<task>.md` (CKPT means checkpoint), with real `Created:` and `Last updated:` timestamps, execution identity, state, completed steps, blockers and the exact next resume action. Use month-day-year for new human-facing dates. Ordinary experiment documentation uses a title, document link and opening `**TLDR:**`; reusable execution prompts follow the global opening and closing summary formats.

Markdown reports inside the experiment are the primary reporting deliverable. External dashboards and report services require an explicit request. Record measured outcomes, denominators, uncertainty and limitations using `~/agents-config/workflows/statistics-reporting.md`; never infer scientific success from a stopped process, a folder name or a historical script. All model work follows the approved authenticated command-line route and existing resource limits.

## Optional ideas and archives

Use `experiments/ideas/<descriptive_setup>/` for deferred or uncertain-priority proposals, with a separate `experiments/ideas/README.md` index when ideas exist. Keep the hypothesis, motivation, uncertainty, minimal comparison and revisit condition in the idea README; record execution `DEFERRED — NOT RUN` separately from paper inclusion `UNDECIDED`, `INCLUDE` or `OMIT`. Recording an idea does not authorize execution, and a deferred proposal needs no run folders, live results, checkpoint or paper draft.

For an executed strand with a final verdict and no live dependency, move it to `experiments/archive/` in the same commit that records completion/stopping, with a one-sentence outcome and old-to-new map in `experiments/archive/README.md`. Check imports, tests, automation and paper links first; promote shared infrastructure to its established code home rather than burying it in an archive. A README must name any live dependency that keeps concluded work active. Preserve frozen paths/results and coordinate any move of a running checkout.

The consolidation snapshot above is historical preservation with unverified execution status; it is not a newly concluded experiment. No folder renaming, archive entry or policy document authorizes new measurement, a restart, website publication or a change to benchmark reference data.

## Folder dates

Git history (`git log --follow -- <folder>`) is the authority for experiment folder dates; existing pre-Rule-88 folders keep their historical directory names to avoid breaking references:

- `01_sft_logic_contamination_and_tfa_original_vs_variations/`: started `18Oct2026` (`76195bf`), updated `23Nov2026` (`c8564ed`).
- `02_frontier_models_original_vs_variations_nov2026/`: started `20Nov2026` (`0a5fa0b`), updated `24Nov2026` (`9e70e7c`).
- `03_stair_open_and_gemini4_models_original_vs_variations_start_24Nov2026/`: started `24Nov2026`.
- `04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/`: started `04Dec2026`.
