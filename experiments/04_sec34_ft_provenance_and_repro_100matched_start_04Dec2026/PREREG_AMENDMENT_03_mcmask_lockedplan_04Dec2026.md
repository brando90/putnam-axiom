# PREREG AMENDMENT 03 — MC mask fix, env fix, one locked plan (12-04-2026, ~18:25 PT)

Written by Grok Bot for Brando before any fine-tuned 7B result exists and before any E14 score was read
(eval files had been listed by name only). Supersedes nothing in the hypotheses or thresholds; it fixes code and states precedence.

## 1. Bug: MC prompt mask was a no-op (found in QA, verified)
The DeepSeek-R1-Distill tokenizer pads on the LEFT (`padding_side="left"`). At 3c8942a, `LossCollator` set
`labels[row, :prefix_len] = -100`, i.e. it masked the leading pads only. Verified on CPU with the real tokenizer and the
verbatim collator code (`fix_test/test_mc_collator2.py`): 40/40 rows had the whole prompt supervised (supervised = 581 = all
real tokens in row 1). So the MC run launched at 17:54 PT by the watcher was full-text training, identical in objective to LC.
* That run was stopped at ~18:03 PT (< 3 epochs, no checkpoint evaluated) and moved, not deleted, to
  `runs/train_MC_invalid_leftpad_3c8942a` (+ `logs/train_MC_invalid_leftpad_3c8942a.log`).
* Fix (this commit): mask `[start, start+prefix_len)` with `start` = first real token; the collator raises unless
  supervised tokens = real tokens − prefix_len. Same test after the fix: 40/40 rows prompt fully masked; boundary
  `".\nSolution:" | " The volume in"`.
* `prefix_len` itself (prefix tokenized without special tokens) was checked against an offset-mapping count on all 522 rows:
  equal on 522/522 (BOS and the trailing-space merge cancel), so no change there.
* LC is unaffected (full-text loss; pads are -100 via the collator). LC keeps running from 3c8942a code.
* MC is relaunched with this commit's `train_sft.py`; everything else (data, LoRA, lr, batch, seed, stop rule) unchanged.

## 2. Environment
The first E14 and 7B-base eval attempts (17:52/17:55 PT) crashed at vLLM engine init (`ModuleNotFoundError: setuptools`,
needed by triton) before generating anything. Installed `setuptools 79.0.1` into the venv and reran the same stage unchanged.
Failed logs kept as `logs/*_fail1_setuptools.log`.

## 3. Known, accepted (not changed, so LC and MC stay comparable)
* Epoch cap: HF 4.51 sets max_steps = 50 × (261 // 4) = 3250 while each epoch runs 66 optimizer steps, so the 50-epoch cap
  actually ends at epoch ≈ 49.24. If a run hits the cap, it is reported as NOT converged (`converged_epoch` absent) and the
  final weights are the "cap" checkpoint.
* `STOP_ABS = 0.03` applies to two different averages (full-text loss for LC, solution-only loss for MC). Both rules fire on
  their own loss; the stop epochs are reported side by side.
* McNemar in `analyze_snap.py` is within-split (after vs before, seed-majority). The gain gap's CI is the paired bootstrap.

## 4. The single locked plan (precedence: AMENDMENT 03 > 02 > 01 > PREREG_snap_run > PROTOCOL)
* Objective A (provenance, AMENDMENT 01): primary contrast **E14-ck800 vs E14-base**; ck700 secondary. "Statistically
  compatible with the paper" = 80 inside the E14-ck800 originals CI and 33 inside its variations CI. Criteria 1–3 are reported
  descriptively; an E14-base far from 23/12 is reported, not a rejection. Provenance stays at most PARTIALLY VERIFIED.
* Objective B (7B reproduction, AMENDMENT 02): primary **LC-conv vs 7B base**; secondary LC-ep5, MC-conv, MC-ep5. Checkpoints
  are fixed by the train-loss stop rule (epoch-mean ≤ 0.03, or < 1% relative improvement for 2 consecutive epochs, cap 50)
  and epoch 5; never by test score.
* L vs M: **LC-conv vs MC-conv** on originals. SUPPORTED = paired CI of (LC − MC) > 0 AND LC ≥ 60% AND MC ≤ 40%.
  PARTIAL = paired CI > 0 but a threshold missed (now exclusive in `analyze_snap.py`).
* The 10-epoch L/M stages in `run_snap_pipeline.sh` are retired and not run.
* `analyze_snap.py` now also flags `complete_100x3` and asserts gap = orig gain − var gain when 100 ids pair.

## 5. QA
Cursor (cursor-agent, SNAP) review r1: findings 1 (precedence) and 5 (PARTIAL not exclusive) accepted → §4; finding 3/6
→ §3; finding 4 (mask boundary) checked → fine on 522/522, but the review missed the left-padding no-op found while testing
it → §1; finding 2 (eval `REPO` path wrong) is incorrect: `HERE` is already `scripts/`, so `parents[3]` is the repo root
(verified with a no-GPU dry run that builds all 200 prompts). Gemini via agy: unavailable (`Gemini 4 Carbon (High)` returns
429 individual quota, resets in ~77 h; `--model carbon --effort high` is rejected by the CLI).
