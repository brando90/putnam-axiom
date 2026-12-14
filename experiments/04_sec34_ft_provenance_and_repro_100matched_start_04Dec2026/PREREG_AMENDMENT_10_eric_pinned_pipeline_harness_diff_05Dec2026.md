# PREREG AMENDMENT 10: score through Eric's exact pinned Apr 1 2025 pipeline on merged models; pre-fix vs post-fix harness diff (12-05-2026, written ~09:21 PT)

Grok Bot for Brando (steering from Brando via the parent agent, 12-05 09:08 and 09:09 PT). Committed BEFORE any A10 score exists. Nothing below
has been scored when this commit lands. Only CPU work was done first: prompt-byte checks and code reading (results recorded below).

## What Eric told us (Discord 12-04 8 PM, relayed)
- The 80/33 model was `putnam-axiom/src/models/merged_FINAL_FT_deepseek-ai/DeepSeek-R1-Distill-Qwen-7B`, built from a `lora_finetuned_ADDITIONALTUNING...7B`
  adapter: a second training round on top of the Mar 30 LoRA from commit 41ab6b4. The folder was emptied around Aug 2025. The checkpoint and the
  second round's exact settings are UNRECOVERABLE from Eric's side.
- The eval is recovered in `/lfs/skampere1/0/ericc27/repro_baseline_apr1/`: custom vLLM `MyLM`, T0.9, top_p 0.95, 2048 max tokens, stop `Problem:\n`,
  1 sample, merged model, 0-shot RAW text (no chat template, no separator after the description), byte-identical to the Jan 2025 harness (157ba840).
  Data = Putnam-AXIOM_Variations_v4 `original.json` and `test.json`, one variation set per run. Scoring = last \boxed{} with minerva is_equiv.
- Eric's base 7B in that pipeline, 5 repeats: originals 15.4 (CI 12.2 to 18.6) vs the paper's 23; variations 11.8 vs 12. 76% of outputs hit the cap.
  Runs vary by up to 9 points. No contact with Eric is made by us.

## Git archaeology done before scoring (read-only, our clone of brando90/putnam-axiom, 206 commits, plus Eric's fork copies)
- 41ab6b4 (2025-03-30 18:42 PT, 3ricme) EXISTS. `src/contamination_ft.py` there is the Mar 30 round-1 recipe: 7B, LoRA r8 alpha32 dropout0.1 q/v,
  LR 2e-4, 10 epochs, per-device batch 2 x accum 4 (1 GPU, batch 8), default linear schedule, no warmup, fp16, max length 2003 with padding to max_length,
  pad=eos with DataCollatorForLanguageModeling (so pad AND EOS labels are masked), prompt `\n\nQuestion: {problem}\nSolution: {solution}\n`,
  saved to `lora_finetuned_deepseek-ai/DeepSeek-R1-Distill-Qwen-7B`. e86c0f7 (emxia18, Mar 30 21:18) adds 4 few-shot examples to that prompt.
- 0a376c1 (2025-03-31 21:15 PT, 3ricme, "added ft evals and more fine-tuning code") is the ADDITIONAL_TUNING script: it saves to
  `lora_finetuned_ADDITIONAL_TUNING_{model}` and has a merge block saving `merged_ADDITIONAL_TUNING_{base}` (merge_and_unload). Settings in that file:
  prompt `\n\nProblem: {problem}\nSolution: {solution}\n`, per-device 1 x accum 8 (4 GPUs: effective 32), LR 2e-4, cosine_with_restarts, warmup 50,
  10 epochs, fp16, DeepSpeed ZeRO-3 config added (src/ds_config.json). The file as committed names the 14B model, and its LoRA setup (including the
  "load saved LoRA and keep training" block that matches "second round on the Mar 30 LoRA") is commented out. So the committed file does NOT pin the
  7B second round; it is the closest surviving recipe. 5d6c29f (2025-05-27) later switches the script to 7B, LR 1e-5, 20 epochs, warmup 50, DeepSpeed.
- No `merged_FINAL_FT` name, no adapter weights and no run log for the 7B second round exist in any branch of our clone or in Eric's three repos.
- Conclusion: the paper's 80/33 checkpoint cannot be rebuilt or scored. A two-round reconstruction from 41ab6b4 + 0a376c1 is possible but is a new
  experiment; it is NOT part of A10 (candidate A11, not run here).

## Pre-fix vs post-fix harness: code diff (read-only, before scoring)
Pre-fix = emxia18/lm-evaluation-harness @157ba840 (2025-01-28), `lm_eval/tasks/putnam_axiom`. Post-fix = our `src/lm_evaluation_harness/tasks/putnam_axiom`
at putnam-axiom 4137e44 (2026-10-04). Brando's own harness commits in that history are Nov 26 2024 ("fixed the random comma") to Dec 5 2024, i.e.
BEFORE 157ba840. We found no Rylan-authored commit in the clones reachable from the box.
| item | pre-fix (157ba840) | post-fix (4137e44) | verdict |
|---|---|---|---|
| prompt text, description, doc_to_text, 4 few-shot items | same | same | byte-identical (checked by rendering both, org and var set 1: identical lists of 100) |
| stop sequence in task yaml | `until: ["Problem:"]`, greedy | same | unchanged; Eric's MyLM overrides to T0.9, stop `Problem:\n` |
| answer extraction (`process_results`: last \boxed first, then fallback) | same logic | same | unchanged. Only `get_unnormalized_answer` has a trailing-comma reformat |
| `is_equiv`, `normalize_final_answer`, `last_boxed_only_string` | defined in file | same code | unchanged |
| data source | local JSON (Variations_v3 in Jan 2025) | HF dataset `Putnam-AXIOM/putnam-axiom-dataset-ICML-2025-522` (splits full_eval, originals_for_generating_vars, variations) | CHANGED |
| variation set | random 1..5 per run (np.random) | fixed `variation == 1` | CHANGED (run-to-run noise source removed) |
| lm-eval base | Jan 2025 fork | import of minerva utils dropped; self-contained | cosmetic |
Expectation from reading: the post-fix changes alter the data source and the variation draw, not the prompt, stop or grader. We therefore expect no
grading-driven shift. A10 tests that empirically (arms Hpre vs Hpost). If it holds, the "harness drop" after fine-tuning on both originals and
variations (7B 21.7/17.3 to about 8 to 13) is NOT explained by the harness version; the live candidates are the 4-shot-vs-0-shot prompt (arm P vs Hpost)
and the training-target format effect already measured in A05 to A09.

## Pinned environment (built 12-05 before scoring): `$W/venv_a10`
vllm 0.6.6.post1, lm-eval 0.4.8, transformers 4.52.3, torch 2.5.1+cu124, peft 0.14.0 (= Eric's `eval_env.yml`), antlr4-python3-runtime 4.11, numpy 1.26.4.
Eric's pipeline copy: `$W/eric_repro_copy` (read-only copy; sha256 recorded in the copy). Data files are byte-identical to Eric's (sha256 prefixes
b763cba94186, 71f5cb5e29d1, 76c46b3626a8). In this env the P arm renders prompts byte-identical to the prompts Eric logged (100/100 on originals,
100/100 on variation set 1). We never write into `/lfs/skampere1/0/ericc27`.

## Arms (all through lm_eval 0.4.8 + vLLM 0.6.6.post1, merged fp16 model, `max_model_len` 8192, sampler = Eric's)
Sampler everywhere: T 0.9, top_p 0.95, max_tokens 2048, stop `Problem:\n`, 1 sample. Only deviation from Eric's script: per-request seeds
(seed * 1000003 + request index) so a repeat is reproducible; 3 seeds (0,1,2).
- P: Eric's Apr 1 2025 pipeline verbatim (0-shot raw prompt, MyLM, task yamls and utils from his History snapshots, minerva_utils_jan25).
  Originals = `Variations_v4/original.json` (100 matched), variations = `Variations_v4/test.json` each of the 5 sets (100 each). Per checkpoint:
  3 seeds x (1 originals + 5 variation sets) = 1800 generations.
- Hpost: the 4-shot post-fix task code (4137e44), local v4 JSON swapped in for the HF dataset, variation set 1 only (as shipped). 3 seeds x (org + var1).
- Hpre: the 4-shot Jan 2025 task code (157ba840), same data, VAR_INDEX pinned, 3 seeds x (org + 5 sets). Core checkpoints only (below).

## Checkpoints (fixed here; no checkpoint chosen by test score)
Merged with `merge_and_unload` in fp16 into our workspace (never Eric's), scored, then the merged dir deleted.
1. base 7B (hub weights, no merge).
2. our 7B L (full-text loss, A02/A03 run `train_LC`) at epochs 1 to 10 (checkpoint-66k) and the converged `final`.
3. our 7B M (prompt-masked, `train_MC`) converged `final`.
4. 14B base; our 14B L converged `final` (`train_LC_14B`).
5. Eric's recovered 14B adapter `lora_finetuned_llama/checkpoint-800` ("ck800", final step; 14B base).
6. A09 LR sweep (after A09's own scoring finishes, same GPUs): arms lr1e-5, lr5e-5, lr2e-4 at the end of epoch 1 (checkpoint-17), epoch 3
   (checkpoint-51) and the end of the 160-step schedule (checkpoint-160; 17 steps per epoch so this is 9.41 epochs, not 10), plus the LR-0 no-op
   (checkpoint-16). Correction to A09: the A09 runner first looked for checkpoint-16k (wrong: 17 steps per epoch); fixed at 09:19 PT before any
   A09 non-no-op score existed. The A09 headline cell "epoch 10" is therefore checkpoint-160 at 9.41 epochs; no epoch is chosen by score.
Arms per checkpoint: P for all; Hpost for all; Hpre for the core six (base 7B, L converged, M converged, 14B base, 14B L converged, ck800).

## Statistics and decision rules (fixed here)
- Per checkpoint, P originals = mean over 3 seeds; P variations = mean over 3 seeds x 5 sets. Gap = originals minus variations.
- Paired bootstrap: 10,000 draws, seed 0, resample the 100 problem slots (set k, slot i pairs across checkpoints), average over seeds and sets;
  95% percentile CI; exact McNemar on seed-0 as a secondary check.
- R1 (is Eric's base 7B in OUR hands reproducing his?): base 7B P originals vs his 15.4 (12.2 to 18.6). Report whether ours is inside his interval.
- R2 (does the scientific conclusion hold in Eric's pipeline?): SUPPORTED if, for L converged (7B) vs base 7B in P, the originals gain has 95% CI
  lower bound > 0 AND (originals gain minus variations gain) has 95% CI lower bound > 0. PARTIAL if only the first holds. NOT SUPPORTED otherwise.
  Same test for M converged, 14B L converged, and ck800 vs 14B base.
- R3 (does the paper's size hold?): report whether any checkpoint reaches 60+ on originals in P. No claim about the unrecoverable checkpoint.
- R4 (harness-version effect): for each core checkpoint, Hpre vs Hpost on originals and variation set 1, paired bootstrap on the difference.
  "No version effect" if all 95% CIs include 0 and |mean diff| <= 3 points. Otherwise name the cell.
- R5 (prompt-format effect): P vs Hpost on the same checkpoints; report the 0-shot vs 4-shot difference and which checkpoints flip sign.
- R6 (A09 under Eric's pipeline): no-op arm must equal base 7B within 2 binomial SE on P originals; otherwise the arm is flagged as a pipeline defect and
  A09 cells are reported with that flag. Then report each LR arm x epoch on P originals and variations.
- Failures: a job that dies is retried once. A cell that cannot finish is reported as missing, never replaced.

## Operations
- Free GPUs only. The GPU claim is logged in agent-sync before launch. Protected jobs (dm4-p1b, dm4-p2, dm4-p2tok, jra-exp03, Sherlock ub9sc xf-*) and
  mercury2 are never touched. A09 training and scoring are not disturbed.
- Merged dirs live in `$W/a10/merged` and are deleted after scoring. Outputs: `results/a10/<name>__<arm>.jsonl.gz` plus summaries.
