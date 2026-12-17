# Experiment 08 Live Results — Lean 4 + Mathlib Gold Reference & Variation Template Audit

**Pilot stopped, 12-17-2026.** The [corrected report](pilot_repair/REPORT.md) and [32-row ledger](pilot_repair/results.csv) supersede the old full-pass claim. Ten records have proofs under the documented readings, 18 disagree, one remains unproved and three could not be formalized as written. Check 4 failed. Experiment 08 stopped without expanding the pilot or editing the dataset.

The [independent replay](pilot_repair/logs/lean_gold_check/independent_replay_12-17-2026.json) from GitHub commit `43d92ef` returned exit 0 for all 32 primary Lean files, both groups of fresh statements and the linked zero-function check.
The combined second-statement file for variations timed out on its first check at 180 seconds. We replayed that file unchanged with a 360-second limit and retained both outcomes.
All ten positive records rejected their wrong answers and agreed with the independent check.
P02 and P08 depend on how ambiguous names are read. P07 covers the specified region without proving it is the unique bounded component.
The 11 second statements were drafted with Claude Opus 5.5 at high thinking effort. The replay was deterministic, with thinking effort n/a.

Fourteen of the 22 explicit templates disagreed with the comparator in each of the sample, edge and frozen groups.
The generator inputs include ambiguous names, impossible constraints and an unbounded request. Enclosed area and general polygon proofs remain incomplete.
The [18 proposed corrections](pilot_repair/corrections.json) are for review only. The sections below preserve the earlier run history.

## Resume validation — As of 12-17-2026 12:49:24 CST

**Status: BLOCKED — pilot faithfulness gate failed; full-corpus run incomplete.**
Deployment `deploy_34e33ccc148b4738b2035ece4e174a5d`; actual Codex model `gpt-6-astra`, **Thinking effort: high**, read from this session's turn context. The older `gpt-6.2-astra` worker description was a planned configuration, not evidence of the actual model.

The existing library builds, but this does not establish faithful benchmark verification. `P04_Var_1947_2` assumes a positive anchor and proves a proposed function satisfies an equation; it omits continuity in its specification and does not prove uniqueness. The original problem permits the continuous zero function. A new Lean 4.22.0 module, `Resume_1947_2_Zero.lean`, proves that function satisfies the exact functional equation and refutes the unqualified gold formula at zero. All four declarations pass `lean_check.py` with only core axioms. SymPy 1.14.0 independently checks one exact counterexample (zero invalid/skipped). Both systems totalize 0^0 as 1; the source solution instead calls it undefined. This exception was already acknowledged in the source solution and is not claimed as a novel mathematical discovery.

The previous 32/32 faithful-PROVED headline is withdrawn pending statement repair and reassessment. Historical compilation receipts and row statuses are preserved; `faithfulness_gate` prevents interpreting those compilation statuses as full acceptance. Other inspected reductions, including `P10_Var_1965_A5`'s binomial-sum definition instead of an explicit count of valid permutations, need a proved bridge before certification. No claim is made that all other pilot items fail.

The ledger has 33 rows: 32 inherited plus one original counterexample. No batch of ten new wave items completed. The frozen denominator remains 105 template + 522 original cells; unattempted cells remain pending, not fabricated as FORMALIZED_UNPROVED or UNFORMALIZABLE. This is an error/partial exit under runbook exit handling, not corpus completion or quota exhaustion. Weekly usage at preflight was 64%, below the 80% ceiling. No released data or generator was edited, and no paid model API calls were made.

**Evidence:** `expt_v1/logs/lean_gold_check/resume_1947_2_zero_receipt.json`, `resume_1947_2_zero_numeric.json`; command `uv run --python ~/.local/bin/python3.12 --with sympy==1.14.0 python expt_v1/scripts/check_zero_function.py`. Reproduce Lean via the checkpoint command. Deterministic full build succeeded; compilation is distinct from statement faithfulness. No statistical extrapolation is made from this single exact counterexample.

**Recovery:** fix the pilot's omitted cases and missing mathematical bridges before using its rows as a skip list; keep draft reference changes staged until the required two-family acceptance. Then resume the original wave order with per-item 600-second/five-cycle limits and fresh stop/meter checks. The companion Doc connector returned HTTP 403 permission denied; this dated section is the pending sync payload.

## Historical record (superseded acceptance and active-worker claims)

**Status:** RUNNING (foreground 32-item pilot + 11 dual formalizations + 105-template programmatic audit COMPLETE; autonomous background Waves 1–4 active)
**Started:** 12-17-2026 11:58:17 CST
**Last updated:** 12-17-2026 12:42:27 CST
**Foreground wall-clock (Hard Rule 4):** Predicted `25 ± 10 mins`; actual foreground build + `44`-module Lean 4.22.0 library verification `46 mins` (`11:58`–`12:44 CST`; +11 mins beyond upper band due to multi-module Mathlib `.olean` build and tactic repairs).
**Foreground builder model & thinking effort:** `Gemini 4 Carbon (High)` (`Thinking effort: high`)
**Autonomous background worker model & thinking effort:** `gpt-6.2-astra` via `codex-vals` (`Thinking effort: high`; Tier-0 included subscription, `36%` weekly left / `64%` used at launch, `$0.00` API spend)
**Companion dated Google Doc (Rule 92):** <https://docs.google.com/document/d/17GCMGbj1tHNf34gOgPM-VgZf6vw6lKOTCYIA3T2Cbs4/edit> (in `Agent Sync (human-readable)`)

## Phase Status & Headline Counts

| Phase | Thinking effort | Completed / Total | Verified Outcome |
|---|---|---:|---|
| Step 0: Dataset, cross-branch & PutnamBench inventory | `high` | `1 / 1` (`DONE`) | `522` Originals, `500` `v4` variations, `105` Python templates (`5` orphan, `putnam2022.py` excluded), `295/522` PutnamBench statement overlap (`0/295` proved in PutnamBench), **`74` unpatched buggy keys found in `v5-release-05dec` (PR #9)** |
| Step 2a: Programmatic multi-seed audit of `src/variations/` | `high` | `105 / 105` (`2,000` draws, `DONE`) | `0/24` key-buggy Python generator templates patched on any branch; novel vacuity (`1947_10`), bound-inversion (`1966_A2`), and lattice-hop (`2021_A1`) bugs caught |
| Step 1 & 2b: Stratified Lean 4.22.0 + Mathlib Pilot | `high` | `32 / 32` (`DONE`) | **`32/32` (`100.0%`) `PROVED`** (`0 sorry`, core axioms only, `32/32` negative controls proved, `32/32` `SymPy`/`numeric_check.py` agree; `24/32` canonical `main` keys refuted as `DISAGREES`) |
| Step 1e: Independent Dual-Formalization Check (`>= 1/3`) | `high` | `11 / 11` (`DONE`) | **`11/11` (`100.0%`) `PASSED`** (`Alt_P01`–`Alt_P11` accept gold & reject wrong answer; total `44/44` Lean modules pass `lean_check.py`) |
| Step 3: Autonomous Full-Corpus Waves 1–4 (`tmux`) | `high` | `32 / 627` (`IN PROGRESS`) | Queued `85` remaining templates + `507` remaining Originals in batches of `10` (`600 s`/item cap, `80%` weekly meter stop) |

## Canonical Artifacts

- Reader report: [`expt_v1/REPORT.md`](expt_v1/REPORT.md) and [`expt_v1/results/RESULTS_lean4_gold_reference_audit.md`](expt_v1/results/RESULTS_lean4_gold_reference_audit.md)
- Per-item CSV ledger: [`expt_v1/results/results.csv`](expt_v1/results/results.csv)
- Staged dataset & generator corrections (`0` edits to `data/`): [`expt_v1/corrections.json`](expt_v1/corrections.json)
- Standalone Lean 4.22.0 + Mathlib project & build script: [`expt_v1/lean/`](expt_v1/lean/) (`expt_v1/lean/build_all.sh`)
- Companion dated Google Doc: <https://docs.google.com/document/d/17GCMGbj1tHNf34gOgPM-VgZf6vw6lKOTCYIA3T2Cbs4/edit>
- Combined technical report PDF: [`../../paper_latex_and_notes/mega_tech_report/mega_tech_report.pdf`](../../paper_latex_and_notes/mega_tech_report/mega_tech_report.pdf)
- Raw `lean_check.py` axiom receipts & timestamped logs: [`expt_v1/logs/lean_gold_check/`](expt_v1/logs/lean_gold_check/)

**TLDR-end:** [putnam-axiom: lean4-gold-audit] Proved `32/32` stratified Putnam-AXIOM pilot items and `11/11` dual formalizations in Lean 4.22.0 + Mathlib (`24/32` = `75.0%` targeted `main` keys formally refuted as `DISAGREES`, `24` unpatched Python generators and `74` unpatched `v5` PR #9 keys staged in `corrections.json`), with autonomous Waves 1–4 active.

**TLDR-end:** [putnam-axiom: lean4-gold-audit] Partial: pilot faithfulness failed; one additional original counterexample checked; Waves 1–4 remain incomplete.
