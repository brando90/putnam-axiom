# Old-versus-corrected key re-scoring of archived model outputs

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/11_old_vs_corrected_key_rescoring_of_archived_outputs_start_20Dec2026/README.md>

**TLDR:** Re-scores 15 archived models (matched-100 slots) and 7 of them on the full 522 originals and 500 variations against three key sets: the released keys, the audit branch's draft keys, and those plus UB9's five proposed fixes. No model calls, $0. Rankings barely move, but the original-minus-variation drop on the matched-100 pairs falls from a median of 10.77 pp to 0.0 pp under the draft keys. The draft keys are unreviewed, so this is a sensitivity analysis, not a corrected benchmark.

## Hypothesis and decision criterion
- **Question:** how much would the draft answer-key corrections change published accuracies, model rankings and the original-vs-variation drop?
- **Decision criterion (recorded in [PROTOCOL.md](PROTOCOL.md)):** rankings count as stable if Spearman is at least 0.95 on each panel and split; any accuracy shift is reported with a paired bootstrap interval. No claim that the draft keys are correct.

## Dependencies
- Archived raw outputs: Experiments 02 and 03 (`data/raw_outputs/*.jsonl.gz`), scorer `src/lm_evaluation_harness/tasks/putnam_axiom/utils.py` (v2.0, Experiment 07).
- Key sets: `main` released data; `origin/audit/dataset-key-text-fixes-2026-12-10` at `9ce5bf2`; Experiment 09 proposals `patches.json` (applied with UB9's dry-run script).

## Structure
`expt_v1/scripts/rescore_old_vs_corrected.py` (scoring, summaries), `expt_v1/scripts/analyze_paired_drop.py` (paired drop), `expt_v1/results/` (`slot_scores.csv`, `model_summary.csv`, `rank_stability.json`, `changed_keys_model_consensus.csv`, `paired_drop_matched100.json`, `RESULTS_old_vs_corrected_rescoring.md`).

**Companion Google Doc (12-20-2026):** <https://docs.google.com/document/d/1onAZYcZ7YtDqGWdkUdKO_vCCfW8EzIeQ7cc9o7LsjM4/edit>

## Status (12-20-2026)
Complete. See [results.md](results.md).
