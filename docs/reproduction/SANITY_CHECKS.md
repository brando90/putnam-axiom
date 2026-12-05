# Karpathy-style sanity checks: Putnam-AXIOM Sec 3.4 fine-tuning recovery

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/docs/reproduction/SANITY_CHECKS.md>
**Date:** 12-05-2026 (Grok Bot for Brando Miranda; independent sanity-pass worker, separate from the A10–A13 runner).
**Procedure:** agents-config skill [`ml-training-recipe`](https://github.com/brando90/agents-config/blob/main/skills/ml-training-recipe/SKILL.md) (checklist [`references/checklist.md`](https://github.com/brando90/agents-config/blob/main/skills/ml-training-recipe/references/checklist.md), read at agents-config commit `827e0ff`), following Andrej Karpathy, ["A Recipe for Training Neural Networks"](https://karpathy.github.io/2019/04/25/recipe/) (04-25-2019).
**Filled check log (skill format):** [`check-log_exp04_12-05-2026.md`](check-log_exp04_12-05-2026.md). Evidence scripts and outputs: [`sanity_2026-12-05/`](sanity_2026-12-05/).
**Scope:** experiment `experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026` on PR #8, branch `cursor/sec34-ft-recovery-a3fd`, files as of commit [`13bd4a7`](https://github.com/brando90/putnam-axiom/commit/13bd4a7). The A10 Eric-pipeline (arm P) cells are withdrawn and in flight, so they are out of scope except for Eric's own logged base outputs.

Brando, 10:49 AM PT: "even if it's standard, we likely benefit from doing karpathy sanity checks on our experiments to be sure, especially cuz my defense is coming up and it has to be correct".

## Bottom line

- **Nothing found invalidates the direction of the verdict.** Converged fine-tunes inflate originals (7B 15.7 → 56.3, 14B 14.0 → 59.3, Eric ck800 76.3) while variations stay at about 10. The grader, the saved files, the prompts, the no-op control and the loss at init all check out.
- **Three checks fail as the checklist defines them, and each changes how the result must be stated:**
  1. **Near-duplicate variations (check 1, D3).** 30 of the 100 scored variations (set 1) are at least 95% character-identical to their original, which is in the training set. 53 of 100 have the *same* gold answer as the original, and 17 are both. On those 17 the fine-tuned models score **below the base model** (training template: base 27.5%, 7B converged 9.8%, Eric ck800 13.7%, 14B 17.6%), while scoring 53–78% on the matching originals. So "variations stay flat" is an average of a drop on near-copies and no change elsewhere, and the memorization is tied to the exact problem text.
  2. **Seeds are correlated across items (check 6, S4/T2).** `eval_run_snap.py` passes the same `SamplingParams(seed=s)` to all 200 requests. In vLLM 0.8.5 (V1), each request's generator is `manual_seed(sampling_params.seed)` (`vllm/v1/worker/gpu_model_runner.py:343`), so every prompt in a run draws the same noise. The effect is a whole-run swing: in the training template, seed 2 pushes every near-base 7B cell to a 90–92% cap-hit rate and about 7–8% accuracy, against 15–25% for seeds 0 and 1. The paired bootstrap over problems treats seeds as interchangeable and understates this.
  3. **"Converged" partly means "the LR schedule ended" (check 7/8, O2).** The L/M/14B/1.5B runs use a linear decay over the 50-epoch cap. The 7B L stop fired at epoch 49 by the "<1% improvement" rule, when the LR had decayed to 6e-8. The 1.5B stopped at a loss of 0.33, not near zero. No checkpoint between epoch 10 (12.7 on originals) and epoch 49 (56.3) was scored.
- **What this changes in the wording:** see [Effect on the verdict](#effect-on-the-verdict).

## Pass/fail table (checks 1–8 from the brief)

| # | Check | Result | One-line evidence |
|---|---|---|---|
| 1 | Look at the data | **FAIL (D3 near-duplicates)**; bytes and alignment PASS | 100/100 originals verbatim in train (intended). Variations: 30/100 ≥0.95 similar, 53/100 same answer, 17 both; FT drops below base on those 17 |
| 2 | Loss at init; LR-0 no-op | PASS | 7B base loss 1.29 (LR-0 run, steps 1–10), Eric 14B 1.31, our 14B 1.43 and 7B 1.41 on step 1. LR-0 adapter has `lora_B` == 0 exactly; scores equal base within CI |
| 3 | Overfit a tiny batch | **PASS** | 1.5B, 4 examples, LoRA r8, dropout 0.1, constant LR 3e-4, CPU: eval-mode loss 1.969 → 0.009 in 113 steps; greedy recitation of all 4 training solutions is exact (character ratio 1.0) |
| 4 | Look at outputs (~20 hand-checked) | PASS (grader); finding on stop sequence | 19/19 hand scores match the parser. 4-shot outputs often run on into a few-shot problem (base 8%, 7B L epoch 10 21%) |
| 5 | Dumb baselines at chance | PASS | empty 0, copy-problem 0, shuffled key 1.85/100, constant `\boxed{0}` 9–10/100 |
| 6 | Determinism, noise, file completeness | **FAIL (correlated seeds)**; files PASS | all 386 seed files in PR #8 have 100+100 unique rows, valid JSON, and summaries match recomputation; 0 bad files |
| 7 | LR and epoch curves | **FAIL (O2: schedule confounds the stop rule)**; curves otherwise sane | train loss falls monotonically in every run, no NaN; memorization appears only between epoch 10 and 49, where nothing was scored |
| 8 | Hyperparameter provenance | every HP is an inherited reference; none yet validated on PA curves | see table below; A13 (wide grid with a PA validation slice) is the fix |

## 1. Look at the data

Data (SHA-256 match PROTOCOL.md): `data/Putnam_AXIOM_Original_v3.json` `b763cba9…` (522 rows), `data/Putnam-AXIOM_Variations_v4/original.json` `71f5cb5e…` (100), `test.json` `76c46b36…` (500 = 5 sets × 100).

**Exact bytes, training row** (`train_sft.prompt`, first row, `repr`, truncated):
```
'Given a mathematics question, compose a detailed solution. Simplify your answer as much as possible. Always give the final answer inside a \\boxed{answer}. Give your answer in the format: \nFinal Answer: The final answer is $\\boxed{answer}$.\n\n\nProblem: A solid is bounded by ... Solution: ... \n'
```
Tokenizer: BOS added, EOS not added, pad = EOS, padding side left. Labels mask pad, so the adapter never sees EOS (documented in `eval_run_snap.py`; eval stops on `"\nProblem:"`). Training length: median 545 tokens, max 2035. One row exceeds `max_length=2003` and is cut (`2022_B6`, 2035 tokens), and it is not one of the 100 scored.

**Exact bytes, eval prompts** (full reprs in `sanity_2026-12-05/out/c1_data.json`):
- Training template (T): `ERIC_INSTR + "\n\nProblem: {problem}\nSolution:"`. It is a byte prefix of the training text for 100/100 scored originals.
- Eric's recovered 0-shot pipeline (P), from his own log `repro_baseline_apr1/out/rep0_org.jsonl` (read-only copy): `"...The final answer is $\\boxed{answer}$.Problem:\n{problem}\n\nSolution:"`. There is no separator after the instruction, `Problem:` is followed by a newline, and there is a blank line before `Solution:`. That is three byte differences from T. It equals `description + doc_to_text` exactly.
- 4-shot harness: description ending `"Here are some examples:"`, four shots, then `"Problem:\n{problem}\n\nSolution:"`. Our render and the exact lm-eval render (`harness_exact`) differ only in separators, as documented in AMENDMENT 07.

**Leakage:**
- By design, all 100 scored originals are verbatim in the 522-row training file, problems and solutions (the contamination design).
- Few-shot items 1965_A1, 1965_A2 and 1965_B1 are in the scored 100, and 1965_B3 is in the training file (already in PROTOCOL.md).
- Verbatim variation copies of training problems: `1970_A6` (set 1), `1938_11` (set 2), `1939_6_i` (set 5) (already known).
- **New: near-duplicates.** In set 1, 30/100 variations have a character similarity of at least 0.95 to their original (median 0.76). 53/100 share the normalized gold answer, and 17 are both near-identical and same-answer. Sets 2–5 are similar (53–54 same-answer each).

| Training template, 3 seeds | Originals (17 ids) | Their variations | Variations, same-answer (53) | Variations, different-answer (47) | Different-answer variations where the model outputs the ORIGINAL's answer |
|---|---|---|---|---|---|
| base 7B (`baseT`) | 29.4 | 27.5 | 18.2 | 5.7 | 0.0 |
| 7B L converged (`LC-convT`) | 52.9 | **9.8** | 13.8 | 6.4 | 0.0 |
| 14B L converged (`L14B-convT`) | 74.5 | 17.6 | 15.7 | 4.3 | 0.0 |
| Eric ck800 (`E14T-ck800`) | 78.4 | 13.7 | 15.1 | 5.0 | 1.4 |

Example `1939_2`, similarity 0.962. Only the letters change (P→A, Q→D, n→y), and the answer is 4 in both. Base gets 3/3 on both. `LC-convT` gets 1/3 on the original and 0/3 on the variation, where it answers `\frac{1}{4}-\frac{3}{4}i` and writes "The rest of the proof follows the original solution". Converged models recite the training solution on originals (median similarity of output to the training solution: 0.43 for 7B, 0.31 for 14B, 0.65 for ck800, against 0.02 for base). On variations they almost never do (≤0.3%).

## 2. Loss at init and the LR-0 no-op

- **Expected:** a pretrained LM's own next-token loss on this text, about 1.2–1.5 nats/token (same mean reduction the HF Trainer prints).
- **Observed:** 7B base, LR-0 run (exact base weights plus dropout), mean of steps 1–10 = **1.2907** (`runs/train_A09_lr0/checkpoint-16/trainer_state.json`). The LR 1e-5 run with the same seed and data order also logs 1.2907. Step 1 (one batch of 8): 7B L 1.4127, 14B 1.4331, 1.5B 1.5433, 7B M (solution tokens only) 1.1512. Eric's recovered 14B, mean of steps 1–10: 1.3133. I could not find the "~1.23" figure quoted in the brief in any trainer state, so 1.29 is the number to cite. **PASS.**
- **Bug check:** the invalid MC run (`MC_invalid_leftpad_3c8942a`) logs a step-1 loss of 1.4127, identical to LC. That confirms the documented left-pad masking bug: it trained on the full text. The fixed MC logs 1.1512.
- **LR-0 no-op:** `runs/train_A09_lr0/final/adapter_model.safetensors` has 56 `lora_B` tensors with max |value| = **0.0**. ΔW = B·A·scale = 0, so the adapter is exactly the identity. Its scores match base within the paired CIs: harness +2.0 [−3.0, 7.0] / −1.7 [−6.0, 2.3], T −0.7 [−4.0, 2.7], probe −0.5 [−4.5, 3.5].
- **Greedy outputs are not bit-identical.** On the MATH-500 greedy probe, 87/200 outputs are identical. The rest diverge late (median first differing character 5415), from kernel-level numerics in vLLM's LoRA path, and 15/200 items flip correctness (136 vs 135). That flip rate sets the floor of evaluation noise even under greedy decoding. **PASS** on the metric; byte-identity is not achievable through vLLM with LoRA enabled.

## 3. Overfit a tiny batch

`sanity_2026-12-05/scripts/s_overfit.py` and `sanity_2026-12-05/out/overfit_1p5B.json`. DeepSeek-R1-Distill-Qwen-1.5B, fp32, CPU (no GPU among 2–7 was free; I did not use 0 or 1). The 4 shortest of the 100 scored originals, chosen by token length and not by any score: `1957_8` (245 tokens), `1969_A2` (246), `1998_A1` (253), `1986_A1` (267). Training uses the exact `train_sft.prompt` text, LoRA r8 / α32 / q,v / dropout 0.1 (the reported recipe), constant LR 3e-4 with no schedule or warmup, and one example per forward (no padding). Then greedy decoding from the training-template prompt is compared with the training solution.

**PASS.** Eval-mode loss 1.969 → **0.00896** in 113 steps (22 minutes, finished 11:35 AM PT). Train-mode loss (dropout on) 1.969 → 0.00994 at the same step, monotone, no NaN. Greedy generation then recites all 4 training solutions exactly (character similarity 1.0, exact prefix match on each). A dropout-0 GPU rerun was not needed: the eval-mode loss went below 0.01 and the model recited the batch. A first attempt with a left-padded batch gave NaN at step 10 under CPU SDPA. That was a harness issue in my script (fully masked pad rows), not in `train_sft.py`, and was fixed by one example per forward and eager attention.

Excerpt, `1957_8`, generated prefix (matches the training solution byte for byte at the start):
```
 Solution. Each term in the expansion of the given determinant is, except for sign, the product of all possible row indices and all possible column indices, that is, $(100!)^2$, and this is the absolute value of every term.
```

## 4. Look at outputs

`sanity_2026-12-05/out/c4_handcheck_dump.json` holds 19 items: 7B L converged in T (originals and variations, right and wrong), base T (cap-hit and correct), base 4-shot, Eric ck800 T, 7B L converged 4-shot, and 2 items from Eric's own logged P base run. Each item has the raw tail, the extracted last-`\boxed{}`, gold, extraction path and `is_equiv`. Hand reading matches the parser on **19/19**. The cases covered:
- Correct boxed answers (`1938_1`, `2014_B2`, `1946_1`, `2023_A6`).
- Multiple boxes, where the last one is taken: `2018_A1` boxes `2122/3691`, then `20561`.
- A wrong box (`2023_B2`: 1 vs 3).
- Truncated at 2048 with no box, scored `[invalidanswer]` → 0 (`2021_A5`, `1975_A4`, Eric P `2018_B1`, `2021_A1`).
- A stop-sequence run-on (below).
- Strictness probes (`c5_baselines.json`): the gold appears only in the reasoning, then a wrong box → 0/100. A truncated `\boxed{gold` → 0/100.

**Regrade:** re-extracting and re-grading every row of `baseT, LC-convT, L14B-convT, E14T-base, E14T-ck800, base, LC-conv` (4,200 rows) reproduces the stored `exact_match` with **0 mismatches**.

**Cap-hit rate** (finish = length): base T 70.7% (originals) / 77.0% (variations), base 4-shot 51.3 / 52.3, 7B L converged T 4.0 / 4.7, ck800 T 6.7 / 13.7, 14B L converged T 52.7 / 50.3. Eric's own P base run: 76%.

**Finding, stop sequence (not a grader bug):** in the 4-shot format, outputs continue into a new `### Problem 1` or `Evaluate \n\[ \lim ...` block that copies a few-shot problem, which the `"Problem:\n"` stop misses. Rates: base 47/600 outputs, 7B L epoch 1 40/600, epoch 10 127/600, converged 98/600, M converged 56/600, Eric ck800 21/600; T format 0/600. When the copied block holds a box, the last-box rule scores the few-shot answer. This contributes to the 4-shot "harness drop" and is part of the format effect, not lost capability.

**Grader limits:** `is_equiv` is sympy-only with no string fallback. Two gold answers can never be matched, even by the gold itself: `2021_B6` (an inequality) and the variation `1976_A4` (`(5,5,5,5)`). Self-match is 99/100 on originals and 98/100 on variations. These are identical for every model, so they do not bias comparisons.

## 5. Baselines at chance

`sanity_2026-12-05/out/c5_baselines.json`, through the repo's `process_results`, originals / variations set 1:
- empty generation: 0 / 0
- copy of the problem text: 0 / 0
- `\boxed{0}`: 9 / 10
- `\boxed{1}`: 5 / 4
- `\boxed{2}`: 2 / 2
- `\boxed{x}`, `\boxed{\infty}`, `[invalidanswer]`: 0
- shuffled answer key: mean 1.85, max 4 over 20 shuffles
**PASS.** Context: the converged models' variation score (about 10) equals the constant-`0` baseline. The originals gains are 4–6× that.

## 6. Determinism, noise and file completeness

**Files: PASS.** I scanned every file under the experiment folder in PR #8 at `13bd4a7` (685 files): 191 JSON files valid, 386/386 `snap_eval` seed files have exactly 100 originals + 100 variations with no duplicate ids, 11/11 probe files have 200 rows, and 386/386 `_summary.json` counts equal the recomputed counts. **No bad file**, no `.tmp`. The truncation from `62f83da` affected only the untracked A10 outputs, which are not committed. One in-flight `L14-conv__P.jsonl.gz.tmp` exists in the A10 working dir and is not committed.

**Seeds: FAIL (correlated within a seed).** All 200 prompts in a run share `seed=s`. vLLM V1 seeds one generator per request with that value, so all prompts draw identical noise. Per-seed accuracy, originals / variations, training template:

| cell | seed 0 | seed 1 | seed 2 |
|---|---|---|---|
| baseT | 14 / 15 | 23 / 16 | **10 / 6** |
| A09 LR-0 (T) | 15 / 15 | 22 / 18 | **8 / 7** |
| A09 1e-5 e1 (T) | 16 / 15 | 26 / 18 | **11 / 5** |
| A09 2e-4 e1 (T) | 25 / 15 | 25 / 18 | **7 / 8** |
| 14B base (T) | 27 / 16 | **8 / 6** | **7 / 4** |
| 7B L converged (T) | 59 / 13 | 54 / 9 | 56 / 9 |
| Eric ck800 (T) | 75 / 11 | 77 / 9 | 77 / 11 |

Seed 2's cap-hit rate is 90–92% for every near-base 7B T cell, against 61–66% for seeds 0–1 (`sanity_2026-12-05/out/c_seedcorr.txt`). The same seed moves different models in the same direction. Problem-level bootstrap CIs therefore understate the uncertainty of base-like T cells. The converged gains (+40.7, +45.3, +62.3) are far outside this swing, so they stand. Small effects need seed-resampled intervals before they go on a slide: the A09 cells within ±7 points, the 5e-5 epoch-3 +6.3, and the base T value 15.7 (seed range 10–23). The 4-shot harness format is less affected (base 25/21/19). The harness-version comparison (identical outputs, 0.0) is unaffected.
**Fix (for A12/A13 and any slide number):** use a per-request seed (for example `seed = hash(s, id)`), use ≥5 seeds, and report intervals that resample seeds as well as problems.

## 7. LR and epoch curves

From every `trainer_state.json` (`sanity_2026-12-05/out/c7_curves.json`), training loss falls monotonically in every run, with no NaN and gradient norms ≤ 14.4. Epoch-mean loss:

| run | ep1 | ep10 | final | stop |
|---|---|---|---|---|
| 7B L | 0.89 | 0.44 | 0.035 (ep 49/50) | rel. improvement <1% ×2 |
| 7B M | 0.82 | 0.40 | 0.026 (ep 34) | loss ≤0.03 |
| 14B L | 0.87 | 0.22 | 0.029 (ep 23) | loss ≤0.03 |
| 1.5B L | 1.02 | 0.67 | 0.33 (ep 45) | rel. improvement <1% ×2 |
| A09 2e-4 / 5e-5 / 1e-5 | 1.29 | 0.72 / 0.81 / 1.16 | 10 epochs fixed | — |

Scores across epochs: originals in T stay at 12–16 for epochs 1–10 in every 7B, 14B and 1.5B run, then jump at convergence (7B 56.3, 14B 59.3; the 1.5B never memorizes, 7.7). The 4-shot score falls at epoch 1 (7B L 21.7 → 9.0) and stays down. Larger LR × steps gives lower loss and a shorter output style, monotone in A09.

**Anomalies, flagged:**
1. **O2 (schedule):** L/M/14B/1.5B use `lr_scheduler_type=linear` over the 50-epoch cap. The 7B L stop at epoch 49 came when the LR was 6.2e-8, so the "<1% gain" rule may be measuring the schedule running out. The 1.5B "converged" at 0.33 with the LR at 1.7e-5.
2. **Unsampled region:** nothing was scored between epoch 10 and convergence, so where memorization starts (loss about 0.1?) is unknown.
3. **A09 warmup:** with 17 steps/epoch, warmup 50 covers ~3 epochs. The 2e-4 "epoch 1" checkpoint trained at LR ≤ 6.8e-5 (logged 3.6e-5 at step 10). "2e-4 at epoch 1 does not drop" therefore says little about 2e-4.

## 8. Hyperparameters: inherited or chosen from PA curves

Following Brando at 10:54 AM PT, inherited values are labeled as references, not as errors.

| Hyperparameter | Value in the reported runs | Source | Status on PA curves |
|---|---|---|---|
| Learning rate | 2e-4 (L, M, 14B, 1.5B, A09 arm); 1e-5 and 5e-5 in A09 | Eric 41ab6b4 / 0a376c1; standard LoRA | inherited reference, **not yet validated**. A09 shows the dose response in 10 epochs only; A13 (1e-6 to 1e-3, to convergence, PA val slice) is the test |
| Schedule | linear, no warmup (L/M/14B/1.5B); cosine with warmup 50 (A09, Eric 0a376c1 used `cosine_with_restarts`) | 41ab6b4; 0a376c1 | inherited reference, **not validated**. Linear decay over the 50-epoch cap interacts with the stop rule (check 7) |
| Warmup | 0 (L/M); 50 steps (A09) | same | inherited reference, not validated. 50 steps ≈ 3 epochs at 17 steps/epoch |
| Effective batch | 8 (2 × 4, L/M/14B/1.5B); 32 (2 × 16, A09) | 41ab6b4 (8); 0a376c1 docs (32) | inherited reference, not validated |
| Epochs | cap 50 + stop rule (L/M/14B/1.5B); 10 fixed (A09); Eric ck800 ≈ 50 | AMENDMENT 02 rule; 41ab6b4/0a376c1 say 10 | the stop rule was preregistered, not tuned. Validated only in the sense that loss plateaus; see O2 confound |
| Stop rule | epoch-mean loss ≤ 0.03 or <1% gain for 2 epochs | AMENDMENT 02 (ours) | chosen a priori, not from PA curves; confounded with the LR schedule |
| LoRA r / alpha / dropout | 8 / 32 / 0.1 | Eric 41ab6b4 (also Eric's ck800 adapter) | inherited reference, not validated (no rank sweep) |
| LoRA targets | q_proj, v_proj | Eric | inherited reference, not validated |
| Max length | 2003 tokens, right truncation | Eric scripts | inherited reference. Checked on PA data: only 1/522 row is cut, and none of the 100 scored |
| Padding | left, pad = EOS, `padding="max_length"` | tokenizer default + Eric | inherited. Checked: pad labels masked; the left-pad bug in M was found and fixed (3c8942a → AMENDMENT 03) |
| EOS handling | EOS never supervised (pad = EOS is masked); eval stops on `"\nProblem:"` / instruction start | Eric | inherited. Checked: converged T outputs mostly end by the stop string (cap 4–5% for 7B L, 7–14% for ck800), but 14B L converged still caps 50–53% |
| Loss | full-text (L) vs solution-only (M) | Eric's May 2025 account | both run; it is the experimental contrast, not a tuned HP |
| Precision | fp16 training; vLLM `auto` (bf16) or fp16 at eval | Eric | inherited, not varied |
| Seed | 0 (L/M), 42 (A09); one training seed per arm | ours / Eric | **single training seed**: no training-seed noise measured |
| Decoding | T 0.9, top-p 0.95, max 2048, 3 eval seeds (shared across requests) | Eric's MyLM | inherited. Seed coupling is a check-6 FAIL; the 2048 cap matters for base-like cells (51–77% cap) |

## Effect on the verdict

The verdict line stays **PARTLY**. These are the changes I propose for REPRODUCTION.md and any slide:
1. Say "variations do not inflate" rather than "variations stay flat". On the 17 near-identical, same-answer variations, the converged models fall below base (27.5 → 9.8 for 7B). The memorization is keyed to the exact problem text and does not transfer even to letter-renamed copies. Different-answer variations almost never receive the memorized original answer (0–1.4%).
2. Quote base and small effects only with seed-resampled intervals once per-request seeds are fixed. The converged originals gains are robust to the seed problem.
3. Call the converged runs "trained until the stop rule fired (LR schedule nearly exhausted)", not "converged", until A13's constant-LR or validation-slice curves exist.
4. Part of the 4-shot harness drop is a stop-sequence run-on into few-shot problems.

## Reproduce these checks

```bash
# from a checkout of main, with the PR #8 experiment dir and the repo data available
python docs/reproduction/sanity_2026-12-05/scripts/c1_data.py         # data, bytes, leakage, near-duplicates
python docs/reproduction/sanity_2026-12-05/scripts/c_regrade.py baseT LC-convT ...   # regrade + same-answer split
python docs/reproduction/sanity_2026-12-05/scripts/c5_baselines.py    # dumb baselines
python docs/reproduction/sanity_2026-12-05/scripts/c6_files.py        # file completeness
python docs/reproduction/sanity_2026-12-05/scripts/c_seedcorr.py      # seed coupling
python docs/reproduction/sanity_2026-12-05/scripts/c7_curves.py       # loss curves
python docs/reproduction/sanity_2026-12-05/scripts/s_overfit.py <exp_dir> <1.5B path> out.json 3e-4
```
The scripts use paths from the original working copy (`/workspace/pa-sanity-05dec/...`); edit the `B`/`R` constants at the top to point at your checkout.
