# Results ledger (Experiment 09)

Status 12-17-2026 12:45: running on skampere1 (job-4e1c69f7, relaunched 12:38; first job-1e93bfd3 ran 11:29 to 12:34). Queue 588 items = 509 originals + 79 templates; 34 items are imported from Experiment 08's ledger and skipped. Harness: own driver (writer, Lean 4.22 compile with up to 2 fix rounds, reader of another model family, one revision, third-family adjudicator on disagreement). Models: claude-opus-5-5 (claude-su, Stanford), Codex gpt-6-astra high (Stanford), Gemini 4 Carbon high and Neon xhigh via Antigravity, no tools.

## Batch 1 (12:27 pull, first job): 31 templates finished
- 30 correct, 0 wrong_key, 0 vacuous, 0 over_constrained in 09's own count; G010 (the 1947_2 template) is owned by Experiment 08 and is not counted (this run said wrong_key: the stored key misses the zero function).
- Calls: claude-opus-5-5 (claude-su) 33, gemini-4-carbon-high 33. During this first job the Codex lanes failed (the Stanford wrapper was called wrongly, Vals Codex returns 401: its refresh token is used up) and claude-stanford failed once on a model-catalog error. Fix: Stanford Codex now runs through its wrapper, Vals and personal lanes are out of the rotation.
- Per-item rows: `expt_v1/results/items.csv`, Lean files `expt_v1/results/lean/`, summary `expt_v1/results/summary.md`.
