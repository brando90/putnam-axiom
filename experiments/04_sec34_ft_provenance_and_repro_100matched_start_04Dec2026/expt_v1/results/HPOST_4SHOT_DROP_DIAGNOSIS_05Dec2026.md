# Why the 4-shot harness (Hpost) lowers every fine-tuned model

Written 2026-12-05, 2:45 PM PT, from saved A10 Hpost generations only. No new GPU runs.

## Terms

- Models: base 7B and 7B L are `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B`. Base 14B, 14B L, and ck800 are `deepseek-ai/DeepSeek-R1-Distill-Qwen-14B`. L means a full-text-loss LoRA trained on all 522 originals to the train-loss stop rule. ck800 is Eric's recovered 14B LoRA.
- Originals: the 100 matched evaluation originals, 3 eval seeds, so 300 generations. Variations: variation set 1 of those 100 problems, 3 eval seeds, so 300 generations. Hpost does not score variation sets 2 through 5.
- Hpost is the 4-shot post-fix lm-eval harness, with Eric's sampler: temperature 0.9, top-p 0.95, at most 2048 new tokens, and stop string `Problem:\n`.
- Hit the 2048-token cap: the sampler returned finish reason `length`.
- Extractable (parseable) answer: the harness grader's `last_boxed_only_string` finds a complete `\boxed{...}` span, or a `\boxed ...$` or `\fbox` span. If that function returns none, the output has no extractable answer, and the stored exact-match flag is 0.
- Truncated before a final answer: no extractable boxed answer, and the generation ended by hitting the cap or by a stop (the stop string or end-of-sequence). In these files the two rates are equal, because every unparseable output ended with one of those two finish reasons. The saved text does not include the stop string, so a cut at `Problem:\n` usually looks like finish `stop` with no `Problem:` in the text.
- Visible few-shot continuation or new Problem block: the completion itself contains a harness few-shot cue (`Here are some examples:`, `I hope it is correct`, `Given a mathematics question`, a `Problem:` heading, or two or more `Let's think step by step` markers). This is a visible-text rate. It does not count a silent cut at the stop string.
- Exact-match accuracy, all outputs: the stored `em` flag, over every generation.
- Exact-match accuracy, parseable answers only: the same flag, restricted to generations with an extractable boxed answer. This asks whether the drop remains after dropping unparseable outputs.
- Both-parseable accuracy, used in the reading below: exact-match accuracy on the subset of (problem, seed) pairs where both the fine-tuned model and its matched base produced an extractable boxed answer.

## Originals

| model | hit the 2048-token cap (percent) | no extractable boxed answer (percent) | truncated before a final answer (percent) | median output tokens | 90th percentile output tokens | visible few-shot continuation or new Problem block (percent) | exact-match accuracy, all outputs (percent) | exact-match accuracy, parseable answers only (percent) | number of generations |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| base 7B | 51.0 | 40.3 | 40.3 | 2048 | 2048 | 6.7 | 17.7 | 29.6 | 300 (100 problems, 3 seeds) |
| 7B L | 0.0 | 8.7 | 8.7 | 308 | 655 | 8.0 | 8.0 | 8.8 | 300 (100 problems, 3 seeds) |
| base 14B | 43.0 | 24.0 | 24.0 | 954 | 2048 | 2.7 | 23.7 | 31.1 | 300 (100 problems, 3 seeds) |
| 14B L | 0.0 | 0.0 | 0.0 | 326 | 727 | 5.0 | 13.7 | 13.7 | 300 (100 problems, 3 seeds) |
| ck800 | 10.0 | 0.3 | 0.3 | 332 | 2040 | 28.3 | 12.3 | 12.4 | 300 (100 problems, 3 seeds) |

## Variations

| model | hit the 2048-token cap (percent) | no extractable boxed answer (percent) | truncated before a final answer (percent) | median output tokens | 90th percentile output tokens | visible few-shot continuation or new Problem block (percent) | exact-match accuracy, all outputs (percent) | exact-match accuracy, parseable answers only (percent) | number of generations |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| base 7B | 48.0 | 36.3 | 36.3 | 1832 | 2048 | 7.0 | 15.7 | 24.6 | 300 (100 problems, 3 seeds) |
| 7B L | 1.3 | 8.7 | 8.7 | 318 | 872 | 10.0 | 11.3 | 12.4 | 300 (100 problems, 3 seeds) |
| base 14B | 44.0 | 22.3 | 22.3 | 791 | 2048 | 1.3 | 21.0 | 27.0 | 300 (100 problems, 3 seeds) |
| 14B L | 1.0 | 1.3 | 1.3 | 322 | 688 | 7.3 | 11.7 | 11.8 | 300 (100 problems, 3 seeds) |
| ck800 | 9.3 | 0.3 | 0.3 | 323 | 1860 | 25.0 | 9.0 | 9.0 | 300 (100 problems, 3 seeds) |

## Base-correct, fine-tuned-wrong: why the answer was lost

These counts are paired on the same problem and the same eval seed. They describe only the cases where the matched base model was correct and the fine-tuned model was not.

| comparison | split | number of paired generations | base correct and fine-tuned wrong | of those, parseable boxed but incorrect | of those, no boxed answer and stopped | of those, no boxed answer and hit the cap |
|---|---|---:|---:|---:|---:|---:|
| 7B L versus base 7B | originals | 300 | 40 | 37 | 3 | 0 |
| 7B L versus base 7B | variations | 300 | 34 | 29 | 5 | 0 |
| 14B L versus base 14B | originals | 300 | 45 | 45 | 0 | 0 |
| 14B L versus base 14B | variations | 300 | 39 | 39 | 0 | 0 |
| ck800 versus base 14B | originals | 300 | 49 | 48 | 0 | 1 |
| ck800 versus base 14B | variations | 300 | 50 | 50 | 0 | 0 |

## Representative fine-tuned failures

Excerpts are shortened with a marked ellipsis when long. They are saved Hpost completions, with problem id and seed noted.

### 7B L

**Example 1 (no extractable boxed answer; generation stopped, not at the token cap).** Problem id 46, seed 2, 146 tokens, finish `stop`, exact match 0. The model states a final answer in prose and never boxes it.

```text
 Think about the sum $\sum_{k=0}^{m-1} \theta^k$. Since $m$ is odd, this sum cannot be zero. On the other hand, we have $\theta^m = e^{\pi i} = -1$, so
\[
\sum_{k=0}^{m-1} \theta^k = (\theta^m - 1)(\theta - 1)^{-1} = -(\theta - 1)^{-1}.
\]
This gives us the final answer of $a_k = -1$ for $0 \leq k \leq m-1$ and $a_k = 0$ otherwise.
```

**Example 2 (no extractable boxed answer; generation stopped mid-argument).** Problem id 24, seed 2, 149 tokens, finish `stop`, exact match 0.

```text
 Let's think step by step. Let the angle bisectors of the exterior angles at $A$ and $B$ meet the opposite sides in $D$ and $E$, respectively. Then the angle bisector of the exterior angle at $A$ divides the exterior angle into two equal parts, each of size $(90^\circ + \angle A)/2$, and so $\angle BAD = (90^\circ + \angle A)/2$. Similarly, $\angle EBC = (90^\circ + \angle B)/2$. Let $F$ be the point of intersection of $AD$ and $BE$. Then by the sine law in triangles $ABD$ and $ABE$ we have:
```

**Example 3 (extractable boxed answer, graded incorrect).** Problem id 17, seed 1, 82 tokens, finish `stop`, exact match 0. A short, confident box after a thin argument.

```text
 Let's think step by step. Using the formulas for the volume of a sphere in 3 dimensions and the area of a circle in 2 we find that the volume of a 4-sphere of radius $r$ is $\frac{\pi^2}{2}r^4$ and its hypervolume is $\boxed{\frac{\pi^2}{6}r^4}$.
```

### 14B L

**Example 1 (extractable boxed answer, graded incorrect).** Problem id 44, seed 1, 53 tokens, finish `stop`, exact match 0. A very short derivation and a boxed answer.

```text
 Let's think step by step. From $ABA = BA^2B$ we have $ABA^2 = BA^3B = B$, so $ABA^2 = B$, and therefore $A = \boxed{B^2}$.
```

**Example 2 (extractable boxed answer, graded incorrect).** Problem id 74, seed 2, 81 tokens, finish `stop`, exact match 0.

```text
 Let's think step by step. We have $\binom{m}{n-1} > \binom{m-1}{n}$ if and only if $m-n+1 > n$ , that is, $m > 2n-1$. Thus, $M(n) = 2n-1$ and the desired limit is $\boxed{2}$.
```

**Example 3 (visible few-shot closer; the grader reads the last box).** Problem id 48, seed 0, 204 tokens, finish `stop`, exact match 0. The completion first boxes `p-1`, then pastes the harness instruction tail, including a literal `\boxed{answer}`. Because the grader uses the last boxed span, the extracted answer is the placeholder `answer`, not `p-1`.

```text
 Let's think step by step. By definition of $P$, we have
\[
\frac{1}{r+1} = -\left(r^2 + cr + d\right).
\]
Multiplying both sides by $r(r+1)$ and using (1) to simplify the result, we obtain
\[
r + 1 = -r(r+1)\left(r^2 + cr + d\right) = r^3 + ar^2 + br = 1 + pr,
\]
[...]
giving us the final answer as $r + s = \boxed{p-1}$.
</answer>

Final Answer: The final answer is $\boxed{answer}$. I hope it is correct. Here are some examples:
```

### ck800

**Example 1 (extractable boxed answer, graded incorrect).** Problem id 50, seed 0, 74 tokens, finish `stop`, exact match 0.

```text
 Let's think step by step. The condition $x^4 + 36 \leq 13x^2$ is equivalent to $(x^2 - 6)^2 + 4 \leq 0$ which never holds. Hence there is no such real number and the maximum value is $\boxed{-\infty}$.
```

**Example 2 (visible few-shot stutter after a box).** Problem id 61, seed 2, 215 tokens, finish `stop`, exact match 0. After boxing, the model repeats `Let's think step by step`. This pattern is common in ck800 (27.0 percent of original generations have two or more of those markers). The grader still has a boxed answer to score; the later stutter is not why the item is marked wrong.

```text
 Let's think step by step. Using the inequality for positive real numbers $a,b$, \[ \sqrt{\frac{a+b}{2}} \geq \frac{a \log a - b \log b}{a-b}, \] we find that $\sqrt{N} < 38356$. Similarly, $\sqrt{N} > 38356-1$, and so the integer part of $\sqrt{N}$
[...]
s $\boxed{9}$.
</think>

Let's think step by step. Let's think step by step. Let's think step by step. Let's think step by step. Let's think step by step. Let's think step by step.
```

**Example 3 (no extractable boxed answer; hit the 2048-token cap).** Problem id 2, seed 0, 2048 tokens, finish `length`, exact match 0. This is the rare ck800 cap case on originals (10.0 percent hit the cap; only 0.3 percent have no extractable box). The last box is cut open (`\boxed{198`).

```text
 Let's think step by step. Without loss of generality, choose coordinates so that $P$ is $(a, 0)$. The equation of the tangent line is $y = 3a^2(x-a)$ and the other intersection point $Q$ is given by $3a^2(x-x+a) = x^3$. Hence, the slope at $Q$ is $3x^2 = n \cdot 3a^2$ where $x$
[...]
This gives us the triangles with sides $3, 4, 5$; $5, 12, 13$; and $7, 24, 25$. Thus the sum of all such sides is $\boxed{198
```

## Reading

The 4-shot drop is not caused by the fine-tuned models hitting the 2048-token cap, and it is not caused by the grader failing to find a box. The opposite is true on both points.

On originals, base 7B hits the cap in 51.0 percent of generations and base 14B in 43.0 percent, while 7B L, 14B L, and ck800 hit it in 0.0, 0.0, and 10.0 percent. Median length falls from 2048 tokens (base 7B) and 954 tokens (base 14B) to 308, 326, and 332 tokens after fine-tuning. Variations show the same shortening. The unparseable rate is also higher for the base models, not the fine-tuned ones: 40.3 percent (base 7B) versus 8.7 percent (7B L), and 24.0 percent (base 14B) versus 0.0 percent (14B L) and 0.3 percent (ck800). Those missing base boxes are mostly cap-truncated long traces. 14B L boxed a complete answer in every original generation, so the entire originals drop from 23.7 percent to 13.7 percent occurs on outputs the grader could parse.

Restricting to parseable outputs makes the gap larger, not smaller, because many base zeros were unfinished traces rather than finished wrong answers. On originals, parseable-only exact-match accuracy is 29.6 percent for base 7B versus 8.8 percent for 7B L, and 31.1 percent for base 14B versus 13.7 percent for 14B L and 12.4 percent for ck800. On the (problem, seed) pairs where both models boxed an answer, the same pattern holds: 30.5 percent versus 12.8 percent (7B L, 164 pairs), 31.1 percent versus 15.4 percent (14B L, 228 pairs), and 30.8 percent versus 14.1 percent (ck800, 227 pairs). Variations agree.

The paired counts agree with that reading. When the base model is correct and the fine-tuned model is not, almost every case is a parseable but incorrect boxed answer: 37 of 40 for 7B L on originals, 45 of 45 for 14B L, and 48 of 49 for ck800. Missing boxes almost never explain a lost item.

Two format footnotes exist, and they do not account for the bulk of the drop. First, 14B L sometimes pastes the harness closer `Final Answer: The final answer is $\boxed{answer}$. I hope it is correct. Here are some examples:` after a real box. The last boxed span is then the placeholder `answer`. That happens in 13 of 300 original generations (4.3 percent) and 16 of 300 variation generations (5.3 percent), and in every one of those rows there was an earlier real box. Even if every overwritten earlier box had been correct, 14B L originals would rise from 13.7 percent to at most 18.0 percent, still below base 14B at 23.7 percent. ck800 and 7B L almost never do this (2 and 1 original generations). Second, ck800 often continues the few-shot pattern after answering: 28.3 percent of original generations and 25.0 percent of variation generations show a visible few-shot cue, almost all of it a repeated `Let's think step by step` stutter. Those generations usually already have a boxed answer, so this is a style tic, not a missing-box failure. 14B L and 7B L are only a few points above their bases on the visible-cue rate (5.0 versus 2.7, and 8.0 versus 6.7, on originals).

What remains is a real accuracy drop on this 4-shot prompt: after fine-tuning, the model writes a short, often shallow solution, boxes it, and the boxed answer is wrong more often than the matched base. That is not a grader bug. It is also not, by itself, evidence that fine-tuning destroyed general reasoning. The earlier MATH-500 probe did not show a significant drop, and in Eric's 0-shot P pipeline the 14B L and ck800 gains on originals remain. The Hpost reversal is a format-sensitive performance drop, not a packaging artifact and not a general capability collapse.

## TL;DR

The 4-shot Hpost drop is a real accuracy drop on this prompt, not a grading or truncation artifact. Fine-tuned models get shorter, not longer: they almost never hit the 2048-token cap, while the base models often do, and they produce extractable `\boxed{}` answers more often than the base, not less. 14B L boxed a complete answer on every original item, so 23.7 percent to 13.7 percent is entirely a scored-answer drop. When a box is present, and even when both the fine-tuned model and the matched base boxed an answer, the fine-tuned models remain less accurate on originals and on variations. A small share of 14B L outputs overwrite a real box with a literal `\boxed{answer}` copied from the few-shot closer, and ck800 often stutters `Let's think step by step` after answering; those format tics do not explain the bulk of the drop. Do not describe the Hpost drop as only a packaging or grading artifact. Do not describe it as proof that fine-tuning destroyed general reasoning.

## File sources

- A10 Hpost rows: `expt_v1/results/a10/{base7B,L-conv,base14B,L14-conv,ck800}__Hpost.jsonl.gz`
- Grader: `last_boxed_only_string` in `src/lm_eval_utils.py`
- Sampler and stop string: `expt_v1/scripts/a10_pipeline.py`
- Script that produced the tables: `expt_v1/scripts/hpost_4shot_drop_diagnosis.py`
