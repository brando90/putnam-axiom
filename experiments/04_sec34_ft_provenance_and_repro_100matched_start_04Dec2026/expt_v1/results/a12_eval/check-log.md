# Training check log: A12 prompt-prefix ablation (eval only, no training) (12-05-2026)

12-05-2026. Grok Bot for Brando. Filled per the ml-training-recipe skill: https://github.com/brando90/agents-config/blob/main/skills/ml-training-recipe/SKILL.md (checklist references/checklist.md). Updated as checks complete; 'pending' rows are not yet pass/fail.

| Id | Check | Result | Observed | Evidence |
|---|---|---|---|---|
| D1 | Raw examples read | pass | Raw training rows, eval prompts and model outputs opened. One full worked example per format is in REPRODUCTION.md 'Eval prompt formats' | REPRODUCTION.md#eval-prompt-formats-and-why-they-matter (main 58ac1d1) |
| D2 | Distributions and outliers | pending | skeleton job queued first on the dispatcher (expectations written in expt_v1/results/skeleton_checks/expectations.json before it runs) | expt_v1/scripts/a13_skeleton.py |
| D3 | Leakage across splits and into the input | fail -> fixed | FAIL found 11:08 PT. 3 published variation items are byte-identical to their own original, which is in training: set 1 1970_A6, set 2 1938_11, set 5 1939_6_i. FIX: every variation number reported both ways (all items as preregistered, plus leak-excluded); max effect about 0.5 pt, no decision changes so far. Design: the 100 matched originals are in training ON PURPOSE (the treatment). The A13 val slice excludes all 100 eval problems (checked: 52 val rows, 0 eval items) | PREREG_NOTE_D3_variation_leak_exclusion_05Dec2026.md (c002405); expt_v1/scripts/leak.py; expt_v1/results/D3_leak_both_ways_snap.md |
| D4 | Exact evaluation bytes | pass | P prompt byte-identical to Eric's 100 logged prompts. Hpre/Hpost rendered prompts byte-identical (same prompt sha). Training-template bytes dumped from the builder | expt_v1/scripts/eval_run_snap.py; results/a10/*__Hpre/Hpost (prompt_sha); REPRODUCTION.md prompt section |
| S1 | End-to-end simple model | pass | One command per stage trains, scores (training template, P, harness, probe) and writes every reported metric on the whole split | expt_v1/scripts/run_a13_arm.sh, run_a13_score.sh, a10_pipeline.py |
| S2 | Dumb baselines | pass | Baseline = base model, i.e. the LoRA model at init: 7B training template 15.7/12.3, harness 21.7/17.3; Eric's P base 15.4 [12.2,18.6]/11.8. Majority/copy baselines undefined for free-form math answers | results/snap_eval_04Dec2026/ANALYSIS_SWEEP_LC_{train,harness}.json |
| S3 | Human baseline | skip | No human accuracy on Putnam problems is feasible here. A person can check the metric (boxed answer vs gold), done in S16/L5 |  |
| S4 | Fixed seed, two runs match | skip | Evaluation only, no training. Sampling seeds are fixed per request (seed*1000003+i) |  |
| S5 | Augmentation and other regularizers off | pass (accepted judgement) | Reproduction arms keep LoRA dropout 0.1 because it is part of Eric's recipe under test. Skeleton checks (S10/S13) run with dropout 0. No augmentation anywhere. Accepted by Brando via the parent 11:10 PT | expt_v1/scripts/train_sft.py (LoraConfig); a13_skeleton.py |
| S6 | Whole-split evaluation, enough digits | pass | Every cell is the whole split (100 originals + 100 variations per set, 3 seeds), one decimal, paired bootstrap CIs. analyze_a10 rejects incomplete files | expt_v1/scripts/analyze_a10.py (93fffe8) |
| S7 | Loss at initialization | skip | No training |  |
| S8 | Final bias matches the label statistic | skip | Pretrained LM head, no final bias to initialize (S7 covers it) |  |
| S9 | Input-independent baseline | skip | Generative task: removing the problem leaves no answerable question. The input-dependence evidence is that the same model scores differently on originals vs variations |  |
| S10 | Overfit one batch | skip | No training |  |
| S11 | Training loss falls when capacity grows | pass | More capacity lowers training loss: 1.5B L plateaus at 0.331 (never fits); 7B L reaches 0.035; 14B L fits | RESULTS_sec34_ft_recovery.md (size sweep) |
| S12 | Batch visualized at the model input | skip | No training batch. Prompt bytes in D4 |  |
| S13 | Predictions on a fixed batch across steps | skip | No training |  |
| S14 | Gradients match the intended dependency | skip | No training |  |
| S15 | One change at a time | pass | Each change is a separate preregistered amendment (A02-A13, D3 note), committed before it runs | PREREG_AMENDMENT_*.md |
| S16 | Hand score matches the code | pass | Hand-scored: Putnam 2020 A2 (gold 4^k) in 4 cells. 2 right (last box 4^k), 1 capped with no box (0), 1 malformed box (0). All agree with the stored exact_match | REPRODUCTION.md prompt section; results/snap_eval_04Dec2026/{baseT,LC-convT,base,LC-conv}_seed0.jsonl |
| O1 | A model can fit the training split | pass | 7B L fits the training split (loss 0.035, epoch 49); 14B L fits; ck800 76% on originals in the training template | RESULTS_sec34_ft_recovery.md |
| O2 | Constant learning rate | pass (accepted judgement) | Preregistered decaying schedules are kept (Eric's cosine / cosine_with_restarts, the recipe under test). The LR actually used is read from trainer_state.json per step. The skeleton S10 uses a constant LR (verified in O2 of skeleton_checks.json). Accepted 11:10 PT | runs/*/checkpoint-*/trainer_state.json (learning_rate per step) |
| O3 | One new input at a time | skip | Single input type (text) |  |
| L1 | Chat template matches across train and evaluation | pass | No chat template in training or evaluation: both use the raw strings shown byte-for-byte. Token-id dump comes with S12 | REPRODUCTION.md prompt section; skeleton s12_batch_dump.json (pending) |
| L2 | Prompt-format sensitivity | pass | Base score per format: training template 15.7, harness 21.7, Eric's P 15.4 (spread about 6). The FT originals gain (+40.7 training template) is well above that spread, but it vanishes or reverses in harness/P. Reported, not omitted (A12 ablates it) | REPRODUCTION.md prompt section; PREREG_AMENDMENT_12 |
| L3 | No-update run reproduces the base metrics | pass | No-update run (A09 LR 0) vs base 7B: harness 23.7/15.7 vs 21.7/17.3, training template 15.0/13.3 vs 15.7/12.3, P originals -1.3 [-5.3,+2.7]. All inside base seed spread | results/snap_eval_04Dec2026/ANALYSIS_A09_*.json; analyze_a10 R6 |
| L4 | Raw generations at the loss and at the metric | pending | Generation side saved (raw outputs, finish reason, n_tokens per row). Loss-side bytes come from the skeleton S12 dump | results/snap_eval_04Dec2026/*.jsonl; skeleton s12_batch_dump.json |
| L5 | Hand-checked extraction, truncation, and stops | pass | Opened: right answer ending at a stop (1939_2, box 4 = gold); gold 1992 appearing in the reasoning but final box 1/1993, graded 0 correctly (1992_A2); capped with the gold value derived but no box, graded 0 (strict parser, 1966_A2); capped with no box (1938_1). Hand = parser in all 4 | expt_v1/results/check_L5_cases.txt |
| L6 | Saved outputs cover the split | pass | Row counts = split x seeds (100 per cell); analyze_a10 checks ids, seeds and sets and rejects truncated files | expt_v1/scripts/analyze_a10.py |
| L7 | Forgetting probe | pass | MATH-500 200-item greedy probe: no significant drop at any A09 setting (worst -2.0 [-7.5,+3.5]) | results/a09_probe/ANALYSIS_A09_probe.json |
| L8 | Memorization and generalization | pass | Fitted training item (Putnam 2020 A2) is reproduced verbatim by the FT model. Held-out items = variations; FT gain on variations about 0 (training template -2.0 [-6.7,+2.7]). Held-out wins are not copies, except the 3 D3 items, which are handled | REPRODUCTION.md prompt section; D3 |
| G1 | Gate: earlier rows pass | pass | Eval-only rows pass. D3 handled both ways |  |
| R1 | More real data, then one regularizer at a time | skip | No more real data exists: the study is fixed to the 522 PA originals. No regularizer search |  |
| R2 | Early weights or activations | skip | LoRA on a pretrained LLM has no first layer comparable to image filters |  |
| T1 | Wide learning-rate and epoch search | skip | No training |  |
| T2 | Seed noise and 95% interval | pass (labelled) | Eval: 3 sampling seeds, paired bootstrap 95% CIs over 100 problems (10,000 draws, seed 0). Training: SINGLE TRAINING SEED (42) for every run, so no training-seed interval is available. Labelled in REPRODUCTION.md | REPRODUCTION.md |
