# Experiment 08 Live Results — Lean 4 + Mathlib Gold Reference & Variation Template Audit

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
