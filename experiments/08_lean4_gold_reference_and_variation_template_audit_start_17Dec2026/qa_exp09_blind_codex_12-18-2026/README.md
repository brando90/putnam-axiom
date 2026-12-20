# One-model blind QA of Experiment 09 (12-18-2026)

Reviewer: Codex gpt-6-astra, Thinking effort high, Vals Codex plan, no paid API. Builder family of Exp 09 was mixed (Claude, Codex, Gemini), so this is `1 model, 1 stage`, not a four-reviewer gate.
Sample: the 12 originals Exp 09 marked wrong_key/problem_defect/over_constrained plus 20 random `correct` originals (seed 18122026). Answers were written before the keys were opened.
Result: 20/20 sampled `correct` matched (95% upper bound on false-correct rate 16.8%); 11/12 flagged items confirmed defective (1941_2 disagreed); new finding 2005_A2 (the key's formula gives 1/2 at n=1; the true count is 0, per later checks).
Stored keys are the audit branch (61cba2f) keys, not main's. Nothing in data/ was changed.

**TLDR-end:** [putnam-axiom: lean4-gold-audit] Blind cross-family QA supports Exp 09's flags and its `correct` sample but is small and not a proof.
