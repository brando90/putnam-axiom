
### Originals: all 100 originals; training-text prompt (the fine-tuning format cut at 'Solution:'); max 2048 tokens (raw grader)

| arm | epoch 1 | epoch 15 | epoch 30 |
|---|---|---|---|
| S (short official solutions, training-template prompt) | 15.6% → 14.2% (Δ -1.4 pts [-7.6, +4.6]) | 15.6% → 22.8% (Δ +7.2 pts [-0.2, +15.0]) | 15.6% → 41.4% (Δ +25.8 pts [+15.8, +35.8]) |
| C (short official solutions, 4-shot-harness prompt) | 15.6% → 11.4% (Δ -4.2 pts [-9.6, +0.8]) | 15.6% → 10.4% (Δ -5.2 pts [-11.0, +0.8]) | 15.6% → 13.6% (Δ -2.0 pts [-7.8, +4.0]) |

### Variations: all 100 variations (set 1); training-text prompt (the fine-tuning format cut at 'Solution:'); max 2048 tokens (raw grader)

| arm | epoch 1 | epoch 15 | epoch 30 |
|---|---|---|---|
| S (short official solutions, training-template prompt) | 11.2% → 10.2% (Δ -1.0 pts [-6.8, +5.2]) | 11.2% → 12.4% (Δ +1.2 pts [-4.8, +7.2]) | 11.2% → 11.2% (Δ +0.0 pts [-6.0, +6.2]) |
| C (short official solutions, 4-shot-harness prompt) | 11.2% → 11.0% (Δ -0.2 pts [-5.4, +5.0]) | 11.2% → 8.4% (Δ -2.8 pts [-8.6, +2.8]) | 11.2% → 10.6% (Δ -0.6 pts [-7.6, +6.6]) |

### Variations: 67 clean variations (not near-copies, not the 1970_A6 leak, not a 1965 demonstration problem); training-text prompt (the fine-tuning format cut at 'Solution:'); max 2048 tokens (raw grader)

| arm | epoch 1 | epoch 15 | epoch 30 |
|---|---|---|---|
| S (short official solutions, training-template prompt) | 9.0% → 10.4% (Δ +1.5 pts [-4.8, +7.5]) | 9.0% → 12.8% (Δ +3.9 pts [-4.2, +11.6]) | 9.0% → 10.8% (Δ +1.8 pts [-5.1, +8.7]) |
| C (short official solutions, 4-shot-harness prompt) | 8.9% → 9.8% (Δ +0.9 pts [-6.6, +8.1]) | 9.0% → 6.6% (Δ -2.4 pts [-10.2, +4.8]) | 9.0% → 8.4% (Δ -0.6 pts [-8.7, +7.5]) |

### Originals: all 100 originals; Eric's 0-shot P prompt; max 2048 tokens (raw grader)

| arm | epoch 1 | epoch 15 | epoch 30 |
|---|---|---|---|
| S (short official solutions, training-template prompt) | 13.0% → 11.8% (Δ -1.2 pts [-7.6, +5.0]) | 13.0% → 12.8% (Δ -0.2 pts [-6.4, +6.0]) | 13.0% → 19.2% (Δ +6.2 pts [-1.2, +13.8]) |
| C (short official solutions, 4-shot-harness prompt) | 13.0% → 13.0% (Δ +0.0 pts [-5.6, +5.4]) | 13.0% → 8.8% (Δ -4.2 pts [-10.4, +1.8]) | 13.0% → 13.6% (Δ +0.6 pts [-6.0, +7.6]) |

### Variations: all 100 variations (set 1); Eric's 0-shot P prompt; max 2048 tokens (raw grader)

| arm | epoch 1 | epoch 15 | epoch 30 |
|---|---|---|---|
| S (short official solutions, training-template prompt) | 11.2% → 10.4% (Δ -0.8 pts [-6.6, +5.4]) | 11.2% → 11.2% (Δ +0.0 pts [-5.6, +5.6]) | 11.2% → 12.6% (Δ +1.4 pts [-4.2, +7.2]) |
| C (short official solutions, 4-shot-harness prompt) | 11.2% → 10.4% (Δ -0.8 pts [-6.2, +4.6]) | 11.2% → 9.2% (Δ -2.0 pts [-8.2, +4.2]) | 11.2% → 11.0% (Δ -0.2 pts [-5.4, +4.8]) |

### Variations: 67 clean variations (not near-copies, not the 1970_A6 leak, not a 1965 demonstration problem); Eric's 0-shot P prompt; max 2048 tokens (raw grader)

| arm | epoch 1 | epoch 15 | epoch 30 |
|---|---|---|---|
| S (short official solutions, training-template prompt) | 8.9% → 9.8% (Δ +0.9 pts [-6.0, +7.8]) | 9.0% → 10.8% (Δ +1.8 pts [-5.7, +9.0]) | 9.0% → 10.4% (Δ +1.5 pts [-4.5, +7.8]) |
| C (short official solutions, 4-shot-harness prompt) | 9.0% → 9.0% (Δ +0.0 pts [-6.3, +6.0]) | 9.0% → 6.0% (Δ -3.0 pts [-9.6, +3.6]) | 9.0% → 8.4% (Δ -0.6 pts [-6.9, +5.7]) |

### Originals: all 100 originals; 4-shot harness prompt; max 2048 tokens (raw grader)

| arm | epoch 1 | epoch 15 | epoch 30 |
|---|---|---|---|
| S (short official solutions, training-template prompt) | 17.4% → 13.0% (Δ -4.4 pts [-10.4, +1.6]) | 17.4% → 16.0% (Δ -1.4 pts [-7.4, +4.8]) | 17.4% → 15.4% (Δ -2.0 pts [-8.6, +4.4]) |
| C (short official solutions, 4-shot-harness prompt) | 17.4% → 13.0% (Δ -4.4 pts [-10.8, +2.2]) | 17.4% → 22.0% (Δ +4.6 pts [-3.2, +12.6]) | 17.4% → 48.4% (Δ +31.0 pts [+21.6, +40.4]) |

### Originals: 97 originals without the three 1965 problems that sit inside the 4-shot demonstrations; 4-shot harness prompt; max 2048 tokens (raw grader)

| arm | epoch 1 | epoch 15 | epoch 30 |
|---|---|---|---|
| S (short official solutions, training-template prompt) | 16.7% → 12.0% (Δ -4.7 pts [-10.7, +1.0]) | 16.7% → 14.0% (Δ -2.7 pts [-8.7, +3.3]) | 16.7% → 13.8% (Δ -2.9 pts [-9.3, +3.5]) |
| C (short official solutions, 4-shot-harness prompt) | 16.7% → 11.3% (Δ -5.4 pts [-11.8, +1.2]) | 16.7% → 19.6% (Δ +2.9 pts [-4.7, +10.7]) | 16.7% → 46.8% (Δ +30.1 pts [+20.8, +39.6]) |

### Variations: all 100 variations (set 1); 4-shot harness prompt; max 2048 tokens (raw grader)

| arm | epoch 1 | epoch 15 | epoch 30 |
|---|---|---|---|
| S (short official solutions, training-template prompt) | 17.4% → 9.8% (Δ -7.6 pts [-15.8, +0.8]) | 17.4% → 10.6% (Δ -6.8 pts [-12.8, -0.8]) | 17.4% → 10.8% (Δ -6.6 pts [-12.4, -0.8]) |
| C (short official solutions, 4-shot-harness prompt) | 17.4% → 11.6% (Δ -5.8 pts [-12.2, +0.8]) | 17.4% → 13.4% (Δ -4.0 pts [-10.2, +2.2]) | 17.4% → 12.6% (Δ -4.8 pts [-11.4, +1.8]) |

### Variations: 67 clean variations (not near-copies, not the 1970_A6 leak, not a 1965 demonstration problem); 4-shot harness prompt; max 2048 tokens (raw grader)

| arm | epoch 1 | epoch 15 | epoch 30 |
|---|---|---|---|
| S (short official solutions, training-template prompt) | 14.6% → 9.0% (Δ -5.7 pts [-14.9, +3.9]) | 14.6% → 9.0% (Δ -5.7 pts [-13.1, +1.8]) | 14.6% → 8.1% (Δ -6.6 pts [-14.0, +0.3]) |
| C (short official solutions, 4-shot-harness prompt) | 14.6% → 9.2% (Δ -5.4 pts [-12.8, +2.1]) | 14.6% → 9.2% (Δ -5.4 pts [-12.8, +2.4]) | 14.6% → 8.7% (Δ -6.0 pts [-13.4, +1.5]) |

### Originals: all 100 originals; training-text prompt (the fine-tuning format cut at 'Solution:'); max 8192 tokens (raw grader)

| arm | epoch 1 | epoch 15 | epoch 30 |
|---|---|---|---|
| S (short official solutions, training-template prompt) | not scored | not scored | 37.0% → 42.8% (Δ +5.8 pts [-5.6, +17.0]) |
| C (short official solutions, 4-shot-harness prompt) | not scored | not scored | 37.0% → 12.6% (Δ -24.4 pts [-33.6, -15.4]) |

### Variations: all 100 variations (set 1); training-text prompt (the fine-tuning format cut at 'Solution:'); max 8192 tokens (raw grader)

| arm | epoch 1 | epoch 15 | epoch 30 |
|---|---|---|---|
| S (short official solutions, training-template prompt) | not scored | not scored | 30.4% → 12.4% (Δ -18.0 pts [-25.8, -10.2]) |
| C (short official solutions, 4-shot-harness prompt) | not scored | not scored | 30.4% → 10.0% (Δ -20.4 pts [-28.4, -12.2]) |

### Variations: 67 clean variations (not near-copies, not the 1970_A6 leak, not a 1965 demonstration problem); training-text prompt (the fine-tuning format cut at 'Solution:'); max 8192 tokens (raw grader)

| arm | epoch 1 | epoch 15 | epoch 30 |
|---|---|---|---|
| S (short official solutions, training-template prompt) | not scored | not scored | 29.6% → 11.0% (Δ -18.5 pts [-29.9, -7.5]) |
| C (short official solutions, 4-shot-harness prompt) | not scored | not scored | 29.6% → 9.0% (Δ -20.6 pts [-31.3, -10.2]) |

### Originals: all 100 originals; 4-shot harness prompt; max 8192 tokens (raw grader)

| arm | epoch 1 | epoch 15 | epoch 30 |
|---|---|---|---|
| S (short official solutions, training-template prompt) | not scored | not scored | 30.8% → 13.6% (Δ -17.2 pts [-24.8, -9.0]) |
| C (short official solutions, 4-shot-harness prompt) | not scored | not scored | 30.8% → 45.0% (Δ +14.2 pts [+4.2, +24.8]) |

### Originals: 97 originals without the three 1965 problems that sit inside the 4-shot demonstrations; 4-shot harness prompt; max 8192 tokens (raw grader)

| arm | epoch 1 | epoch 15 | epoch 30 |
|---|---|---|---|
| S (short official solutions, training-template prompt) | not scored | not scored | 30.1% → 12.2% (Δ -17.9 pts [-25.8, -9.9]) |
| C (short official solutions, 4-shot-harness prompt) | not scored | not scored | 30.1% → 43.3% (Δ +13.2 pts [+3.1, +23.7]) |

### Variations: all 100 variations (set 1); 4-shot harness prompt; max 8192 tokens (raw grader)

| arm | epoch 1 | epoch 15 | epoch 30 |
|---|---|---|---|
| S (short official solutions, training-template prompt) | not scored | not scored | 26.8% → 11.8% (Δ -15.0 pts [-22.4, -7.4]) |
| C (short official solutions, 4-shot-harness prompt) | not scored | not scored | 26.8% → 13.0% (Δ -13.8 pts [-21.6, -6.0]) |

### Variations: 67 clean variations (not near-copies, not the 1970_A6 leak, not a 1965 demonstration problem); 4-shot harness prompt; max 8192 tokens (raw grader)

| arm | epoch 1 | epoch 15 | epoch 30 |
|---|---|---|---|
| S (short official solutions, training-template prompt) | not scored | not scored | 25.4% → 11.3% (Δ -14.0 pts [-23.3, -5.1]) |
| C (short official solutions, 4-shot-harness prompt) | not scored | not scored | 25.4% → 9.6% (Δ -15.8 pts [-24.5, -7.2]) |

## Output length versus base (median output tokens; cap-hit = share of outputs that hit the token limit)

| prompt, limit | set | base | S epoch 30 | C epoch 30 |
|---|---|---|---|---|
| eric_train, 2048 | orig_all | 2048 tok, cap-hit 73% | 332 tok, cap-hit 1% | 450 tok, cap-hit 1% |
| eric_train, 2048 | var_all | 2048 tok, cap-hit 75% | 374 tok, cap-hit 2% | 429 tok, cap-hit 2% |
| p_raw, 2048 | orig_all | 2048 tok, cap-hit 78% | 374 tok, cap-hit 1% | 440 tok, cap-hit 2% |
| p_raw, 2048 | var_all | 2048 tok, cap-hit 78% | 388 tok, cap-hit 1% | 458 tok, cap-hit 4% |
| harness, 2048 | orig_all | 2048 tok, cap-hit 58% | 305 tok, cap-hit 1% | 314 tok, cap-hit 1% |
| harness, 2048 | orig_nodemo | 2048 tok, cap-hit 59% | 308 tok, cap-hit 1% | 315 tok, cap-hit 1% |
| harness, 2048 | var_all | 2048 tok, cap-hit 58% | 296 tok, cap-hit 1% | 345 tok, cap-hit 1% |
| eric_train, 8192 | orig_all | 5578 tok, cap-hit 34% | 331 tok, cap-hit 0% | 452 tok, cap-hit 0% |
| eric_train, 8192 | var_all | 6556 tok, cap-hit 39% | 367 tok, cap-hit 2% | 422 tok, cap-hit 0% |
| harness, 8192 | orig_all | 2639 tok, cap-hit 23% | 310 tok, cap-hit 2% | 313 tok, cap-hit 1% |
| harness, 8192 | orig_nodemo | 2679 tok, cap-hit 23% | 312 tok, cap-hit 2% | 314 tok, cap-hit 1% |
| harness, 8192 | var_all | 3034 tok, cap-hit 25% | 285 tok, cap-hit 1% | 328 tok, cap-hit 1% |

## Cut grader (stop at a copied demonstration or a new 'Problem:' header) on the 4-shot prompt

| set | arm | epoch 30 |
|---|---|---|
| orig_nodemo | S | 16.7% → 13.8% (Δ -2.9 pts [-9.3, +3.5]) |
| orig_nodemo | C | 16.7% → 46.8% (Δ +30.1 pts [+20.8, +39.6]) |
| var_all | S | 17.4% → 10.8% (Δ -6.6 pts [-12.4, -0.8]) |
| var_all | C | 17.4% → 12.6% (Δ -4.8 pts [-11.6, +2.0]) |
| var_clean | S | 14.6% → 8.1% (Δ -6.6 pts [-14.3, +0.6]) |
| var_clean | C | 14.6% → 8.7% (Δ -6.0 pts [-13.7, +1.8]) |

## Floors

Always-\boxed{0} floor: {"orig_all": 9.0, "orig_nodemo": 9.28, "var_all": 10.0, "var_noleak": 10.1, "var_clean": 8.96, "var_near_copy": 13.33, "var_changed_answer": 2.94, "var_rest": 13.89}

Set sizes: {"orig_all": 100, "orig_nodemo": 97, "var_all": 100, "var_noleak": 99, "var_clean": 67, "var_near_copy": 30, "var_changed_answer": 34, "var_rest": 36}
