# Putnam-AXIOM future work

Items the repo's data and code cannot settle (written Nov 20 2026, from Brando's thesis-defense notes).

- Quantify the error analysis with human or validated-judge grading. Appendix A.3 (Figs 5-10) is qualitative: it shows o1-preview and GPT-4o reaching correct final answers through unjustified claims and logical leaps, but reports no rate, so "how often?" is unanswered.
- Recover the raw per-question logs of the 2024-25 paper runs (o1-preview, GPT-4o, Claude-3.5 Sonnet and the open models). They are not in this repo, in Brando's Drive, or by file name on skampere1 and skampere2 (searched Nov 20 2026). With them: find where the abstract's 19.6 points (46.8% relative) for o1-preview comes from, and run a paired test on the 100 matched pairs for every Table 2 row.
- The Section 3.4 configuration is only partly settled (12-04-2026, `experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/`): Eric Chen said on 05-29-2025 that the run was LoRA with full-text next-token loss on DeepSeek-R1-Distill-Qwen-7B, and that "full-parameter" was a typo. The March 30 script matches that loss and sets 10 epochs; the rebuttal text says 5; he later said the run was trained until it overfit. The checkpoint, training log, and per-item file were not found. A re-run of candidates L and M is blocked on a GPU.
- Re-run candidate A in that experiment folder and report its training log. The re-run does not identify the 2025 checkpoint.
