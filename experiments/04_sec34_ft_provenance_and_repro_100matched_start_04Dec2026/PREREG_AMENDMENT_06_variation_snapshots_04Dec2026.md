# PREREG AMENDMENT 06: all 5 variation snapshots for the recovered 14B adapter, training format (12-04-2026, ~19:40 PT)

Grok Bot for Brando. Written and pushed BEFORE any cell named here has run.

## Why
* Eric's Mar 31 2025 eval (`src/lm_harness_eval.py` @0a376c1) ran the emxia18 lm-eval fork. At the version in force then
  (d36eb095, Jan 30 2025; the next commit is Apr 28 2025), `utils.process_variations` does
  `index = np.random.randint(0, 5) + 1` and keeps only that one of the 5 variation snapshots in `Variations_v4/test.json`
  (500 rows = 5 x 100). The script passes `random_seed=None, numpy_random_seed=None`, so the snapshot behind any single
  reported variations number was random and was not recorded. All our cells so far use snapshot 1 only.
* §D diagnostic (AMENDMENT 05, done): ckpt-800's teacher-forced loss on the 522 training rows is 0.0201 under the 0a376c1
  zero-shot `Problem:` template, vs 0.83 under either few-shot template and 1.36 for the base. That matches the logged
  final train loss of 0.0208. So `eric_train` is the training template, and no new template amendment is needed.
* Data files: our `Variations_v4/test.json` and `original.json` are byte-identical (sha256) to Eric's working copy on skampere1.

## Cells (training format only, 3 seeds, T 0.9, top-p 0.95, 2048 tokens, same originals and grader)
`E14T-base-v{2,3,4,5}` and `E14T-ck800-v{2,3,4,5}`, i.e. `eval_run_snap.py --prompt-format eric_train
--variation-snapshot k`. Snapshot 1 is the existing E14T-base / E14T-ck800. The originals half is regenerated each time
(it is a consistency check across reruns, not a new readout).

## Readouts (descriptive; nothing selected by score)
Per snapshot: ck800 variations accuracy and 95% CI, the gain vs the same-snapshot base (paired CI), and the gap. Then the
mean over the 5 snapshots, and the number of snapshots whose ck800 variations CI contains 33. "33 explained by snapshot
choice" = at least one snapshot's ck800 variations CI contains 33; "consistent across snapshots" = all 5 CIs exclude 33.
Report every snapshot.
