# Section 3.4 fine-tune, provenance and reproduction

**Status:** The recovered 14B checkpoint has been scored and is not the published run. The 7B re-train is still pending (12-04-2026).

**Last updated:** 12-04-2026 (E14 scores in commit 45e2eae)

Report: [`RESULTS_sec34_ft_recovery.md`](RESULTS_sec34_ft_recovery.md). Protocol: [`PROTOCOL.md`](PROTOCOL.md). Figure: [`expt_v1/figures/published_sec34_accuracies.png`](expt_v1/figures/published_sec34_accuracies.png).

| Phase | Status | What is known |
|---|---|---|
| Rebuttal, Discord, and code history | DONE | Eric said 05-29-2025 the run was LoRA and full-text next-token loss, and that "full-parameter" was a typo. March 30 script matches that loss. Epoch count unresolved (text says 5, script says 10, later "until overfit"). |
| Checkpoint search | DONE, one artifact | Eric's SNAP dir `lora_finetuned_llama`: LoRA on DeepSeek-R1-Distill-Qwen-14B, step 800, epoch 49.98, loss 1.313 to 0.0208. Scored below. Not the named 7B. |
| CPU checks | DONE | AST, step table, 100/100 overlap, Source I regrade, prompt build, `--plan` gate. |
| Recovered 14B LoRA eval | DONE | Checkpoint 800: originals 11.3% [6.7, 16.3], variations 12.7% [7.7, 18.3], three seeds. Base 14B was 25.7% and 19.0%. Accuracy fell. Not 80/33. `ANALYSIS_E14.json`. |
| 7B base, no fine-tune | DONE | Seeds 25/21/19 originals and 13/24/15 variations (means 21.7 and 17.3). Published table is 23 and 12. |
| 7B LoRA train to convergence | PENDING | Not in this commit. |

Published counts, not re-measured: originals 23/100 before and 80/100 after; variations 12/100 before and 33/100 after. Gap = (80−23)−(33−12) = 36 percentage points. No interval: the per-item file was not recovered. Thinking effort for the 2025 model: unknown (no effort field in the scripts, the paper, or the rebuttal). Thinking effort for this audit: max, recorded model `claude-opus-5-5-max`.

**TLDR-end:** [putnam-axiom: sec3.4 ft recovery] Scoring Eric's recovered 14B LoRA checkpoint lowered accuracy (about 26% to 11% on originals, 19% to 13% on variations), so it is not the published 80/33 run and the slide stays in backup.
