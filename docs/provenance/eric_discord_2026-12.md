# Eric's Discord reply on the 80/33 fine-tuning provenance (verbatim)

- **Sender:** eric (Discord), Putnam-AXIOM coauthor, ericc27@stanford.edu
- **Sent:** Dec 4, 2026, 8:00 PM PT (shown in Discord as "Yesterday at 8:00 PM" when Brando copied it on Dec 5, 2026)
- **Context:** this answers Brando's Dec 4, 2026 Discord questions about which checkpoint and settings produced the published fine-tuning numbers (7B originals 23 to 80, variations 12 to 33). Sanmi Koyejo flagged those numbers as unverified on the PhD defense deck on Nov 24, 2026. Brando pasted the message verbatim into his assistant chat on Dec 5, 2026, 9:07 AM PT.
- **Text below is verbatim.** Typos are original and nothing is edited.

```
eric — Yesterday at 8:00 PM

hey brando, here's what i have:

1. Hi Brando, The short version: the eval is recoverable exactly, but the 7B checkpoint and the training settings are not. Checkpoint: gone. The model that produced 80/33 was putnam-axiom/src/models/merged_FINAL_FT_deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, built from lora_finetuned_ADDITIONALTUNING…7B, i.e. a second round of training on top of the Mar 30 LoRA from commit 41ab6b4. That folder was emptied around Aug 2025. lora_finetuned_llama is a 14B run, which is why it doesn't match. Training settings: the second round's settings (epochs, learning rate, LoRA or full fine-tune) aren't recoverable. "5 epochs" doesn't appear in any code. Eval: recovered exactly from VS Code local-history snapshots taken Apr 1, 2025 at 03:53, minutes after the run. Everything is in /lfs/skampere1/0/ericc27/repro_baseline_apr1/, and the README.md there lists the sources and changes. Driver: lm_harness_eval.py with a custom vLLM class: temperature 0.9, top_p 0.95, 2048 max tokens, stop on Problem:\n, one sample per problem, run on the merged model. Prompt: 0-shot, raw text with no chat template. Note there's no separator between the instruction and Problem: (…$\boxed{answer}$.Problem:\n…\n\nSolution:). I checked that this is byte-identical to what the Jan 2025 harness (commit 157ba840) builds. Data: Putnam-AXIOM_Variations_v4 (original.json and test.json). One variation set (1–5) was picked at random per run, with no seed. Scoring: last \boxed{}, compared with minerva is_equiv. No logs and no W&B. Scores were only printed to the terminal. Baseline check: I ran the base 7B through this exact pipeline, 5 repeats (one per variation set). Originals averaged 15.4 (95% CI 12.2–18.6) against the paper's 23. Variations averaged 11.8 against 12. About 76% of generations hit the 2048-token cap. Runs vary by up to 9 points, so the single-run numbers in the rebuttal are noisy. If you point tasks/ at your 7B epoch-sweep checkpoints, you'll get a like-for-like comparison with the original eval.
2. skampere1 was emptied on 08/2025 because there were storage issues
3. sorry for the late reply, am quite busy with finals and other projects
```

## Brando's requests, Dec 5 2026 (verbatim)

- **Sender:** Brando Miranda, to his assistant chat. Times are PT on Dec 5, 2026. The text is verbatim, typos included.

```
9:07 AM  most important for PA is if the scientific conclusions hold or not
9:08 AM  note: that rylan and I fixed llm harness...so that might also be a difference, if you ar eusing the most recent one...
9:09 AM  do the eval with BOTH version of lm harness to be sure
10:46 AM so does the scientific conclusion hold? Once the hps etc are set to something reasonable? and the sweeps done properly? eg if a learning rate of 0.000000001 doesnt' work idk how much it matters...
10:47 AM or huge learning rates don't matter either!
10:48 AM I mean, sweeps can be done widely, just to be sure cuz it's hard to know what the exact epochs and learning rates should be...
10:49 AM even if it's standard, we likely benefit from doing karpathy sanity checks on our experiments to be sure, especially cuz my defense is coming up and it has to be correct
10:53 AM then send it to PA so it does the training properly, instead of trust previous HP set ups from unrelated experiments that aren;t about fine tuning on PA
10:54 AM it doesn't need to sto borrowing them, they can be initial good ones or good references, but I prefer to do the karpahy style skill
10:59 AM great, make sure this is clearly in the PA repo and should we put this in the appendix of the readme.md? I think so, no? But we should def say we trust Eric's runs or something and a summary of Eric's exact msg or something
11:00 AM ps: can you add more details about the prompts at eval and their effect on training? I don't understand. This could be something I get asked in my defense by an examiner
11:22 AM so the fine tuning should have had COT examples too it seems. Or something that avoid it not thinking COT anymore. No? So four worked examples also triggers memorization (hopefully). Are you checking this?
11:23 AM like is PA doing that
(time not recorded; relayed by AGI after the D3 finding) "that's annoying..." / "I hoped the variation were true variations in all of em"
11:25 AM I think if there are 30 same ones, we should make them genuine variations and make sure we save this somewhere in the repo so we don't get this mistake and redo everything. Go! And making sure slides backup slides are still accurate.
11:44 AM (relayed by AGI) Go with PA: fix the 85, report renamed items as their own split.
11:45 AM (relayed by AGI) fix it oproperly of course, I never want to see that bug again
```

### Related artifact (not authored by this audit)

- 10:56 AM PT, Dec 5 2026: Brando had GPT Codex build a defense backup slide on the PA fine-tuning experiment, in the deck https://docs.google.com/presentation/d/15acWF6e3MXNZskXCW49vFIrDur10-1E9upjWOHwoQtM (slide id `h6d29a99cf3c0a1b8_1_188`, where Sanmi's comment was). It was built from the 10:48 AM PT interim summary, so it predates the withdrawal of the interim arm-P numbers and any A10 rescore, A12 or A13 result. Fact-check it against REPRODUCTION.md before use. This audit does not edit the deck.

