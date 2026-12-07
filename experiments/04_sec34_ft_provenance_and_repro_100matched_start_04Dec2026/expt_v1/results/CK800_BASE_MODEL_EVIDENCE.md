# Eric ck800: which base model? (evidence, 12-05-2026 12:55 PM PT)

**Answer: deepseek-ai/DeepSeek-R1-Distill-Qwen-14B (a 14B model). It is NOT a 7B adapter, so it is always compared with base 14B.**

| item | value |
|---|---|
| file used (our copy, read-only use) | /lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026/recovered/lora_finetuned_llama/checkpoint-800/ |
| original location (not touched by us) | /lfs/skampere1/0/ericc27/lora_finetuned_llama/checkpoint-800, files dated 2025-03-31 05:50 PDT |
| adapter_config.json base_model_name_or_path | deepseek-ai/DeepSeek-R1-Distill-Qwen-14B |
| adapter_config.json sha256 | af74d46687e31e599fc25accbae5c9f5c065655c968324cbb285b5fb3bbcd8a5 (same for checkpoint-700 and -800) |
| adapter_model.safetensors sha256 | b74ef7b20d1b7b8ea76c3005ef8cfd2f0dd90c0b64b688bc177e8359cfd581e1 (matches expt_v1/results/recovered_eric_lora_mar31_2025/SHA256SUMS in git, commit 590eabf) |
| LoRA | r 8, alpha 32, dropout 0.1, targets q_proj and v_proj |
| adapter tensor shapes | 48 layers; q_proj lora_A shape (8, 5120) |
| base model configs (HF cache) | Qwen-7B-distill: hidden 3584, 28 layers. Qwen-14B-distill: hidden 5120, 48 layers. The adapter matches 14B on both |
| training (training_args.bin, trainer_state.json) | LR 2e-4, cosine_with_restarts, warmup 50, per-device batch 1 x accum 8, 50 epochs (logged 49.98), global_step 800, seed 42, output_dir ./lora_finetuned_llama |
| how we ran it | A10 job "ck800": base deepseek-ai/DeepSeek-R1-Distill-Qwen-14B + this adapter, merged in fp16 (a10_merge.py), arms P/Hpost/Hpre (log: a10/logs, "JOB ck800|deepseek-ai/DeepSeek-R1-Distill-Qwen-14B|...checkpoint-800|P,Hpost,Hpre") |

Consequences: the right comparison for ck800 is base 14B (P originals 9.3), not base 7B (14.7). The 80 / 33 in the paper came from a 7B model
(merged_FINAL_FT ... Qwen-7B, built on the Mar 30 LoRA from 41ab6b4 plus an ADDITIONALTUNING round); ck800 is a different, 14B, one-round model
trained with the same hyperparameters, so it is a recipe-level analogue, not the published checkpoint.
