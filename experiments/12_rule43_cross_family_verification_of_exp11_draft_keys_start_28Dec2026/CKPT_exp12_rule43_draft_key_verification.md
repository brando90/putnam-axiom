# Checkpoint: Experiment 12 — Rule 43 Cross-Family Verification of Exp 11 Draft Keys

- **Created:** 12-28-2026 18:10 CST
- **Last updated:** 12-28-2026 18:10 CST
- **Canonical repo path:** `/Users/brandomiranda/putnam-axiom`
- **Isolated worktree path:** `/Users/brandomiranda/.worktrees/putnam-axiom/exp12-rule43-1228` (detached off `origin/main` at `0c4e988`)
- **Task & cleanup owner:** Antigravity conversation `cc2dc114-0ebd-4900-870b-f251711d72a0` (dispatched by coordinator `53c7a2d9-e6d7-4938-ae96-2c1d487d6d57`)
- **Current state:** `RUNNING` — Protocol frozen; building `8` blind verification packets (`130` `K1` + `5` `K2` items).

## Account & Round-Robin Routing Receipt

- `round-robin` picker check (`12-28-2026 18:01 CST` on `~/agent-sync/round-robin/accounts.json`):
  - `personal-codex` (`codexd`): `99.0%` weekly left (`Above reserve`), `$0.00` cash spend. Selected for Seat A (`gpt-6-astra`, `Thinking effort: ultra`) and Experiment 11 fresh post-fix Codex QA re-check (`0c4e988`). Preflight verified in `~/.codex/sessions/2026/12/28/rollout-2026-12-28T18-08-00-01a2bf20-1150-7140-b3ca-8772f6d72e35.jsonl` (`model=gpt-6-astra`, `effort=ultra`).
  - `personal-google-agy` (`agy`): `73.0%` 5h left, `92.0%` weekly left (`$0.00` cash spend). Selected for independent `agy` QA (`gemini-4-carbon-high`, without `--new-project`).
  - `vals-claude` (`clauded-vals`): `0%` 5h left until `18:40 CST` (`12-28-2026 16:40 PT`), `68.0%` weekly left. Scheduled for Seat B (`claude-fable-5-1`, `Thinking effort: max`) subscription probe at `>= 18:40 CST`.
  - `stanford-claude` (`clauded-su`): `0%` 5h left until `19:10 CST` (`12-28-2026 17:10 PT`). Fallback probe if `vals-claude` fails and session remains active past `19:10 CST`.
  - `personal-claude` (`clauded`): On **Claude hold** — strictly excluded (`0` calls).

## Completed Steps

1. Synced `~/agent-sync` under `lockf`, fetched `~/agents-config` `origin/main` read-only, fetched `~/putnam-axiom` (`0c4e988`), verified `29 GiB` free on `/System/Volumes/Data` and `50 passed, 1 skipped` in Python 3.12 `pytest`.
2. Created isolated worktree `/Users/brandomiranda/.worktrees/putnam-axiom/exp12-rule43-1228`.
3. Wrote frozen `README.md`, `PROTOCOL.md`, live `results.md`, and `CKPT_exp12_rule43_draft_key_verification.md`.

## Next Exact Resume Command

```bash
cd /Users/brandomiranda/.worktrees/putnam-axiom/exp12-rule43-1228
~/.local/bin/uv run --python ~/.local/bin/python3.12 --with sympy==1.14.0 --with "antlr4-python3-runtime==4.11" --with "math-verify[antlr4_11_0]" --with numpy --with scipy python experiments/12_rule43_cross_family_verification_of_exp11_draft_keys_start_28Dec2026/expt_v1/scripts/build_manifest_and_packets.py
```
