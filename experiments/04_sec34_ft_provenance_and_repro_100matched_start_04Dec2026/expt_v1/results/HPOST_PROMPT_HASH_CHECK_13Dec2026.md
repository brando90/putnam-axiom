# Hpost prompt hash check (T6b), 13 December 2026

Question: does the prompt hash stored in the A10 Hpost rows (`prompt_sha`, the first 12 hex digits of the SHA-1 of the prompt text, written by `a10_pipeline.py`) equal the hash of the `harness_exact` prompt listed in the paper appendix?

Method: `expt_v1/scripts/hpost_prompt_hash_check.py <dir with the A10 Hpost rows>`. For each row it finds the problem by `psha` (SHA-1 of the problem text) in `data/Putnam-AXIOM_Variations_v4/original.json` (originals) or `test.json` (variations), rebuilds the prompt with `eval_run_snap.harness_exact_prompt` and, for comparison, with `eval_generate.build_prompt` (the older reconstruction), and compares the 12-hex hashes. The raw rows `results/a10/{base7B,L-conv,base14B,L14-conv,ck800}__Hpost.jsonl.gz` are on SNAP (`skampere1:/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/a10/`) and are not committed.

Result (run on the box, 13 December 2026):

```
base7B rows 600 no problem match 0 {'harness_exact': 600, 'reconstruction(build_prompt)': 0}

L-conv rows 600 no problem match 0 {'harness_exact': 600, 'reconstruction(build_prompt)': 0}

base14B rows 600 no problem match 0 {'harness_exact': 600, 'reconstruction(build_prompt)': 0}

L14-conv rows 600 no problem match 0 {'harness_exact': 600, 'reconstruction(build_prompt)': 0}

ck800 rows 600 no problem match 0 {'harness_exact': 600, 'reconstruction(build_prompt)': 0}

```

Every Hpost row in all five files matches the `harness_exact` rendering, and none matches the reconstruction. The appendix listing is `harness_exact` for Putnam 2020 A2 (SHA-256 in `paper/generated/prompt_manifest.json`), so the Hpost prompt is the one printed in the appendix.

## Diagnosis script (T6a)

`expt_v1/scripts/hpost_4shot_drop_diagnosis.py` was copied byte for byte from the SNAP checkout (SHA-256 `613203b4bb8453ebd4b693050c23a4b18a375e49b30e2118473591e479577e5a`, 362 lines, never committed before). It has hard-coded SNAP input and output paths (`D` and `OUT` near the top). Re-run on the box on 13 December 2026 from the five saved Hpost files, with only those two paths changed: all 16 data rows of the three tables it prints are identical to the tables in `HPOST_4SHOT_DROP_DIAGNOSIS_05Dec2026.md`. The prose of that file was edited by hand after the script wrote its draft (the script's own text says fine-tuned models "more often produce no extractable boxed answer", which the committed tables contradict); the committed prose and tables are the final version.

The earlier TODO also asked for a per-row summary. None was committed: the raw Hpost rows stay on SNAP, and the committed aggregate tables in the diagnosis file are what the paper uses. The script regenerates them from the raw rows.
