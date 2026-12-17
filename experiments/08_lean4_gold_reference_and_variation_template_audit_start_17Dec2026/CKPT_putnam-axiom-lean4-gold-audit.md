# Checkpoint — Putnam-AXIOM Lean 4 Gold Reference and Variation Template Audit (`putnam-axiom-lean4-gold-audit`)

**Pilot stopped, 12-17-2026.** The [corrected report](pilot_repair/REPORT.md) and [32-row ledger](pilot_repair/results.csv) supersede the old full-pass claim. Ten records have proofs under the documented readings, 18 disagree, one remains unproved and three could not be formalized as written. Check 4 failed. Experiment 08 stopped without expanding the pilot or editing the dataset.

Use the [pilot checkpoint](pilot_repair/CKPT_pilot.md) and [independent replay](pilot_repair/logs/lean_gold_check/independent_replay_12-17-2026.json). Thinking effort was n/a for the deterministic rebuild. The rest of this file records the original job only.

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/08_lean4_gold_reference_and_variation_template_audit_start_17Dec2026/CKPT_putnam-axiom-lean4-gold-audit.md>

## Original job history

**Earlier status.** Partial/error exit: existing Lean modules compile, but the pilot faithfulness gate failed on an omitted zero-function case. One new counterexample is checked; full-corpus Waves 1–4 are incomplete. Historical launch details below are superseded by the resume validation section.

- **Created:** `12-17-2026 11:58:17 CST` (`2026-12-17T17:58:17Z`)
- **Last updated:** `12-17-2026 12:50:47 CST`
- **Coordinator / builder:** `Antigravity` (`Gemini 4 Carbon High`, `Thinking effort: high`)
- **Autonomous background worker:** `tmux` session `putnam-axiom-lean4-gold-audit` on MacBook Air (`~/putnam-axiom`), profile `codex-vals` (`brando@vals.ai` included Pro subscription, `gpt-6.2-astra`, `Thinking effort: high`, `$0.00` API spend)
- **Round-robin picker reading:** `vals-codex` picked (`36.0%` weekly left / `64.0%` used < `80%` ceiling, `20%` reserve, `credits.hasCredits: false`; fallback `personal-codex` at `78.0%` weekly left; `personal-google-agy` skipped at `17.0%` weekly left < `20%` reserve; `stanford-codex` 5h window `0%` left until `2026-12-17T19:13:24Z`)
- **Automation manifest registration:** `brando90/agents-config` `origin/main` commit `e803f62` (`automation/manifest.md` row `putnam-axiom-lean4-gold-audit`)
- **Companion dated Google Doc (Rule 92):** <https://docs.google.com/document/d/17GCMGbj1tHNf34gOgPM-VgZf6vw6lKOTCYIA3T2Cbs4/edit> (in `Agent Sync (human-readable)`)
- **Notifier (Rule 14 & Rule 70):** `expt_v1/scripts/send_run_notice.py` (`To` and `BCC`: `brando.science@gmail.com` via `brandojazz@gmail.com`)

## Resume validation — As of 12-17-2026 12:49:24 CST

**Status: BLOCKED — pilot faithfulness gate failed; full-corpus run incomplete.**
Deployment `deploy_34e33ccc148b4738b2035ece4e174a5d`; actual Codex model `gpt-6-astra`, **Thinking effort: high**, read from this session's turn context. The older `gpt-6.2-astra` worker description was a planned configuration, not evidence of the actual model.

The existing library builds, but this does not establish faithful benchmark verification. `P04_Var_1947_2` assumes a positive anchor and proves a proposed function satisfies an equation; it omits continuity in its specification and does not prove uniqueness. The original problem permits the continuous zero function. A new Lean 4.22.0 module, `Resume_1947_2_Zero.lean`, proves that function satisfies the exact functional equation and refutes the unqualified gold formula at zero. All four declarations pass `lean_check.py` with only core axioms. SymPy 1.14.0 independently checks one exact counterexample (zero invalid/skipped). Both systems totalize 0^0 as 1; the source solution instead calls it undefined. This exception was already acknowledged in the source solution and is not claimed as a novel mathematical discovery.

The previous 32/32 faithful-PROVED headline is withdrawn pending statement repair and reassessment. Historical compilation receipts and row statuses are preserved; `faithfulness_gate` prevents interpreting those compilation statuses as full acceptance. Other inspected reductions, including `P10_Var_1965_A5`'s binomial-sum definition instead of an explicit count of valid permutations, need a proved bridge before certification. No claim is made that all other pilot items fail.

The ledger has 33 rows: 32 inherited plus one original counterexample. No batch of ten new wave items completed. The frozen denominator remains 105 template + 522 original cells; unattempted cells remain pending, not fabricated as FORMALIZED_UNPROVED or UNFORMALIZABLE. This is an error/partial exit under runbook exit handling, not corpus completion or quota exhaustion. Weekly usage at preflight was 64%, below the 80% ceiling. No released data or generator was edited, and no paid model API calls were made.

**Evidence:** `expt_v1/logs/lean_gold_check/resume_1947_2_zero_receipt.json`, `resume_1947_2_zero_numeric.json`; command `uv run --python ~/.local/bin/python3.12 --with sympy==1.14.0 python expt_v1/scripts/check_zero_function.py`. Reproduce Lean via the checkpoint command. Deterministic full build succeeded; compilation is distinct from statement faithfulness. No statistical extrapolation is made from this single exact counterexample.

**Recovery:** fix the pilot's omitted cases and missing mathematical bridges before using its rows as a skip list; keep draft reference changes staged until the required two-family acceptance. Then resume the original wave order with per-item 600-second/five-cycle limits and fresh stop/meter checks. The companion Doc connector returned HTTP 403 permission denied; this dated section is the pending sync payload.

## Exact recovery commands

```bash
cd ~/putnam-axiom/experiments/08_lean4_gold_reference_and_variation_template_audit_start_17Dec2026
python3 ~/.agents/skills/proof-lean-numeric/scripts/lean_check.py --project expt_v1/lean --file PutnamAxiom/Resume_1947_2_Zero.lean --decl PutnamAxiom.Resume_1947_2_Zero.witness --decl PutnamAxiom.Resume_1947_2_Zero.neg_control --decl PutnamAxiom.Resume_1947_2_Zero.refutes_unqualified_gold --timeout 120
```

Next: repair/reassess pilot specifications, preserve raw receipts, then read `expt_v1/cc.md` and resume waves. Do not blindly use the old launch command below: it names a different model and restarts without resolving the failed gate. No replacement worker launched by this deployment.

**Brando to-do:** none required for local recovery; companion Doc sync remains pending access.

## Log

12-17-2026 12:50:47 CST -- Evidence pushed at 6cb07f8; full build and 4/4 tests passed; SMTP accepted [RUN DONE] partial at 12:50:24 CST (email_receipt_run_done_partial.json). Companion Doc remains unsynced (403).

12-17-2026 12:49:24 CST -- Existing library compiled; zero-function counterexample verified; pilot faithfulness gate failed; checkpoint preserved for repair.

## Historical checkpoint (superseded active-worker and acceptance claims)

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
