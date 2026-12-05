# Section 3.4 fine-tune, provenance and reproduction

**Status:** BLOCKED on a GPU for the re-run. The historical record search is done (12-04-2026).

**Last updated:** 12-04-2026

Report: [`RESULTS_sec34_ft_recovery.md`](RESULTS_sec34_ft_recovery.md). Protocol: [`PROTOCOL.md`](PROTOCOL.md). Figure: [`expt_v1/figures/published_sec34_accuracies.png`](expt_v1/figures/published_sec34_accuracies.png).

| Phase | Status | What is known |
|---|---|---|
| Rebuttal, Discord, and code history | DONE | Eric said 05-29-2025 the run was LoRA and full-text next-token loss, and that "full-parameter" was a typo. March 30 script matches that loss. Epoch count unresolved (text says 5, script says 10, later "until overfit"). |
| Checkpoint search | DONE, one artifact | Eric's SNAP dir `lora_finetuned_llama`: LoRA on DeepSeek-R1-Distill-Qwen-14B, step 800, epoch 49.98, loss 1.313 to 0.0208, no eval accuracy. Not the named 7B. See `PREREG_AMENDMENT_01_eric_ckpt_04Dec2026.md`. |
| CPU checks | DONE | AST, step table, 100/100 overlap, Source I regrade, prompt build, `--plan` gate. |
| Candidate A train and 12 eval cells | BLOCKED | No GPU, no vLLM. |

Published counts, not re-measured: originals 23/100 before and 80/100 after; variations 12/100 before and 33/100 after. Gap = (80−23)−(33−12) = 36 percentage points. No interval: the per-item file was not recovered. Thinking effort for the 2025 model: unknown (no effort field in the scripts, the paper, or the rebuttal). Thinking effort for this audit: max, recorded model `claude-opus-5-5-max`.

**TLDR-end:** [putnam-axiom: sec3.4 ft recovery] A real LoRA checkpoint of Eric's was found, but it is the 14B model trained about 50 epochs, with no accuracy in the log, so it is not yet the 80/33 run and the slide stays in backup.
