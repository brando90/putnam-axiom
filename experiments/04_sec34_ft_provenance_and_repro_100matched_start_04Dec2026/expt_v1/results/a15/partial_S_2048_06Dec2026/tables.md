
### Originals: all 100 originals; training-text prompt (the fine-tuning format cut at 'Solution:'); max 2048 tokens (raw grader)

| arm | epoch 1 | epoch 15 | epoch 30 |
|---|---|---|---|
| S (short official solutions, training-template prompt) | 15.6% → 14.2% (Δ -1.4 pts [-7.6, +4.6]) | 15.6% → 22.8% (Δ +7.2 pts [-0.2, +15.0]) | 15.6% → 41.4% (Δ +25.8 pts [+15.8, +35.8]) |
| C (short official solutions, 4-shot-harness prompt) | not scored | not scored | not scored |

### Variations: all 100 variations (set 1); training-text prompt (the fine-tuning format cut at 'Solution:'); max 2048 tokens (raw grader)

| arm | epoch 1 | epoch 15 | epoch 30 |
|---|---|---|---|
| S (short official solutions, training-template prompt) | 11.2% → 10.2% (Δ -1.0 pts [-6.8, +5.2]) | 11.2% → 12.4% (Δ +1.2 pts [-4.8, +7.2]) | 11.2% → 11.2% (Δ +0.0 pts [-6.0, +6.2]) |
| C (short official solutions, 4-shot-harness prompt) | not scored | not scored | not scored |

### Variations: 67 clean variations (not near-copies, not the 1970_A6 leak, not a 1965 demonstration problem); training-text prompt (the fine-tuning format cut at 'Solution:'); max 2048 tokens (raw grader)

| arm | epoch 1 | epoch 15 | epoch 30 |
|---|---|---|---|
| S (short official solutions, training-template prompt) | 9.0% → 10.4% (Δ +1.5 pts [-4.8, +7.5]) | 9.0% → 12.8% (Δ +3.9 pts [-4.2, +11.6]) | 9.0% → 10.8% (Δ +1.8 pts [-5.1, +8.7]) |
| C (short official solutions, 4-shot-harness prompt) | not scored | not scored | not scored |

### Originals: all 100 originals; Eric's 0-shot P prompt; max 2048 tokens (raw grader)

| arm | epoch 1 | epoch 15 | epoch 30 |
|---|---|---|---|
| S (short official solutions, training-template prompt) | 13.0% → 11.8% (Δ -1.2 pts [-7.6, +5.0]) | 13.0% → 12.8% (Δ -0.2 pts [-6.4, +6.0]) | 13.0% → 19.2% (Δ +6.2 pts [-1.2, +13.8]) |
| C (short official solutions, 4-shot-harness prompt) | not scored | not scored | not scored |

### Variations: all 100 variations (set 1); Eric's 0-shot P prompt; max 2048 tokens (raw grader)

| arm | epoch 1 | epoch 15 | epoch 30 |
|---|---|---|---|
| S (short official solutions, training-template prompt) | 11.2% → 10.4% (Δ -0.8 pts [-6.6, +5.4]) | 11.2% → 11.2% (Δ +0.0 pts [-5.6, +5.6]) | 11.2% → 12.6% (Δ +1.4 pts [-4.2, +7.2]) |
| C (short official solutions, 4-shot-harness prompt) | not scored | not scored | not scored |

### Variations: 67 clean variations (not near-copies, not the 1970_A6 leak, not a 1965 demonstration problem); Eric's 0-shot P prompt; max 2048 tokens (raw grader)

| arm | epoch 1 | epoch 15 | epoch 30 |
|---|---|---|---|
| S (short official solutions, training-template prompt) | 8.9% → 9.8% (Δ +0.9 pts [-6.0, +7.8]) | 9.0% → 10.8% (Δ +1.8 pts [-5.7, +9.0]) | 9.0% → 10.4% (Δ +1.5 pts [-4.5, +7.8]) |
| C (short official solutions, 4-shot-harness prompt) | not scored | not scored | not scored |

### Originals: all 100 originals; 4-shot harness prompt; max 2048 tokens (raw grader)

| arm | epoch 1 | epoch 15 | epoch 30 |
|---|---|---|---|
| S (short official solutions, training-template prompt) | 17.4% → 13.0% (Δ -4.4 pts [-10.4, +1.6]) | 17.4% → 16.0% (Δ -1.4 pts [-7.4, +4.8]) | 17.4% → 15.4% (Δ -2.0 pts [-8.6, +4.4]) |
| C (short official solutions, 4-shot-harness prompt) | not scored | not scored | not scored |

### Originals: 97 originals without the three 1965 problems that sit inside the 4-shot demonstrations; 4-shot harness prompt; max 2048 tokens (raw grader)

| arm | epoch 1 | epoch 15 | epoch 30 |
|---|---|---|---|
| S (short official solutions, training-template prompt) | 16.7% → 12.0% (Δ -4.7 pts [-10.7, +1.0]) | 16.7% → 14.0% (Δ -2.7 pts [-8.7, +3.3]) | 16.7% → 13.8% (Δ -2.9 pts [-9.3, +3.5]) |
| C (short official solutions, 4-shot-harness prompt) | not scored | not scored | not scored |

### Variations: all 100 variations (set 1); 4-shot harness prompt; max 2048 tokens (raw grader)

| arm | epoch 1 | epoch 15 | epoch 30 |
|---|---|---|---|
| S (short official solutions, training-template prompt) | 17.4% → 9.8% (Δ -7.6 pts [-15.8, +0.8]) | 17.4% → 10.6% (Δ -6.8 pts [-12.8, -0.8]) | 17.4% → 10.8% (Δ -6.6 pts [-12.4, -0.8]) |
| C (short official solutions, 4-shot-harness prompt) | not scored | not scored | not scored |

### Variations: 67 clean variations (not near-copies, not the 1970_A6 leak, not a 1965 demonstration problem); 4-shot harness prompt; max 2048 tokens (raw grader)

| arm | epoch 1 | epoch 15 | epoch 30 |
|---|---|---|---|
| S (short official solutions, training-template prompt) | 14.6% → 9.0% (Δ -5.7 pts [-14.9, +3.9]) | 14.6% → 9.0% (Δ -5.7 pts [-13.1, +1.8]) | 14.6% → 8.1% (Δ -6.6 pts [-14.0, +0.3]) |
| C (short official solutions, 4-shot-harness prompt) | not scored | not scored | not scored |

## Output length versus base (median output tokens; cap-hit = share of outputs that hit the token limit)

| prompt, limit | set | base | S epoch 30 | C epoch 30 |
|---|---|---|---|---|
| eric_train, 2048 | orig_all | 2048 tok, cap-hit 73% | 332 tok, cap-hit 1% | not scored |
| eric_train, 2048 | var_all | 2048 tok, cap-hit 75% | 374 tok, cap-hit 2% | not scored |
| p_raw, 2048 | orig_all | 2048 tok, cap-hit 78% | 374 tok, cap-hit 1% | not scored |
| p_raw, 2048 | var_all | 2048 tok, cap-hit 78% | 388 tok, cap-hit 1% | not scored |
| harness, 2048 | orig_all | 2048 tok, cap-hit 58% | 305 tok, cap-hit 1% | not scored |
| harness, 2048 | orig_nodemo | 2048 tok, cap-hit 59% | 308 tok, cap-hit 1% | not scored |
| harness, 2048 | var_all | 2048 tok, cap-hit 58% | 296 tok, cap-hit 1% | not scored |

## Cut grader (stop at a copied demonstration or a new 'Problem:' header) on the 4-shot prompt

| set | arm | epoch 30 |
|---|---|---|
| orig_nodemo | S | 16.7% → 13.8% (Δ -2.9 pts [-9.3, +3.5]) |
| var_all | S | 17.4% → 10.8% (Δ -6.6 pts [-12.4, -0.8]) |
| var_clean | S | 14.6% → 8.1% (Δ -6.6 pts [-14.3, +0.6]) |

## Floors

Always-\boxed{0} floor: {"orig_all": 9.0, "orig_nodemo": 9.28, "var_all": 10.0, "var_noleak": 10.1, "var_clean": 8.96, "var_near_copy": 13.33, "var_changed_answer": 2.94, "var_rest": 13.89}

Set sizes: {"orig_all": 100, "orig_nodemo": 97, "var_all": 100, "var_noleak": 99, "var_clean": 67, "var_near_copy": 30, "var_changed_answer": 34, "var_rest": 36}
