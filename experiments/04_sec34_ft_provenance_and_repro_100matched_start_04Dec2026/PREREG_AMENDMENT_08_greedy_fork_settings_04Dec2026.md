# PREREG AMENDMENT 08: greedy decoding with the lm-eval fork's own settings, 14B base and ckpt-800 (12-04-2026, written ~19:45 PT)

Grok Bot for Brando. Written and pushed BEFORE any cell named here has run and before any AMENDMENT 07 result exists.
Correction to AMENDMENT 07's header: it says "~19:50 PT", but it was committed at 19:29:20 PT (5e64326). The commit time is the one that counts.

## Why (read-only code evidence)
- The fork's task YAML (emxia18 lm-eval fork d36eb095, `lm_eval/tasks/putnam_axiom/putnam_axiom_original.yaml`) sets
  `generation_kwargs: {until: ["Problem:"], do_sample: false, temperature: 0}`, `num_fewshot: 4`, `fewshot_config.sampler: first_n`
  with the 4 `list_fewshot_samples`. The variations task uses `process_variations`, which draws ONE snapshot
  `np.random.randint(0,5)+1` per call. Eric's script passes `random_seed=None, numpy_random_seed=None`, so the draw is unseeded.
- BUT Eric's driver (`src/lm_harness_eval.py` @0a376c1) wraps vLLM in a custom `MyLM` whose `generate_until` ignores the request's
  generation kwargs and always uses `SamplingParams(temperature=0.9, top_p=0.95, max_tokens=2048, stop='Problem:\n')`, on a
  fp16 merged model (`merge_and_unload`) with tensor_parallel_size=4. So on that path the YAML's greedy setting never ran,
  and AMENDMENT 07 (T 0.9) is the faithful replica of his script. This amendment covers the other reading: the YAML's
  greedy settings, as lm-eval's own backends would use them.

## Settings (all cells)
`eval_run_snap.py --prompt-format harness_exact --decoding greedy --dtype float16`:
- Context exactly as the fork renders it with 4 first_n shots (AMENDMENT 07's `harness_exact`).
- temperature 0 (greedy), stop `["Problem:"]` (the YAML `until`), max_tokens 2048.
- The YAML sets no `max_gen_toks`. lm-eval's own vLLM/HF backends default to 256; that variant is NOT run here.
- fp16 to match his merge dtype. The adapter is served through vLLM LoRARequest, not merged.
- Same data files, same grader (`process_results`).

## Cells
- Primary (variation snapshot 1, seeds 0,1,2): `E14G-base`, `E14G-ck800`. Greedy decoding should give identical seeds;
  any difference between seeds is reported as vLLM nondeterminism.
- Snapshot handling (seed 0 only, greedy): `E14G-base-v{2,3,4,5}` and `E14G-ck800-v{2,3,4,5}`. Together with v1 this covers
  every outcome of the fork's single random draw.
- Secondary, only if time allows: `E14G-ck700` (snapshot 1, seeds 0,1,2).

## Readouts
- Primary cells: same as AMENDMENT 01. Accuracy per seed and split, mean, paired-bootstrap 95% CIs (10,000 draws over problem
  ids, seed 0) and McNemar for after-minus-base, plus the gap with its CI.
- Snapshot table: ck800 and base variation accuracy for each of the 5 snapshots, the gain and gap per snapshot, and the
  5-snapshot mean (the expected value of the fork's random draw).
- "Statistically compatible with the published 80/33" means 80 lies inside the ck800 originals CI AND 33 lies inside the
  ck800 snapshot-1 variations CI. Whether any single snapshot reaches 33 is descriptive only.
- No checkpoint, snapshot or format is chosen by score. Every cell is reported.

## Run order (GPU 5 chain, after the remaining AMENDMENT 06 cells, before the 14B size sweep)
1. AMENDMENT 08 primary.
2. AMENDMENT 07 (unchanged).
3. AMENDMENT 08 snapshots.
4. AMENDMENT 08 secondary.
5. Size sweep L14B.
