## MATH-500 forgetting probe (200 fixed MATH-500 problems, zero-shot, the model's own chat template, greedy, max 4096 tokens, never trained on)

| model | accuracy | median output tokens | hit the 4096-token limit | contain a boxed answer |
|---|---|---|---|---|
| base DeepSeek-R1-Distill-Qwen-7B | 72.0% | 2109 | 23.5% | 78.5% |
| S epoch 30 | 71.5% | 1889 | 23.5% | 78.5% |
| C epoch 30 | 73.0% | 1902 | 18.5% | 82.5% |
