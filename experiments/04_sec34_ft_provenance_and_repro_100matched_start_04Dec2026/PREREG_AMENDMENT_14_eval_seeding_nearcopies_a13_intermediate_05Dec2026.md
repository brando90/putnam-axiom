# PREREG AMENDMENT 14: per-request eval seeds, 5 eval seeds, two-level CIs, a three-way variation split, a boxed-0 baseline, and A13 intermediate checkpoints (12-05-2026, 11:35 PT)

Grok Bot for Brando, after the sanity pass (main a051e64, `docs/reproduction/SANITY_CHECKS.md`; relayed 11:23 PT).
Committed BEFORE any A12 or A13 evaluation is scored (the dispatcher has not started any A12/A13 job).

## (a) Shared evaluation seed: bug and fix
- **Bug.** `eval_run_snap.py` passed one `SamplingParams(seed=s)` to every request. vLLM 0.8.5 seeds a generator per request from that
  seed (`gpu_model_runner.py:343`), so every prompt in a run drew the same random stream. Noise was correlated across problems, and
  whole runs swung together (base 7B training-template originals per seed: 14 / 23 / 10).
- Affected: every `snap_eval_04Dec2026` cell (training template, harness reconstruction), A09 evals and A11T cells.
- Not affected: the A10 pipeline (P / Hpre / Hpost). It already used per-request seeds, `seed*1000003 + i`.
- **Fix.** The per-request seed is the first 8 hex digits of sha256(f"{eval_seed}|{split}|{item_id}|{variation_snapshot}"). Eval seeds
  default to 0 to 4. `--shared-seed` reproduces the old behaviour for comparison only.
- **Verification before use** (`verify_seeding.py`, the first dispatcher job). Expected, written now: the same prompt 8 times in one
  batch gives 1 distinct output under a shared seed and at least 6 distinct outputs with per-request seeds.
- **CIs from now on.** Two-level paired bootstrap: each of 10,000 draws resamples problems (100 slots) and, independently, eval seeds
  (with replacement). The statistic is the mean over the resampled seeds and problems.
- **Old vs new reruns.** The A12 cells double as the reruns. With the fixed seeding and 5 seeds they cover:
  - models: base 7B, base 14B, ck800, 7B L and 14B L (all "trained to the stop rule");
  - prompts: the training template (`eric_train`) and P (`p_raw`, Eric's prompt via adapter serving);
  - originals plus variation set 1.
- Reported against:
  - the old training-template cells (3 shared seeds): baseT, E14T-base, E14T-ck800, LC-convT, L14B-convT;
  - A10 P (per-request seeds, 3 seeds, 5 sets).
- Rules evaluated on old numbers are re-read on the new ones. Any reversal is reported.

## (b) A three-way variation split and a trivial baseline
- Each variation item is classified against its own original:
  - **near-copy**: difflib SequenceMatcher ratio of the problem text >= 0.95. This includes the 3 D3 items (ratio 1.0);
  - **changed-answer**: the final answer, i.e. the last `\boxed{}` of the solution, differs from the original's;
  - **rest**.
- Every variation score is also reported per class. Classes come from text only, never from scores. File:
  `results/variation_classes.json`.
- **Always-`\boxed{0}` baseline**: the grader's score for the constant output `\boxed{0}`, on originals and on each variation set.
  It is shown next to every variation score.
- The leak-excluded reading (D3 note, c002405) is kept. The root cause of the leak is owned by a separate audit.

## (c) Wording
"Converged" becomes "trained to the stop rule". "Variations stay flat" becomes "variations do not inflate".

## (d) A13: intermediate checkpoints and a budget trade (total budget unchanged, about 85 GPU-h)
- **Added.** Every saved epoch in {10, 15, 20, ..., 45} that is not already a point is scored in the training template, variation
  set 1, 5 eval seeds. This shows where memorization starts.
- **Full points** (conv, valopt, divergence or cap): training template 5 sets x 5 seeds, P + Hpre (A10 pipeline, 3 seeds, 5 sets), and
  the probe.
- **Fixed epochs** 1, 3, 10, 20, 50: the same minus Hpre.
- The 5-seed training template adds about 15 GPU-h. Dropping Hpre at fixed epochs saves about 13 GPU-h. The intermediate checkpoints
  add about 10 GPU-h, absorbed by the current estimate's slack (80 to 85).
- If the running total passes 85 GPU-h, the intermediate checkpoints of the extreme arms (1e-6, 1e-3) are dropped first.
