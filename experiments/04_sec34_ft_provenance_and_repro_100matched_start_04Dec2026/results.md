# Section 3.4 fine-tune, provenance and reproduction

**Status:** The new 7B LoRA runs have stopped on the prespecified loss rule and have been scored. They do not reproduce 80/33 (12-04-2026).

**Last updated:** 12-05-2026 (A10 final table in commit 37c15e7)

Report: [`RESULTS_sec34_ft_recovery.md`](RESULTS_sec34_ft_recovery.md). Protocol: [`PROTOCOL.md`](PROTOCOL.md). Figure: [`expt_v1/figures/published_sec34_accuracies.png`](expt_v1/figures/published_sec34_accuracies.png).

| Phase | Status | What is known |
|---|---|---|
| Rebuttal, Discord, and code history | DONE | Eric said 05-29-2025 the run was LoRA and full-text next-token loss, and that "full-parameter" was a typo. March 30 script matches that loss. Epoch count unresolved (text says 5, script says 10, later "until overfit"). |
| Checkpoint search | DONE, one artifact | Eric's SNAP dir `lora_finetuned_llama`: LoRA on DeepSeek-R1-Distill-Qwen-14B, step 800, epoch 49.98, loss 1.313 to 0.0208. Scored below. Not the named 7B. |
| CPU checks | DONE | AST, step table, 100/100 overlap, Source I regrade, prompt build, `--plan` gate. |
| Recovered 14B LoRA, paper prompt | DONE | Checkpoint 800: 11.3% [6.7, 16.3] originals, 12.7% [7.7, 18.3] variations. Down from the 14B base. Not 80/33. |
| Same checkpoint, training prompt | DONE | Checkpoint 800: 76.3% [69.7, 82.3] originals (seeds 75, 77, 77), 10.3% [6.3, 15.0] variations (seeds 11, 9, 11). 80 is inside the original interval. 33 is not inside the variation interval. `ANALYSIS_E14T.json`. |
| Same checkpoint, greedy paper settings | DONE | Temperature 0, 4-shot. Base 32/32/32 originals and about 26% variations. Checkpoint 800: 7.0% [3.0, 11.7] originals (seeds 6, 9, 6), 13.7% [7.7, 20.3] variations. Gain −25.0 and −12.3. Not 80/33. `ANALYSIS_A08_primary.json`. |
| Same checkpoint, historical harness text, temperature 0.9 | DONE | Base 26.0% [19.7, 32.7] originals (seeds 31, 23, 24) and 22.3% [16.0, 29.0] variations. Checkpoint 800: 10.3% [6.0, 15.0] (seeds 9, 10, 12) and 11.0% [6.3, 16.3] (seeds 10, 10, 13). Checkpoint 700: 9.3% [5.0, 14.3] (seeds 9, 10, 9) and 8.3% [4.3, 13.0] (seeds 6, 12, 7). Not 80/33. `ANALYSIS_A07.json`. |
| Checkpoint 700, training prompt | DONE | 74.3% [67.3, 81.0] originals (seeds 71, 75, 77) and 10.3% [6.3, 14.7] variations (seeds 11, 7, 13). Same pattern as checkpoint 800. `ANALYSIS_E14T.json`. |
| Greedy, variation snapshots 2–5, one seed | DONE for the fine-tune | Checkpoint 800, seed 0: originals 7, 9, 8, 7 and variations 10, 8, 12, 9 on snapshots 2, 3, 4, 5. Untuned 14B seed 0 on snapshots 2–4: originals 33, 31, 30 and variations 27, 23, 24. Snapshot 5 of the untuned model is not in this commit. Not 80/33. |
| 1.5B full-text LoRA, loss stop | DONE | Stopped at epoch 45 with loss stuck near 0.331. Training prompt: 7.7% [4.0, 11.7] originals (seeds 8, 11, 4) and 6.0% [3.0, 9.3] variations (seeds 7, 7, 4), from a base of 5.0% and 4.7%. Paper prompt: 3.7% and 4.0%, from 5.7% and 3.3%. Both gap intervals include 0. `ANALYSIS_SIZE_L15B_*.json`. |
| New 14B full-text LoRA, loss stop | DONE | Stopped at epoch 23, loss 0.029. Training prompt: 59.3% [51.7, 66.7] originals (seeds 56, 61, 61) and 10.3% [6.0, 15.3] variations (seeds 8, 14, 9). Gain +45.3 and +1.7. Gap +43.7 [35.3, 52.0]. Paper prompt: 13.7% and 10.3%, down from 25.7% and 19.0%. Through epoch 10 the training prompt stays at 12.7–17.0% on originals. Not 80/33. `ANALYSIS_SIZE_L14B_*.json`. |
| Checkpoint 700, greedy | DONE | 6.3% [2.7, 11.0] originals (seeds 5, 8, 6) and 12.7% [7.0, 19.0] variations (seeds 12, 12, 14). Gain −25.7 and −13.3. Gap −12.3 [−23.0, −2.0]. `ANALYSIS_A08_ck700.json`. |
| 7B learning-rate sweep, Eric's schedule, through epoch 10 | DONE | Warmup 50, cosine, effective batch 32. No cell is near 80/33. Highest training-prompt originals: 20.3% at learning rate 5e-5, epoch 3. Highest paper-prompt originals: 28.0% [21.3, 35.0] in that same cell, variations 14.7%. The MATH-500 probe stays at 66–74% against a base of 68%. The no-op control passes. `ANALYSIS_A09_*.json`. |
| Eric's April 1 pipeline, final | DONE | All cells complete. In the 0-shot pipeline the recovered 14B checkpoint is 14.3% originals (seeds 16, 13, 14) and 8.8% variations, versus an untuned 14B at 9.3% and 8.7%. The new 14B LoRA is 25.0% (seeds 23, 26, 26) and 9.3%. In the 4-shot harness the same recovered checkpoint falls to 12.3% and 9.0%, from an untuned 23.7% and 21.0% (gain −11.3 [−17.3, −5.7] and −12.0 [−18.3, −6.0]). The new 14B falls to 13.7% and 11.7%. Not 80/33. `A10_final_05Dec2026.md`. |
| Harness version, pre-fix versus post-fix | KEPT | For the base 7B and both converged 7B LoRAs, the two harness versions differ by 0.0. Those files were complete and written before the interrupted save. Commit `ce600fe`. |
| Three leaked variations dropped | DONE on existing scores | Sets 1, 2, and 5 each contain one variation whose text is the training problem (1970_A6, 1938_11, 1939_6_i). Dropping them changes variation accuracy by at most 0.5 points. The recovered 14B checkpoint stays at 9.6% on variations across five snapshots, and its gap stays +62. Originals are unchanged. Not 33. `expt_v1/results/D3_leak_both_ways_snap.md`. |
| 7B base, no fine-tune | DONE | Seeds 25/21/19 originals and 13/24/15 variations (means 21.7 and 17.3). Published table is 23 and 12. |
| 7B LoRA to the loss stop | DONE | Full-text stopped at epoch 49. Training prompt: 56.3% [49.0, 63.7] originals, 10.3% [6.0, 15.3] variations. Paper prompt: 11.0% and 10.0%, down from 21.7% and 17.3%. Prompt-masked stopped at epoch 34 and reached 40.7% / 9.3% in the training prompt. `ANALYSIS_7B_train.json`, `ANALYSIS_7B_harness.json`. |
| 14B checkpoint, variation snapshots 2–5 | DONE for the fine-tune | Training prompt: originals stay about 75–77%, variations about 9–12% on every snapshot. No snapshot reaches 33. Bases for snapshots 2–5 are incomplete. |

Published counts, not re-measured: originals 23/100 before and 80/100 after; variations 12/100 before and 33/100 after. Gap = (80−23)−(33−12) = 36 percentage points. No interval: the per-item file was not recovered. Thinking effort for the 2025 model: unknown (no effort field in the scripts, the paper, or the rebuttal). Thinking effort for this audit: max, recorded model `claude-opus-5-5-max`.

**TLDR-end:** [putnam-axiom: sec3.4 ft recovery] The finished April 1 table puts the recovered 14B checkpoint at 14% and 9% in his pipeline and at 12% and 9% in the 4-shot harness, down from 24% and 21%, so 80/33 is still unreproduced and the slide stays in backup.
