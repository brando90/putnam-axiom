# Fresh Post-Fix Light QA Re-Check of Experiment 11 (`0c4e988`) — 12-28-2026

**TLDR:** Fresh, clean-context Codex post-fix Light QA re-check (`1 model, 1 stage` post-fix verification) of Experiment 11 at commit `0c4e988` returned **`VERDICT: MERGE`** (`0` Blocker, `0` Major, `2` Minor findings). All `3` Major and `4` Minor findings from the `12-20-2026` pre-fix review are confirmed resolved, and all `10,154` slot classifications, `44` model summaries, `28` template-cluster bootstrap intervals, `150` consensus rows, and `60` paired-drop intervals reproduced exactly. Both new Minor findings (`21:05 CST` post-commit timestamp discrepancy and standalone-rerun idempotence of `analyze_consensus_and_clusters.py`) were fixed and deterministically verified on `12-28-2026`.

- **Reviewer:** `codex exec` on `personal-codex` (`~/.codex`, `$0.00` paid API spend), verified runtime `model=gpt-6-astra`, `effort=ultra` (`thread_id=01a2bf26-bc04-72b3-a3a8-b90a1c2690f5`).
- **Token usage:** `{"input_tokens": 2348957, "cached_input_tokens": 2229997, "cache_write_input_tokens": 0, "output_tokens": 28110, "reasoning_output_tokens": 3660}`
- **Files:** [`postfix_recheck_report.md`](postfix_recheck_report.md), [`prompt.md`](prompt.md), [`verify_exp11_postfix.py`](verify_exp11_postfix.py), [`document_audit.py`](document_audit.py).

| Residual Minor Finding (12-28-2026) | Disposition |
|---|---|
| Minor 1: `PROTOCOL.md:12` and `results.md:3` listed `21:05 CST` (`24m 44s` after commit `0c30147` at `20:40 CST`) | **Fixed:** reconciled to commit `0c30147` timestamp (`20:40 CST`) |
| Minor 2: Standalone rerun of `analyze_consensus_and_clusters.py` cleared `draft_key` strings (`150 -> 0`) when reading the new schema | **Fixed & verified:** keyed lookup by `(panel, key_set, key)` with `draft_key` fallback; standalone rerun verified `0`-byte diff (`150/150` intact) |
