# PROTOCOL (frozen 12-17-2026, before model-budget spending)

**Input manifest.** Audit branch `audit/dataset-key-text-fixes-2026-12-10` at `61cba2f`. `expt_v1/inputs/orig/<id>.json` (522 originals from `data/Putnam_AXIOM_Original_v3.json`; key = content of the last `\boxed{}` of the stored solution) and `expt_v1/inputs/tmpl/G000..G099.json` (100 templates: matched original from `data/Putnam-AXIOM_Variations_v4/original.json`, its 5 released variations from `.../test.json`, the generator source from `src/variations/`, 6 seeded sampled draws `AT4240|<id>|k`, and edge-min / edge-max draws for numeric generators). Hashes: `expt_v1/MANIFEST.sha256`. Group 48 (1976 A3) uses the generator registered as 1976 A4 (known pairing slip). Edge draws that reproduce the original text are recorded as generator refusals, not dropped.

**Pipeline per item** (`expt_v1/code/driver.py`, prompts in `prompts.py`): writer -> `lean` compile (up to 2 fix rounds) -> independent reader of a different model family (derives the answer before it sees the key) -> at most 1 revision round if the reader reports an unfaithful, vacuous or over-constrained formalization (then a second reader pass) -> adjudicator of the third family when writer and reader disagree or the reader says `wrong_key` or `unresolved`. Final verdict = the adjudicator's if it matches the writer or the reader, else `unresolved`; with no adjudicator, the reader's.

**Lean check.** Lean 4.22.0, Mathlib v4.22.0, `lean -j1`, timeout 900 s. A file passes when the `core` region compiles with exactly one `sorry` (the statement), no `native_decide`, `axiom`, `unsafe`. Optional regions are reported separately: `nonvac` (a proved witness that the hypotheses are satisfiable), per-instance `inst_<ID>` (the instance lies in the template's domain and the statement specializes) and `key_<ID>` (the instance's stored key equals the template key function at its parameters, by `norm_num`/`ring`). A failing `key_` region is evidence for a wrong key and is passed to the reader, never weakened.

**Models, harnesses, effort** (included plan usage only; no API keys, no overage; lanes rotate OpenAI / Anthropic / Google per item, Stanford and Vals accounts before personal):

| Role | Harness | Model | Thinking effort |
|---|---|---|---|
| OpenAI lanes | Codex CLI `exec`, tools allowed in a scratch folder | gpt-6-astra (Stanford Codex, Vals Codex, personal Codex) | high |
| Anthropic lanes | Claude Code `-p` (Stanford Claude, claude-su) | claude-opus-5-5 | default of the CLI |
| Google lanes | Antigravity `agy -p`, no tools | gemini-4-carbon-high, gemini-4-neon-xhigh | high |

**Denominator.** All 622 items. Items with no available lane stay `pending`; they are reported, not dropped. Nothing is retried past a usage limit: the lane cools down and the next lane takes over.

**Per-item record.** ID, final and per-stage verdicts, compile status per region, own answers of each stage, stored key, SHA-256 prefix of the source, key and final Lean file, every stage's lane and model, the final Lean file (`expt_v1/results/lean/<id>.lean`).
