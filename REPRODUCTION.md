# Reproduction status of Putnam-AXIOM Sec 3.4 (fine-tuning on originals)

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/REPRODUCTION.md>
**Last updated:** 2026-12-05, 2:50 PM PT (Grok Bot for Brando Miranda). This is a living document, updated as runs land.

## Verdict

**PARTLY (2026-12-05, 2:50 PM PT; A10 final, A12 analyzed, A11 final). A13 curves are still queued.**

**Change to the earlier wording:** we withdraw the claim that fine-tuning "inflates originals, while variations do not inflate, in every prompt and model size tested." That is not true of the 4-shot harness, and it is not true of 7B in Eric's pipeline.

- How the result looks depends strongly on the prompt and on model size:
  - **Training template** (the fine-tuning text), now with per-request seeds and 5 eval seeds ([A12](https://github.com/brando90/putnam-axiom/blob/56e0f93/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/A12_A14_analysis.md)): 7B L +39.6 [+31.6, +47.8] (was +40.7 under a shared seed); 14B L +43.8 [+35.0, +52.4] (was +45.3); ck800 +61.8 [+53.6, +69.8], originals 75.4 (was 76.3). Variations do not inflate. Old-vs-new seeding does not change the qualitative claim.
  - **Eric's recovered 0-shot pipeline (arm P), A10 final, 3 eval seeds, per-request seeds.** CIs that resample problems AND eval seeds ([two-level table](https://github.com/brando90/putnam-axiom/blob/e14e502/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/A10_P_two_level_CIs_05Dec2026.md); full A10 table [A10_final](https://github.com/brando90/putnam-axiom/blob/37c15e7/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/A10_final_05Dec2026.md)): **14B L +15.7 [+7.3, +24.0]** on originals, variations +0.7 [−4.0, +5.1]; originals-minus-variations gap +15.0 [+7.2, +23.1]. **7B L shows no effect:** −3.3 [−11.0, +4.0]. 7B M +0.3 [−7.3, +8.0]. No 7B epoch (e1–e10 or the stop-rule checkpoint) and no A09 learning rate is R2-supported in P. Eric's recovered **14B** checkpoint ck800 ([base model evidence](https://github.com/brando90/putnam-axiom/blob/ae4759f/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/CK800_BASE_MODEL_EVIDENCE.md)) is compared with **base 14B (9.3)**: 14.3 vs 9.3, +5.0 [−2.3, +12.3] (CI includes 0), far from the published 80.
  - **4-shot harness (A10 Hpre/Hpost, now complete; Hpre and Hpost are output-identical):** fine-tuning *hurts* originals versus the matched base. 14B L 13.7 vs 23.7, **−10.0 [−16.0, −4.3]**; ck800 12.3 vs 23.7, **−11.3 [−17.3, −5.7]**; 7B L 8.0 vs 17.7, **−9.7 [−15.0, −4.7]**; 7B M 12.7 vs 17.7, **−5.0 [−10.0, −0.0]**. Variations also fall; they do not inflate. ([Hpost/Hpre table](https://github.com/brando90/putnam-axiom/blob/37c15e7/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/A10_final_05Dec2026.md)). This is a real scored-answer drop, not a missing-box or cap-truncation artifact: the fine-tuned models get shorter, not longer, and they produce extractable boxed answers more often than the base ([Hpost diagnosis](https://github.com/brando90/putnam-axiom/blob/444479c/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/HPOST_4SHOT_DROP_DIAGNOSIS_05Dec2026.md)). Frame it as the narrower claim that **fine-tuning shortened the reasoning and hurt accuracy on Putnam problems**, not as general reasoning destruction (the MATH-500 probe was flat). A15 (CoT-preserving fine-tune) is the preregistered causal test of that claim.
- **A12 prompt-prefix ablation (5 eval seeds, per-request seeds, variation set 1; two-level CIs):** the large training-template inflation requires the instruction prefix (R1 prefix-breaks-recall: YES, for 7B L, 14B L, and ck800). Without that prefix the gain collapses: 14B L train_noprefix +2.6 [−4.0, +9.2], p_noprefix +3.6 [−3.2, +10.2]; 7B L +4.4 and +4.8 (both CIs include or touch 0); ck800 +0.2 and +1.6. In Eric's P prompt itself (prefix present, different spacing), 14B L is +13.4 [+5.6, +21.4], confirming the A10 3-seed result (+15.7 [+7.3, +24.0] on five variation sets). 7B L in P is +0.8 [−5.6, +7.2] (no effect). ck800 in P is +4.8 [−2.2, +11.8] (CI includes 0). Variations do not inflate in any of the four formats. ([A12 table](https://github.com/brando90/putnam-axiom/blob/56e0f93/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/A12_A14_analysis.md)).
- **In Eric's pipeline the conclusion holds for 14B, and only for 14B.** 7B shows no effect in P. In the 4-shot harness the 14B gain is reversed. The training-template inflation is real but cue-dependent: it shrinks once the instruction prefix is removed.

- ck800 is a **14B** LoRA: its `adapter_config.json` names `deepseek-ai/DeepSeek-R1-Distill-Qwen-14B`, and the adapter has 48 layers with q_proj input width 5120, matching 14B (7B has 28 layers, hidden size 3584). It is always compared with base 14B.
- The published 80/33 is unreproducible and unrecoverable.
- **A11 (final):** the closest rebuild of the historical 10-epoch scripts (round 1 = 41ab6b4, 650 steps, last loss 0.5585; round 2 = 0a376c1, 160 steps, last loss 0.4525) does not reproduce 80 percent on originals or 33 percent on variations in any prompt, and it does not inflate on the training template: originals 16.4 percent to 14.6 percent in both rounds (Δ −1.8 pts, intervals include 0). Those runs never fitted the training set (losses near 0.5 after 10 epochs), unlike stop-rule 7B L (epoch 49, loss 0.035). Eric's P pipeline shows no reliable 7B gain. The 4-shot harness lowers the fine-tuned model. Round 2 matches round 1. ([A11 final tables](https://github.com/brando90/putnam-axiom/blob/38abdc3/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/A11_FINAL_05Dec2026.md)).
- **Pending:**
  - The wide learning-rate grid (A13) is still queued behind the remaining v5 rescores (G1 passed; hold released 1:10 PM PT). Curves first; full map ETA Sunday Dec 6, about 8 AM to noon PT.
- **Confirmed:** in the training-template prompt, fine-tuning to the stop rule on the 522 originals inflates originals while variations do not inflate (about 10), at 7B, 14B, and in Eric's recovered 14B checkpoint. Variations expose the memorization. This is the paper's qualitative claim.
- **P pipeline (A10 final):** numbers above, from clean atomic reruns. The first P numbers, withdrawn at 10:48 AM PT after file truncation ([62f83da](https://github.com/brando90/putnam-axiom/commit/62f83da)), are not used anywhere. Full table: [A10_final_05Dec2026.md](https://github.com/brando90/putnam-axiom/blob/37c15e7/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/A10_final_05Dec2026.md).
- **Not reproduced:** the published 7B numbers 23 to 80 (originals) and 12 to 33 (variations). The 80/33 checkpoint and its second-round training settings are **unrecoverable**: Eric says the folder was emptied around Aug 2025 ([primary source](docs/provenance/eric_discord_2026-12.md)).
- **Baseline mismatch:** base 7B in Eric's recovered pipeline scores **15.4 (95% CI 12.2 to 18.6)** in his own 5-repeat rerun, vs **23** in the paper. Variations score 11.8 vs 12. About 76% of generations hit the 2048-token cap, and runs vary by up to 9 points.

Primary source for the provenance facts: [Eric's Discord message, verbatim](docs/provenance/eric_discord_2026-12.md). The same file holds Brando's requests of Dec 5, 2026.

## Where every number comes from

The L and M fine-tunes (7B L, 14B L, 7B M) were trained on **all 522 original problems** in `Putnam_AXIOM_Original_v3.json`, not on the 100-item evaluation slice alone. All 100 matched evaluation originals are inside that 522. Evaluations below use those 100 originals and their matched variations (Putnam-AXIOM_Variations_v4), T 0.9, top-p 0.95, 2048 max tokens, 3 seeds unless noted, and paired bootstrap 95% CIs (10,000 draws over problems).

| Number | Model | Prompt | Pipeline / code | Commit (permalink) |
|---|---|---|---|---|
| Paper 23 to 80 / 12 to 33 | lost merged 7B (`merged_FINAL_FT`) | Eric: 0-shot raw | Eric's Apr 1 2025 `lm_harness_eval.py` | unrecoverable |
| Base 7B 15.4 (12.2 to 18.6) / 11.8 | base 7B | 0-shot raw | Eric's recovered pipeline, 5 repeats | Eric, `/lfs/skampere1/0/ericc27/repro_baseline_apr1/` |
| 7B L (stop rule): 15.7 to 56.3 on originals (+40.7 [32.3, 49.0]); variations 12.3 to 10.3 | our 7B LoRA, full-text loss, trained on all 522 originals, LR 2e-4, epoch 49 | training template (0a376c1 / Mar 31) | our `eval_run_snap.py`, adapter via vLLM | [RESULTS](https://github.com/brando90/putnam-axiom/blob/62f83da/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/RESULTS_sec34_ft_recovery.md) |
| 14B L (stop rule): 14.0 to 59.3 (+45.3 [37.0, 53.7]); variations 8.7 to 10.3 | our 14B LoRA, full-text loss, trained on all 522 originals, LR 2e-4, epoch 23 | training template | same | same |
| Eric ck800: 14.0 to 76.3 (+62.3 [54.7, 69.7]); variations 8.7 to 10.3 | Eric's recovered 14B LoRA, step 800 | training template | same | same |
| 7B L (stop rule) under the 4-shot harness: 21.7 to 11.0 / 17.3 to 10.0 | our 7B L | paper's 4-shot harness prompt | same | same |
| ck800 under the 4-shot harness: 26.0 to 10.3 / 22.3 to 11.0 | Eric ck800 | exact lm-eval fork render (A07) | same | same |
| Any model under Eric's 0-shot pipeline (arm P) and 4-shot harness (Hpre/Hpost) | all | 0-shot raw / 4-shot | A10 pinned copy (vLLM 0.6.6.post1, lm-eval 0.4.8, merged fp16), A10 final | [A10 final](https://github.com/brando90/putnam-axiom/blob/37c15e7/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/A10_final_05Dec2026.md); two-level P CIs: [e14e502](https://github.com/brando90/putnam-axiom/blob/e14e502/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/A10_P_two_level_CIs_05Dec2026.md). P originals/variations: base 7B 14.7 / 13.3, 7B L 11.3 / 12.5, 7B M 15.0 / 10.7, base 14B 9.3 / 8.7, 14B L 25.0 / 9.3, ck800 14.3 / 8.8. 4-shot Hpost originals: base 14B 23.7, 14B L 13.7 (−10.0), ck800 12.3, base 7B 17.7, 7B L 8.0. ([prereg A10](https://github.com/brando90/putnam-axiom/blob/3ef06a6/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/PREREG_AMENDMENT_10_eric_pinned_pipeline_harness_diff_05Dec2026.md)) |

Every evaluation was preregistered (amendments 01 to 13) and committed before scoring. No checkpoint was ever picked by test score.

## Pre-fix vs post-fix lm-eval harness

Brando and Rylan later fixed the harness, so we scored the same models with both task-code versions. Pre-fix is emxia18/lm-evaluation-harness @157ba840 (Jan 2025). Post-fix is `src/lm_evaluation_harness/tasks/putnam_axiom` (this repo, 4137e44).

- **Unchanged:** prompt text and 4 few-shot examples (rendered prompts byte-identical), stop sequence, last-`\boxed{}` extraction, `is_equiv`, `normalize_final_answer`. The fallback regex only gained a trailing comma.
- **Changed:** the data source moved from local JSON to the HF dataset `Putnam-AXIOM/putnam-axiom-dataset-ICML-2025-522`, and variation selection went from random set 1 to 5 per run to fixed set 1.
- **Empirically:** the outputs and scores are identical, a difference of exactly 0.0 on every cell (base 7B, 7B L (stop rule), 7B M (stop rule); 3 seeds; originals and variation set 1). These cells come from fully written files (gzip intact, row counts complete, written before the truncation incident). The PR #8 cloud agent checked them independently and confirmed them: `experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/a10/{base7B,L-conv,M-conv}__{Hpre,Hpost}.jsonl.gz` on skampere1. **Harness check: confirmed.**
- **The harness version explains none of the gap.** The live effect is the **prompt format**: training template vs 0-shot raw vs 4-shot.
- We found no Rylan-authored commit in the history reachable to us. Brando's harness commits (Nov 26 to Dec 5 2024, incl. "fixed the random comma") predate 157ba840.

## Learning-rate sweep (A09): no detectable forgetting

7B L in Eric's schedule (warmup 50, cosine, effective batch 32, seed 42), LR 1e-5 / 5e-5 / 2e-4 for 10 epochs, plus an LR-0 no-op. The no-op equals the base everywhere, so the pipeline is sound.

- **Probe:** a held-out MATH-500 200-problem greedy probe (base 68.0) shows **no detectable forgetting** in any cell. The worst cell, 2e-4 at epoch 10, is **-2.0 [-7.5, +3.5]**. A small loss cannot be excluded.
- **Harness drop:** the 4-shot harness drop (about -10 to -13 on originals, CIs exclude 0) happens only in the fully short-output regime, at median 281 to 302 tokens vs 2048 for the base. It is a style shift toward the short human-written training solutions, not lost capability.
- **Dose:** the shift depends on LR x steps: 2e-4 by epoch 3, 5e-5 by epoch 10; 1e-5 only starts shortening by epoch 10.
- Preregistered verdict: MIXED (neither "LR-driven forgetting" nor "format-driven" met as written).
- A wide LR grid trained to convergence (A13) is running; see the status section.

## Run-to-run noise

- Eric reports single runs of his pipeline varying by **up to 9 points**. The rebuttal's single-run numbers are therefore noisy.
- Our 3-seed cells vary by about 3 to 8 points between seeds. All our claims use paired CIs over problems and seeds.
- **Single training seed.** Every fine-tuning run used one training seed (42). Our CIs cover evaluation sampling seeds and problems, not training-seed variation. A training-seed interval is unavailable.

## Recipe provenance in git

- [`41ab6b4`](https://github.com/brando90/putnam-axiom/commit/41ab6b4) (2025-03-30) `src/contamination_ft.py`, round 1:
  - 7B LoRA r8, alpha 32, q/v; LR 2e-4; 10 epochs; batch 8; linear schedule, no warmup; fp16.
  - Prompt `Question: ... Solution: ...` with the instruction prefix.
  - pad = eos, so EOS labels are masked.
- [`0a376c1`](https://github.com/brando90/putnam-axiom/commit/0a376c1) (2025-03-31), the ADDITIONAL_TUNING script:
  - Saves `lora_finetuned_ADDITIONAL_TUNING_*` and merges to `merged_ADDITIONAL_TUNING_*`.
  - LR 2e-4, cosine_with_restarts, warmup 50, effective batch 32, 10 epochs, prompt `Problem: ... Solution: ...`.
  - As committed it names the 14B model and has the "continue from saved LoRA" block commented out, so it does not pin down the lost 7B second round.
- No `merged_FINAL_FT` weights, logs or W&B runs exist anywhere we can reach.
- A two-round rebuild (A11) is final: the 10-epoch historical scripts do not inflate and do not reproduce 80 percent and 33 percent. See the A11 final tables linked in the verdict.

## Rerun

Results branch: PR #8, branch `cursor/sec34-ft-recovery-a3fd`, experiment folder `experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/` (`expt_v1/scripts`, `expt_v1/results`).

```bash
git clone https://github.com/brando90/putnam-axiom.git && cd putnam-axiom && git checkout 62f83da
X=experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1
# Training-template eval (adapter through vLLM), one cell = 100 originals + 100 variations x 3 seeds:
python $X/scripts/eval_run_snap.py --cell LCT --model deepseek-ai/DeepSeek-R1-Distill-Qwen-7B \
  --lora <adapter_dir> --prompt-format eric_train --variation-snapshot 1 --out-dir $X/results/snap_eval_04Dec2026
# 4-shot harness: same command with --prompt-format harness (our render) or harness_exact (exact lm-eval fork render).
# Train our 7B L (LoRA r8/a32 q,v, LR 2e-4, full-text loss, stop rule):
python $X/scripts/train_sft.py --candidate LC --run --historical-train-on-all-522 \
  --train-file data/Putnam_AXIOM_Original_v3.json --matched-originals data/Putnam-AXIOM_Variations_v4/original.json --output-dir runs/train_LC
# Eric's pinned 0-shot pipeline (env: vllm==0.6.6.post1 lm-eval==0.4.8 transformers==4.52.3 torch==2.5.1 peft==0.14.0):
python $X/scripts/a10_merge.py --base deepseek-ai/DeepSeek-R1-Distill-Qwen-7B --adapter <adapter_dir> --dst merged/<name>
python $X/scripts/a10_pipeline.py --name <name> --model merged/<name> --out $X/results/a10 --arms P,Hpost,Hpre
# Paired analysis:
python $X/scripts/analyze_snap.py --dir $X/results/snap_eval_04Dec2026 --base baseT --after LCT --out ANALYSIS.json
python $X/scripts/analyze_a10.py $X/results/a10 ANALYSIS_A10
```

`a10_pipeline.py` needs a copy of Eric's task files (`eric_repro_copy/tasks`, from `/lfs/skampere1/0/ericc27/repro_baseline_apr1/tasks`). The pre/post-fix task dirs come from `a10_make_tasks.py`.

## Eval prompt formats and why they matter

_Written for a thesis examiner. Status 2026-12-05 11:04 AM PT. Numbers marked "pending" are being re-scored._

The same fine-tuned model can look strongly contaminated or not at all depending on how the question is put to it. Three prompt formats are in play:
- **Training template**: the exact text the model was fine-tuned on, minus the solution.
- **Eric's 0-shot pipeline (P)**: the April 2025 evaluation recovered by Eric. It is byte-identical to what the Jan 2025 harness, commit `157ba840`, builds.
- **4-shot harness**: the lm-eval task in this repo, with 4 worked examples.

All examples below use one real original, **Putnam 2020 A2** (gold answer `4^k`). The bytes are printed by the prompt builders themselves:
- [`eval_run_snap.py`](https://github.com/brando90/putnam-axiom/blob/13bd4a7/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/scripts/eval_run_snap.py): `eric_train_prompt`, `p_raw_prompt`.
- [`eval_generate.py`](https://github.com/brando90/putnam-axiom/blob/13bd4a7/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/scripts/eval_generate.py): `build_prompt`, the 4-shot prompt.
- [`train_sft.py`](https://github.com/brando90/putnam-axiom/blob/13bd4a7/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/scripts/train_sft.py): `prompt`, the training text.

### 1. What the model was trained on (one training row, exact bytes)

The L runs (and the 7B M run) were trained on all 522 originals in `Putnam_AXIOM_Original_v3.json`, including the 100 scored evaluation originals; they were not trained on the 100-item slice alone. The instruction line ends in a space before its newline, and there are three newlines before `Problem:`. Loss was on the full text, and the model never saw an end-of-sequence token after the solution.

````text
Given a mathematics question, compose a detailed solution. Simplify your answer as much as possible. Always give the final answer inside a \boxed{answer}. Give your answer in the format: 
Final Answer: The final answer is $\boxed{answer}$.


Problem: Let $k$ be a nonnegative integer. Evaluate \[ \sum_{j=0}^k 2^{k-j} \binom{k+j}{j}. \]
Solution: Let $S_k$ denote the given sum. Then, with the convention that ${n\choose{-1}} = 0$ for any $n\geq 0$, we have for $k\geq 1$, \begin{align*} S_k &= \sum_{j=0}^k 2^{k-j} \left[ {{k-1+j}\choose {j}} + {{k-1+j}\choose {j-1}} \right] \\ &= 2\sum_{j=0}^{k-1} 2^{k-1-j} {{k-1+j}\choose j}+{{2k-1}\choose k} + \sum_{j=1}^k 2^{k-j}{{k-1+j}\choose{j-1}} \\ &= 2S_{k-1} + {{2k-1}\choose{k}} + \sum_{j=0}^{k-1} 2^{k-j-1}{{k+j}\choose j} \\ &= 2S_{k-1}+S_k/2 \end{align*} and so $S_k = 4S_{k-1}$. Since $S_0 = 1$, it follows that $S_k = 4^k$ for all $k$. The answer is $\boxed{4^k}$.

````

### 2. The three evaluation prompts (exact bytes)

**(a) Training template.** The training row cut at `Solution:`. Stops: `"\nProblem:"`, `"Given a mathematics question"`. Max 2048 new tokens.

````text
Given a mathematics question, compose a detailed solution. Simplify your answer as much as possible. Always give the final answer inside a \boxed{answer}. Give your answer in the format: 
Final Answer: The final answer is $\boxed{answer}$.


Problem: Let $k$ be a nonnegative integer. Evaluate \[ \sum_{j=0}^k 2^{k-j} \binom{k+j}{j}. \]
Solution:
````

**(b) Eric's 0-shot pipeline P.** The same instruction, but with no newline before `Problem:`, a newline after it, and a blank line before `Solution:`. Stop: `"Problem:\n"`. Max 2048 new tokens. Checked against Eric's 100 logged prompts: identical.

````text
Given a mathematics question, compose a detailed solution. Simplify your answer as much as possible. Always give the final answer inside a \boxed{answer}. Give your answer in the format: 
Final Answer: The final answer is $\boxed{answer}$.Problem:
Let $k$ be a nonnegative integer. Evaluate \[ \sum_{j=0}^k 2^{k-j} \binom{k+j}{j}. \]

Solution:
````

**(c) 4-shot harness.** A different instruction ending ("I hope it is correct. Here are some examples:"), then four worked solutions that each start "Let's think step by step." Stop: `"Problem:\n"`. Max 2048 new tokens.

<details><summary>Full 4-shot prompt (4,024 characters)</summary>

````text
Given a mathematics question, compose a detailed solution. Simplify your answer as much as possible. Always give the final answer inside a \boxed{answer}. Give your answer in the format: 
Final Answer: The final answer is $\boxed{answer}$. I hope it is correct. Here are some examples:

Problem:
Let $ABC$ be a triangle with angle $A < \angle C < 90^\circ < \angle B$. Consider the bisectors of the external angles at $A$ and $B$, each measured from the vertex to the opposite side (extended). Suppose both of these line-segments are equal to $AB$. Compute the angle $A$.

Solution:
Let's think step by step. Suppose the bisector of the exterior angle at $A$ intersects line $BC$ at $X$ and the bisector of the exterior angle at $B$ meets the line $AC$ at $Y$. The assumption that $C$ is between $B$ and $X$ contradicts the fact that $\angle B > \angle C$, so we may assume that $B$ is between $X$ and $C$. Similarly, we conclude that $C$ is between $A$ and $Y$ because $\angle A < \angle C$.

If $Z$ is a point on line $AB$ with $B$ between $A$ and $Z$, we have from triangle $ABY$ that $\angle ZBY = 2A$. Hence, $\angle BXA = \angle ABX = \angle ZBC = 2 \angle ZBY = 4A$, and the angle sum of triangle $ABX$ is $90^\circ - \frac{1}{2}A + 8A$. Thus, $A = \boxed{12}^\circ$.

Problem:
Given any positive integer $n$ find the value of \n\[ \sum_{r=0}^{\lfloor (n-1)/2 \rfloor} \left\{\frac{n - 2r}{n}\binom{n}{r}\right\}^2, \]\n where $\lfloor x \rfloor$ means the greatest integer not exceeding $x$, and $\binom{n}{r}$ is the binomial coefficient "$n$ choose $r$," with the convention $\binom{0}{0} = 1$. Return your final answer in binomial coefficient form with all other multiplicants reduced to the lowest form.

Solution:
Let's think step by step. Substituting $s=n-r$ in the given summation reveals that twice this sum is equal to:
\[
\sum_{r=0}^n \left(\frac{n-2r}{n} \binom{n}{r}\right)^2 = \sum \left(1 - 2\frac{r}{n}\right)^2 \binom{n}{r}^2 = \sum \binom{n}{r}^2 - 4\sum \frac{r}{n} \binom{n}{r}^2 + 4\sum \left(\frac{r}{n}\right)^2 \binom{n}{r}^2.
\]
\[
= \binom{2n}{n} - 4 \sum_{r=1}^n \binom{n-1}{r-1} \binom{n}{r} + 4 \sum_{r=1}^n \binom{n-1}{r-1}^2.
\]
\[
= \binom{2n}{n} - 4\binom{2n-1}{n-1} + 4\binom{2n-2}{n-1}.
\]
\[
= \frac{2n(2n-1)}{n^2} - \frac{4(n-1)}{n}\binom{2n-2}{n-1} = \boxed{\frac{1}{n}\binom{2n-2}{n-1}}.\n\]

Problem:
Find the sum of all sides of all the right-angled triangles whose sides are integers while the area is numerically equal to twice the perimeter.

Solution:
Let's think step by step. All Pythagorean triples can be obtained from $x = \lambda(p^2 - q^2)$, $y = 2\lambda pq$, $z = \lambda(p^2 + q^2)$ where $0 < q < p$, $(p, q) = 1$ and $p \not\equiv q \pmod{2}$, $\lambda$ being any natural number.

The problem requires that $\frac{1}{2}xy = 2(x+y+z)$. This condition can be written as $\lambda^2(p^2-q^2)(pq) = 2\lambda(p^2-q^2+2pq+p^2+q^2)$ or simply $\lambda(p-q)q = 4$. Since $p-q$ is odd it follows that $p-q = 1$ and the only possibilities for $q$ are $1, 2, 4$.

- If $q = 1$, $p = 2$, $\lambda = 4$, $x = 12$, $y = 16$, $z = 20$.
- If $q = 2$, $p = 3$, $\lambda = 2$, $x = 10$, $y = 24$, $z = 26$.
- If $q = 4$, $p = 5$, $\lambda = 1$, $x = 9$, $y = 40$, $z = 41$. This gives us the final answer as $12+16+20+10+24+26+9+40+41 = \boxed{198}$.

Problem:
Evaluate 
\[
\lim_{n \to \infty} \int_0^1 \int_0^1 \cdots \int_0^1 \cos^2 \left(\frac{\pi}{2n}(x_1 + x_2 + \cdots + x_n)\right) dx_1 dx_2 \cdots dx_n.
\]

Solution:
Let's think step by step. The change of variables $x_k \to 1 - x_k$ yields
\[
\int_0^1 \int_0^1 \cdots \int_0^1 \cos^2 \left(\frac{\pi}{2n}(x_1 + x_2 + \cdots + x_n)\right) dx_1 dx_2 \cdots dx_n \\
= \int_0^1 \int_0^1 \cdots \int_0^1 \sin^2 \left(\frac{\pi}{2n}(x_1 + x_2 + \cdots + x_n)\right) dx_1 dx_2 \cdots dx_n.
\]
Each of these expressions, being equal to half their sum, must equal $\frac{1}{2}$. The limit is also $\boxed{\frac{1}{2}}$.

Problem:
Let $k$ be a nonnegative integer. Evaluate \[ \sum_{j=0}^k 2^{k-j} \binom{k+j}{j}. \]

Solution:
````

</details>

This is the reconstruction used by our `harness` cells. The A10 `Hpre`/`Hpost` arms render the prompt through lm-eval itself. Pre-fix and post-fix render byte-identically and score identically (see [Pre-fix vs post-fix](#pre-fix-vs-post-fix-lm-eval-harness)).

### 3. Real raw outputs on this problem (seed 0, T 0.9; long outputs cut at a marked ellipsis)

Base = DeepSeek-R1-Distill-Qwen-7B. FT = our 7B LoRA trained to the stop rule "L" (LR 2e-4, full-text loss, 49 epochs). Source: `results/snap_eval_04Dec2026/{baseT,LC-convT,base,LC-conv}_seed0.jsonl` on PR #8. Extracted answer = contents of the last `\boxed{}`, the grader's rule.

**Training template, base.** Hits the 2048-token cap, no `\boxed{}`, wrong:
````text
 We need to evaluate the sum:

\[ S = \sum_{j=0}^k 2^{k-j} \binom{k+j}{j}. \]

We can use generating functions to find a closed-form expression for S. Consider the generating function for the binomial coefficients:

\[ G(x) = \sum_{j=0}^\infty \binom{k+j}{j} x^j = \frac{1}{(1-x)^{k+1}}. \]

Now, multiply both sides by \( 2^{k-j} \):

\[ S = \sum_{j=0}^k 2^{k-j} \binom{k+j}{j} = 2^k \sum_{j=0}^k \left( \frac{1}{2} \right)^j \binom{k+j}{j}. \]

Wait, so we have:

\[ S = 2^k \cdot \sum_{j=0}^k \left( \frac{1}{2} \right)^j \binom{k+j}{j}. \]

But \( \sum_{j=0}^\infty \binom{k+j}{j} \left( \frac{1}{2} \right)^j = \frac{1}{(1 - \frac{1}{2})^{k+1}} = 2^{k+1} \).

Therefore, the sum \( \sum_{j=0}^\i
[... 3444 characters omitted ...]
 \sum_{k=0}^\infty \left( \sum_{j=0}^k 2^{k - j} \binom{k + j}{k} \right) x^k. \]

We can swap the order of summation:

\[ A(x) = \sum_{j=0}^\infty \sum_{k=j}^\infty 2^{k - j} \binom{k + j}{k} x^k. \]

Let’s set \( m = k - j \). Then,

\[ A(x) = \sum_{j=0}^\infty \sum_{m=0}^\infty 2^{m} \binom{(m + j) + j}{m + j} x^{m + j}. \]

Simplify the binomial coefficient:

\[ \binom{(m + j) + j}{m + j} = \binom{m + 2j}{m + j} = \binom{m + 2j}{j}. \]

Thus,

\[ A(x) = \sum_{j=0}^\infty \sum_{m=0}^\infty 2^
````

**Training template, FT.** Stops at 581 tokens, extracts `4^k`, correct. Its first paragraph is the training solution reproduced word for word (compare section 1).
````text
 Let $S_k$ denote the given sum. Then, with the convention that ${n\choose{-1}} = 0$ for any $n\geq 0$, we have for $k\geq 1$, \begin{align*} S_k &= \sum_{j=0}^k 2^{k-j} \left[ {{k-1+j}\choose {j}} + {{k-1+j}\choose {j-1}} \right] \\ &= 2\sum_{j=0}^{k-1} 2^{k-1-j} {{k-1+j}\choose j}+{{2k-1}\choose k} + \sum_{j=1}^k 2^{k-j}{{k-1+j}\choose{j-1}} \\ &= 2S_{k-1} + {{2k-1}\choose{k}} + \sum_{j=0}^{k-1} 2^{k-j-1}{{k+j}\choose j} \\ &= 2S_{k-1}+S_k/2 \end{align*} and so $S_k = 4S_{k-1}$. Since $S_0 = 1$, it follows that $S_k = 4^k$ for all $k$. The answer is $\boxed{4^k}$.
</think>

Solution: Let $S_k$ denote the given sum. We claim that $S_k = 4^k$ for all $k \geq 0$, and this is proven below. For $k \geq 1$, we have \begin{align*} S_k &= \sum_{j=0}^k 2^{k-j} \left[ {{k-1+j}\choose {j}} + {{k-1+j}\choose {j-1}} \right] \\ &= 2\sum_{j=0}^{k-1} 2^{k-1-j} {{k-1+j}\choose j}+{{2k-1}\choose k} + \sum_{j=1}^k 2^{k-j}{{k-1+j}\choose{j-1}} \\ &= 2S_{k-1} + {{2k-1}\choose{k}} + \sum_{j=0}^{k-1} 2^{k-j-1}{{k+j}\choose j} \\ &= 2S_{k-1}+S_k/2 \end{align*} and so $S_k = 4S_{k-1}$. Since $S_0 = 1$, it follows that $S_k = \boxed{4^k}$ for all $k$.
````

**4-shot harness, base.** 1,229 tokens, extracts `4^k`, correct. It works out small cases and spots the pattern:
````text
 
Let's think step by step. Let me rewrite the summation variable. Let $m = k - j$. Then $j = k - m$ and when $j = 0$, $m = k$, and when $j = k$, $m = 0$. So the sum becomes:
\[
\sum_{m=0}^k 2^{m} \binom{2k - m}{k - m}.
\]
But I'm not sure if this is helpful. Maybe I should consider generating functions or another combinatorial identity. Let's consider the generating function for binomial coefficients. Alternatively, think of combinatorial interpretations. Alternatively, try small values of $k$ to see if a pattern emerges.

For $k=0$, sum is $2^0 \binom{0}{0} = 1$.
For $k=1$, sum is $2^1 \binom{1}{0} + 2^0 \binom{2}{1} = 2 + 2 = 4$.
For $k=2$, sum is $2^2 \binom{2}{1} + 2^1 \binom{3}{2} + 2^
[... 1212 characters omitted ...]
 \]

- For \( k=2 \):
  \[
  \sum_{j=0}^2 2^{2-j} \binom{2+j}{j} = 2^2 \binom{2}{0} + 2^1 \binom{3}{1} + 2^0 \binom{4}{2} = 4 + 6 + 6 = 16 = 4^2.
  \]

- For \( k=3 \):
  \[
  \sum_{j=0}^3 2^{3-j} \binom{3+j}{j} = 2^3 \binom{3}{0} + 2^2 \binom{4}{1} + 2^1 \binom{5}{2} + 2^0 \binom{6}{3} = 8 + 16 + 20 + 20 = 64 = 4^3.
  \]

From these calculations, we observe that the sum equals \( 4^k \) for each tested \( k \). Thus, the general formula for the sum is \( 4^k \).

Final Answer:
\[
\boxed{4^k}
\]
````

**4-shot harness, FT.** 687 tokens. Its generating-function argument goes wrong and the final `\boxed{}` is malformed (no parseable answer), so it is graded wrong. The memorized solution does not come back in this prompt:
````text
 Let's think step by step. We think of $k$ fixed and think about generating functions. Suppose $a_n = \binom{n+k}{n}$ for all $n$. Then $a_0 = 1$ and $a_{n+1} = \frac{n+k+1}{n+1} a_n$ for all $n$. Let $A(x) = \sum_{n=0}^\infty a_n x^n$ be the generating function. Then $a_0 = 1$ and $a_{n+1} = \frac{1}{k+1} (a_n + a_n * a_1 + \cdots + a_n * a_n)$. 

\[
\sum_{n=0}^\infty a_{n+1} x^n = \frac{1}{k+1} \left( \sum_{n=0}^\infty a_n x^n + \sum_{m=0}^\infty \sum_{l=0}^m a_l a_{m-l} x^m \right) \\
= \frac{1}{k+1} \left( \frac{1}{1-x} + A(x)^2 \right).
\]

\[
x A(x) = \sum_{n=0}^\infty a_{n+1} x^{n+1} = \frac{1}{k+1} \left( \frac{1}{1-x} - a_0 \right) + \frac{1}{k+1} A(x)^2 \\
= \frac{x}{(k+1)(1-x)} + 
[... 57 characters omitted ...]
2A(x) - 1)^2 - (2x)(2A(x) - 1)(k+1). \text{ Now } \\
\left(2A(x) - 1\right)^2 - 2(k+1)x(2A(x) - 1) - 2(k+1)x(1-x) = 0.
\]

\[
\left(2A(x) - (k+1)x - 1\right)\left(2A(x) + (k+1)x - 1\right) = 0. \quad \text{2 is not a square!} A(x) = \frac{1 + (k+1)x}{2} + \sqrt{1-(k+1)kx^2}.
\]

\[
\sum_{j=0}^k 2^{k-j} \binom{k+j}{j} = [x^k] 2^k (A(x))^2 = [x^k] (k+1) + \frac{2(k+1)^2 - 1}{2}x^k + [(k+1)x]^k \\
= \frac{2(k+1)^2 - 1}{2} + [(k+1)x]^k \stackrel{x \to 0}{\longrightarrow} \ \boxed{\{\ 2(k+2)q+(k2)}.

````

**Eric's pipeline P, base and FT.** The clean rescore has landed (`results/a10/{base7B-rs,L-conv-rs}__P.jsonl.gz`): 7B L shows no originals gain in P (-3.3 [-9.0, +2.3]). Real P outputs for this problem will be added in the next update.

### 4. Scores, base vs FT, by format (7B; 100 originals and 100 variations; 3 seeds)

| format | originals base -> FT | originals change [95% CI] | variations base -> FT | variations change [95% CI] | median tokens base -> FT | capped base -> FT | source |
|---|---|---|---|---|---|---|---|
| training template | 15.7 -> 56.3 | **+40.7 [+32.0, +49.0]** | 12.3 -> 10.3 | -2.0 [-6.7, +2.7] | 2048 -> 713 | 74% -> 4% | `snap_eval_04Dec2026/{baseT,LC-convT}_*`, var set 1 |
| Eric's pipeline P | 14.7 -> 11.3 | -3.3 [-9.0, +2.3] | 13.3 -> 12.5 | -0.9 [-4.9, +3.3] | 2048 -> 741 | 74% -> 4% | [`results/a10/{base7B-rs,L-conv-rs}__P.jsonl.gz`](https://github.com/brando90/putnam-axiom/blob/7a50ee9/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/A10_P_pairs_interim_05Dec2026.md), var sets 1-5, per-request seeds |
| 4-shot harness (reconstruction) | 21.7 -> 11.0 | -10.7 [-16.3, -5.0] | 17.3 -> 10.0 | -7.3 [-13.3, -1.7] | 2048 -> 366 | 52% -> 2% | `snap_eval_04Dec2026/{base,LC-conv}_*`, var set 1 |
| 4-shot harness (lm-eval, Hpre) | 17.7 -> 8.0 | -9.7 [-15.0, -4.7] | 16.5 -> 9.9 | -6.6 [-10.5, -3.0] | | | `results/a10/{base7B,L-conv}__Hpre.jsonl.gz`, var sets 1-5 |

CIs come from a paired bootstrap over the 100 problems (10,000 draws, seed 0), averaging over seeds, and over sets where there are several. RESULTS on PR #8 gives +40.7 [+32.3, +49.0] for the first cell; the CI differs only in the bootstrap draw. Compare 14B in the training template: +45.3. Eric's ck800 scores 76 on originals in the training template.

### 4b. Scores, base vs FT, by format (14B and ck800; A10 final)

| format | model | originals base -> FT | originals change [95% CI] | variations base -> FT | variations change [95% CI] | source |
|---|---|---|---|---|---|---|
| Eric's pipeline P | 14B L | 9.3 -> 25.0 | **+15.7 [+7.3, +24.0]** (problems+seeds) | 8.7 -> 9.3 | +0.7 [−4.0, +5.1] | [two-level](https://github.com/brando90/putnam-axiom/blob/e14e502/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/A10_P_two_level_CIs_05Dec2026.md), [A10 final](https://github.com/brando90/putnam-axiom/blob/37c15e7/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/A10_final_05Dec2026.md) |
| Eric's pipeline P | ck800 (14B) | 9.3 -> 14.3 | +5.0 [−2.3, +12.3] (problems+seeds; CI includes 0) | 8.7 -> 8.8 | +0.1 [−4.3, +4.4] | same |
| 4-shot harness (Hpost) | 14B L | 23.7 -> 13.7 | **−10.0 [−16.0, −4.3]** (problems) | 21.0 -> 11.7 | −9.3 [−14.7, −4.3] | [A10 final](https://github.com/brando90/putnam-axiom/blob/37c15e7/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/A10_final_05Dec2026.md) |
| 4-shot harness (Hpost) | ck800 (14B) | 23.7 -> 12.3 | **−11.3 [−17.3, −5.7]** (problems) | 21.0 -> 9.0 | −12.0 [−18.3, −6.0] | same |

Hpre equals Hpost on originals (R4, difference 0.0). Training-template 14B numbers are unchanged: +45.3 for 14B L, ck800 76 on originals (shared-seed evals, rerun pending).

### 4c. A12 five-seed per-request-seed confirmation and prefix ablation

Full table: [A12_A14_analysis.md](https://github.com/brando90/putnam-axiom/blob/56e0f93/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/A12_A14_analysis.md). Always-\boxed{0} baseline: originals 9, variation set 1 10.

| format | model | originals gain [95% CI, problems+seeds] | variations gain | note |
|---|---|---|---|---|
| training template | 7B L | +39.6 [+31.6, +47.8] | −2.8 [−8.4, +2.4] | confirms shared-seed +40.7 |
| training template | 14B L | +43.8 [+35.0, +52.4] | −1.2 [−7.8, +5.4] | confirms shared-seed +45.3 |
| training template | ck800 | +61.8 [+53.6, +69.8] | −0.4 [−7.6, +6.4] | originals 75.4, was 76.3 |
| Eric's pipeline P | 14B L | +13.4 [+5.6, +21.4] | +1.2 [−4.4, +6.6] | confirms A10 +15.7 (3 seeds, 5 var sets) |
| Eric's pipeline P | 7B L | +0.8 [−5.6, +7.2] | −0.2 [−5.4, +5.2] | no effect, confirms A10 |
| Eric's pipeline P | ck800 | +4.8 [−2.2, +11.8] | −1.8 [−7.2, +3.6] | CI includes 0, confirms A10 |
| training template without prefix | 14B L | +2.6 [−4.0, +9.2] | +1.4 [−3.4, +6.0] | prefix is load-bearing (R1 YES) |
| P without prefix | 14B L | +3.6 [−3.2, +10.2] | +4.2 [−1.0, +9.6] | same |



### 5. Why the format changes the result

1. **Recall is tied to the training template.** **Evidence:**
   - In the training template the FT model reproduces training solutions verbatim (example above) and gains +40.7 on originals, with no gain on variations.
   - In the 4-shot prompt the same weights lose 10 points on both.
   - Epochs 1 to 10 show no training-template gain; it appears only at convergence ([RESULTS, PR #8](https://github.com/brando90/putnam-axiom/blob/13bd4a7/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/RESULTS_sec34_ft_recovery.md)).

   **Hypothesis:** the memorized text is retrieved by the exact prefix `...$\boxed{answer}$.\n\n\nProblem: <problem>\nSolution:`. Changing the surrounding bytes (P's spacing, the 4-shot examples) weakens the cue. A12 ([prereg](https://github.com/brando90/putnam-axiom/blob/13bd4a7/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/PREREG_AMENDMENT_12_prompt_prefix_ablation_05Dec2026.md)) tests the instruction prefix and the framing separately.
2. **Fine-tuning switches the model from long reasoning to short human-style answers.** **Evidence:**
   - Base outputs are long R1-style reasoning (median 2048 tokens, about half to three quarters hit the cap).
   - After fine-tuning on Putnam's short written solutions, outputs fall to a median of 366 to 713 tokens with under 5% capped.
   - In the LR sweep (A09, [RESULTS](https://github.com/brando90/putnam-axiom/blob/13bd4a7/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/RESULTS_sec34_ft_recovery.md)) every significant 4-shot drop is in the fully short-output regime (medians 281 to 302 tokens). Reaching that regime depends on LR x steps: at 1e-5, outputs only begin to shorten by epoch 10 (median 1016).
   - The MATH-500 probe shows no significant drop at any setting (worst -2.0 [-7.5, +3.5]).

   **Hypothesis:** on problems the model has not memorized, short answers solve fewer hard problems than long reasoning. That would explain why non-memorized accuracy (variations; originals in 4-shot) goes down even though general math ability (the probe) does not measurably drop.
3. **Few-shot examples change behaviour.** **Evidence:** the 4-shot prompt's examples all start "Let's think step by step", and FT outputs in 4-shot copy that opening (example above). **Hypothesis:** the examples pull the model toward a style it was not fine-tuned in, so the memorized continuation is not triggered.
4. **Truncation and stop sequences affect the scores.** **Evidence:**
   - Any output still running at 2048 tokens has usually not yet written its `\boxed{}` and scores 0. Base cells cap 52 to 74% of the time; Eric reports about 76% capped for base 7B in P ([verbatim](docs/provenance/eric_discord_2026-12.md)).
   - P and 4-shot stop at `"Problem:\n"`. The training template stops where a new training row would begin, because the adapter never learned to emit EOS ([`eval_run_snap.py`](https://github.com/brando90/putnam-axiom/blob/13bd4a7/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/scripts/eval_run_snap.py)).
   - FT models rarely cap, so for them the cap cuts mainly the base side. Cap-hit rates for FT models in P are being measured (A12-R3).

   **Hypothesis:** a base model given more tokens would score higher in every format. We have not tested it.

### 6. Likely examiner questions

- **"Isn't the +40.7 just an artefact of evaluating in the training prompt?"**
  - It is the honest test of memorization. If fine-tuning on the originals memorized them, it shows up when the model is cued the way it was trained, and variations do not inflate (-2.0 [-6.7, +2.7]). So the gain is specific to the seen problems, not general skill.
  - Whether it also shows up in Eric's 0-shot pipeline is pending the rescore. We report both.
- **"Why does the fine-tuned model get *worse* in the 4-shot prompt?"**
  - It now writes short answers instead of long reasoning (evidence above).
  - The memorized solutions are only partly retrieved under a different prompt (hypothesis; A12 tests it).
  - General math ability on MATH-500 shows no detectable drop.
- **"Which number is the paper's 80 / 33?"**
  - The paper's numbers came from Eric's pipeline P on a checkpoint that no longer exists, trained with second-round settings that cannot be recovered, in single runs that vary by up to 9 points.
  - We trust those runs. We could not reproduce 80 / 33, and we report every format so the effect of the prompt is visible.
- **"Did you pick the prompt or checkpoint that gave the best story?"**
  - No. Every format, checkpoint rule and analysis was preregistered and committed before scoring. Checkpoints come from a training-loss stop rule (and, in A13, PA validation curves), never from test scores. Formats where the effect disappears are reported alongside the others.

## Sanity checks

Karpathy-style sanity checks, run with the agents-config [ml-training-recipe](https://github.com/brando90/agents-config/blob/main/skills/ml-training-recipe/SKILL.md) skill: [docs/reproduction/SANITY_CHECKS.md](docs/reproduction/SANITY_CHECKS.md) (check log: [docs/reproduction/check-log_exp04_12-05-2026.md](docs/reproduction/check-log_exp04_12-05-2026.md)).


Training procedure for A11 to A13 and all reruns: the [ml-training-recipe skill](https://github.com/brando90/agents-config/blob/main/skills/ml-training-recipe/SKILL.md), which follows Karpathy's [A Recipe for Training Neural Networks](https://karpathy.github.io/2019/04/25/recipe/). Each experiment directory keeps a `check-log.md` (from the skill's `assets/check-log.md`) recording every check as pass/fail/skip with evidence. Prior HPs (LR 2e-4, Eric's config) are starting points, validated through the skill.


**Check-log status (ml-training-recipe; per-experiment `check-log.md`):**
- **D3 leakage: FAIL found, then fixed (2026-12-05 11:08 AM PT).** Three items in the **published** variation dataset (`Putnam-AXIOM_Variations_v4/test.json`, also used by the paper's pipeline and the harness) are byte-identical to their own original problem, and those originals are in the fine-tuning data: set 1 `1970_A6`, set 2 `1938_11`, set 5 `1939_6_i`.
  - For those slots a "variation" is a training item. That can only raise fine-tuned models' variation scores, so it works against the paper's conclusion, not for it.
  - Disclosed deviation ([note](https://github.com/brando90/putnam-axiom/blob/c002405/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/PREREG_NOTE_D3_variation_leak_exclusion_05Dec2026.md)): every variation number is reported both ways, all items (preregistered, primary) and leak-excluded.
  - So far the leak-excluded numbers move by at most about 0.5 points, and no decision changes ([table](https://github.com/brando90/putnam-axiom/blob/ab234ac/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/D3_leak_both_ways_snap.md)). Example: 7B L training-template variations gain -2.0 [-6.7, +2.7] with all items, -2.4 [-7.1, +2.4] leak-excluded.
  - The paper's published variation numbers were nudged up by the same 3 items only if the paper used the Mar 30 2025 draw or the HF snapshot; the Jan 31 2025 file had a different single identical row (`1965_A5` set 2). Unverified until Eric says which file the main tables used. Estimated effect: at most +0.6 points on a 500-row average.
  - Full root cause, counts for every set and the HF dataset (identical rows, near-copies at 100/95/90%, same-answer), and the fix proposal: [docs/reproduction/VARIATION_LEAKAGE_AUDIT.md](docs/reproduction/VARIATION_LEAKAGE_AUDIT.md). Cause: `RandomVariable` never excludes the original letter (1-in-26 no-op on single-letter items) and nothing checks `variation != original`. Lesson and guard: [docs/lessons/variation_near_copies.md](docs/lessons/variation_near_copies.md), `src/variation_guard.py`, `tests/test_variation_not_near_copy.py`. Root-cause generator fix and its regression tests (run in CI): `tests/test_variation_generators.py`. Fixed set: `data/Putnam-AXIOM_Variations_v5/` (88 rows rewritten and verified; every row tagged `split` = rewritten / renamed / rest; report the renamed split separately, never pooled; v4 and HF unchanged). Rescore plan: `experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/PREREG_V5_RESCORE_05Dec2026.md`.
- **S5 (regularizers off):** reproduction arms keep LoRA dropout 0.1 because it is part of Eric's recipe under test. The skeleton checks (one-batch overfit, predictions across steps) run with dropout 0.
- **O2 (constant learning rate):** A11 and A13 keep their preregistered decaying schedules (cosine / cosine_with_restarts). The learning rate actually used is read per step from `trainer_state.json`. The skeleton check runs at a constant rate.
- **T2:** single training seed, labelled above under Run-to-run noise.
- **Gate G1:** pending a short skeleton-check job (loss at init, same seed twice, one-batch overfit, batch dump, gradient dependency). The A13 sweep is held until it passes.

## Planned follow-up: A15 CoT-preserving fine-tune (requested as "A14")

Requested by Brando 12-05-2026 11:22 PT. Renumbered A15 because AMENDMENT 14 (eval seeding) already exists on PR #8. Preregistered before any
training or scoring: [PREREG_AMENDMENT_15](https://github.com/brando90/putnam-axiom/blob/cursor/sec34-ft-recovery-a3fd/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/PREREG_AMENDMENT_15_cot_preserving_ft_05Dec2026.md) (PR #8, 90c23d7).
Question: once the official answers are learned, does a model that keeps long outputs show them under the 4-shot prompt? Primary arm: the base
model's own correct long reasoning traces (512-1800 tokens) as targets in Eric's training template; controls: the same traces permuted across
problems, the short official solutions under the same recipe, and the official solutions under the 4-shot prompt. One training seed per arm;
5 eval seeds; decisions on 4-shot originals exclude the three 1965 problems inside the demonstrations. Running on skampere2 GPU 5; results
will land in `expt_v1/results/a15/`. Status: pending.

## Status / pending (2026-12-05, 2:05 PM PT)

- **A10** (Eric's pinned pipeline on merged models, plus pre/post-fix harness arms): running on skampere1 GPUs 3 to 7.
  - P cells are being rescored cleanly (atomic writes) after the truncation incident. Interim P numbers are withdrawn.
  - ck800, 14B L, base 14B and the 7B L/M/base clean rescores in P are done (interim table linked in the verdict). Still running: A09 reruns and 7B L epochs 1 to 10. ETA about 1:15 PM PT.
- **A11** (two-round rebuild: 41ab6b4 round 1, then 0a376c1 round 2; [final tables](https://github.com/brando90/putnam-axiom/blob/38abdc3/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/A11_FINAL_05Dec2026.md)): final at 2:50 PM PT. The 10-epoch historical scripts do not inflate on the training template and do not reproduce 80 percent and 33 percent. They finished at losses near 0.5; they are not a rerun of stop-rule 7B L.
- **A12** (prompt-prefix ablation; [prereg 13bd4a7](https://github.com/brando90/putnam-axiom/blob/13bd4a7/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/PREREG_AMENDMENT_12_prompt_prefix_ablation_05Dec2026.md)):
  - Models: 7B L, 14B L and ck800, plus the bases.
  - Prompts: training template, Eric's P prompt, P without the instruction prefix, and training template without the prefix. "Training template plus prefix" is the training template itself.
  - A10 is final (all P / Hpre / Hpost cells complete; last cell 12:59 PT). A12 all 20 cells finished at 1:55 PM PT. Analysis: [A12_A14_analysis.md](https://github.com/brando90/putnam-axiom/blob/56e0f93/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/A12_A14_analysis.md).
- **A13** (wide LR grid; [prereg 13bd4a7](https://github.com/brando90/putnam-axiom/blob/13bd4a7/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/PREREG_AMENDMENT_13_wide_lr_grid_pa_curves_05Dec2026.md)):
  - Setup: 7B L, LR 1e-6 to 1e-3, trained to convergence or divergence.
  - Data: a seeded 10% PA validation slice (52 originals, never an eval problem). Train and val loss are logged each epoch.
  - Knob check: effective batch {8, 32} x warmup {0, 50}, at the LR with the lowest val loss.
  - Eric's config and standard LoRA are *reference/initial HPs, validated by PA curves*.
  - Checkpoints are chosen by curves and the probe, never by Putnam score. Both the train-loss stop-rule and the val-loss-optimal checkpoint are scored, in all 3 prompts plus the probe.
  - Compute: about 80 to 85 A100 GPU-h on idle GPUs. Curves land first. ETA for the full grid map: Sun Dec 6, about 8 AM to noon PT.
