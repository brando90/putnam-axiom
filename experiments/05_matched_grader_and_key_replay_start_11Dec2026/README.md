# Grader and key sensitivity in Putnam-AXIOM • 12-11-2026

As of 12-11-2026. We replayed the same questions and archived model outputs to estimate how grading alone can change the difference between original-problem accuracy and first-variation accuracy. The original 100 slots include one mislabeled family. We also evaluated the subset with stable prompts and aligned problem identities.

- [Locked comparison and falsifier](PROTOCOL.md)
- [Results, denominators and uncertainty](results.md)
- [Mathematical review, including all ten changed keys eligible for the 100-pair comparison](expt_v1/ADJUDICATION.md)
- [Additional parser controls](expt_v1/AMENDMENT.md) and [experimental patch against the draft only](expt_v1/parser.patch)
- [Run instructions](expt_v1/cc.md) and [checkpoint](CKPT_replay.md)
- [Panel and model statistics](expt_v1/results/paired.json) and [model names, harnesses, thinking effort and input hashes](expt_v1/results/manifest.json)

The prediction was that changing the grader alone would reduce the average gap across the 15 fixed configurations. We checked that prediction before interpreting changes from proposed answer keys. Every score uses archived model replies. Archived slots lacking a usable reply retain zero credit. These results assess the November 2026 runs in Experiments 02 and 03. The 2025 paper's model replies would require a separate archive.

## Reproduce

Use CPython 3.11.6, SymPy 1.14.0, antlr4-python3-runtime 4.11.0, NumPy 2.2.6 and pytest 8.4.2. Run from the repository root with the pinned commits available. The replay reads source bytes with Git. The historical replay option logs the near-copy override and limits its purpose to rescoring answers already generated against version 4.

```sh
git fetch origin audit/dataset-key-text-fixes-2026-12-10
replay=experiments/05_matched_grader_and_key_replay_start_11Dec2026/expt_v1
python -B "$replay/replay.py" --historical-replay
python -B "$replay/parser_sensitivity.py" --historical-replay
python -B "$replay/key_checks.py"
python -B "$replay/analyze.py"
```

| File | Role |
|---|---|
| `expt_v1/replay.py` | Load two frozen graders, reconstruct task identities, log the guard outcome and score all archived model slots. |
| `expt_v1/parser_sensitivity.py` | Apply and test a provisional parser patch inside a temporary directory, repeat controls and replay the fixed 100 pairs. |
| `expt_v1/key_checks.py` | Compare selected draft expressions against exact arithmetic and independent calculations. |
| `expt_v1/analyze.py` | Reconcile archived results, compare the draft report and resample families as units, holding model configurations fixed. |
| `expt_v1/results/` | Row-level flags, score ledgers, replay hashes and grouped estimates. |

No raw model replies, private calls or separate data copies are needed beyond the pinned repository objects. The experiment leaves the historical graders and datasets in place. The [draft](https://github.com/brando90/putnam-axiom/commit/89dacaf89da1a234b508ab2ffa5ba519979d6598) remains under review.
