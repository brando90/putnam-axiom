# Checkpoint — Putnam-AXIOM Lean 4 Gold Reference and Variation Template Audit (`putnam-axiom-lean4-gold-audit`)

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/08_lean4_gold_reference_and_variation_template_audit_start_17Dec2026/CKPT_putnam-axiom-lean4-gold-audit.md>

**TLDR:** Resumable checkpoint for Experiment 08 (`putnam-axiom-lean4-gold-audit`). Foreground Step 0 inventory, `105`-template `2,000`-draw programmatic audit, `32`-item Lean 4.22.0 + Mathlib pilot, and `11` independent dual formalizations (`44` Lean modules total) are complete; autonomous background worker `putnam-axiom-lean4-gold-audit` runs Waves 1–4 across remaining templates and Originals under `expt_v1/cc.md`.

- **Created:** `12-17-2026 11:58:17 CST` (`2026-12-17T17:58:17Z`)
- **Last updated:** `12-17-2026 12:26:15 CST` (`2026-12-17T18:26:15Z`)
- **Coordinator / builder:** `Antigravity` (`Gemini 4 Carbon High`, `Thinking effort: high`)
- **Autonomous background worker:** `tmux` session `putnam-axiom-lean4-gold-audit` on MacBook Air (`~/putnam-axiom`), profile `codex-vals` (`brando@vals.ai` included Pro subscription, `gpt-6.2-astra`, `Thinking effort: high`, `$0.00` API spend)
- **Round-robin picker reading:** `vals-codex` picked (`36.0%` weekly left / `64.0%` used < `80%` ceiling, `20%` reserve, `credits.hasCredits: false`; fallback `personal-codex` at `78.0%` weekly left; `personal-google-agy` skipped at `17.0%` weekly left < `20%` reserve; `stanford-codex` 5h window `0%` left until `2026-12-17T19:13:24Z`)
- **Automation manifest registration:** `brando90/agents-config` `origin/main` commit `e803f62` (`automation/manifest.md` row `putnam-axiom-lean4-gold-audit`)
- **Companion dated Google Doc (Rule 92):** <https://docs.google.com/document/d/17GCMGbj1tHNf34gOgPM-VgZf6vw6lKOTCYIA3T2Cbs4/edit> (in `Agent Sync (human-readable)`)
- **Notifier (Rule 14 & Rule 70):** `expt_v1/scripts/send_run_notice.py` (`To` and `BCC`: `brando.science@gmail.com` via `brandojazz@gmail.com`)

## Completed Steps

1. **Step 0 inventory (`DONE`):** Recorded SHA-256 hashes and counts for `main` (`522` Originals, `100`/`500` `v4` variations), `origin/audit/dataset-key-text-fixes-2026-12-10` (`37` original key edits, `93` variation key edits across `24` templates), `origin/v5-release-05dec` (**`74` unpatched buggy `v4` keys retained in open PR #9!**), `src/variations/putnam*.py` (`105` templates, `5` orphan, `putnam2022.py` excluded), and `PutnamBench` (`295/522` statement overlap, `0/295` proved without `sorry`).
2. **Programmatic multi-seed generator audit (`DONE`):** Tested all `105` templates across `2,000` draws in `expt_v1/data/template_audit_2100.json`; verified `0/24` key-buggy generators in `src/variations/` were patched on any branch.
3. **32-item Lean 4.22.0 + Mathlib pilot + 11 dual formalizations (`DONE`):** `expt_v1/lean/PutnamAxiom/P01..P32.lean` + `Alt_P01..Alt_P11.lean` + `Smoke.lean` (`44` modules) verified via `lean_check.py` (`0` `sorry`, core axioms only) and `32/32` independent `SymPy`/`numeric_check.py` checks; staged proposed fixes in `expt_v1/corrections.json` (`0` bytes modified in `data/`).

## Active / Remaining Work & Exact Next Resume Command

- **Remaining queue (`expt_v1/data/full_work_queue.json`):**
  - Wave 1: remaining `audit_2026-12-10` key-changed variation templates (`8` remaining of `24`) and key-changed Originals (`27` remaining of `37`).
  - Wave 2: remaining `77` active + `5` orphan parameterized functional variation templates.
  - Wave 3: remaining matched-100 Originals.
  - Wave 4: remaining `422` Originals.
- **Stop command:**
  ```bash
  touch ~/putnam-axiom/experiments/08_lean4_gold_reference_and_variation_template_audit_start_17Dec2026/expt_v1/logs/lean_gold_check/STOP
  tmux kill-session -t '=putnam-axiom-lean4-gold-audit'
  ```
- **Exact resume / redispatch command (if session stops or hits `vals-codex` `80%` ceiling):**
  ```bash
  ~/agents-config/scripts/deploy_cc.sh \
    --name putnam-axiom-lean4-gold-audit-v2 \
    --cwd ~/putnam-axiom \
    --prompt-file ~/putnam-axiom/experiments/08_lean4_gold_reference_and_variation_template_audit_start_17Dec2026/expt_v1/cc.md \
    --profile codex-vals \
    --model gpt-6.2-astra \
    --effort high
  ```
