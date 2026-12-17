# Folder 08 — PROTOCOL (LOCKED before any expensive run)

This file freezes the protocol before any LLM-budget-spending run begins. It is written PRIOR to seeing any results. Any deviation observed during execution is documented in `expt_v1/REPORT.md` → "Open questions for Brando", not by editing this file.

## Scientific question (locked)

Are the gold reference answers in Putnam-AXIOM — across the `522` Original problems (`data/Putnam_AXIOM_Original_v3.json`), the `100` active functional variation templates (`500` instances in `data/Putnam-AXIOM_Variations_v4/test.json`, plus `5` orphan templates in `src/variations/putnam*.py`), and the pending Yuval Gerber / December 2026 draft patches (`origin/audit/dataset-key-text-fixes-2026-12-10` and `origin/v5-release-05dec`) — mathematically correct for the exact stated problems, and do the parameterized functional variation generators (`src/variations/putnam*.py`) emit answers matching a Lean 4 + Mathlib machine-checked function of their template parameters?

**Operational pass/fail criterion:**
- Every evaluated problem or parameterized variation template receives exactly one mutually exclusive status:
  - `PROVED`: Lean 4 (`leanprover/lean4:v4.22.0` + Mathlib `v4.22.0`) compiles a faithful theorem statement, non-vacuity witness theorem, and proof for the gold answer (`0 sorry`, `0 admit`, only core axioms `propext`, `Classical.choice`, `Quot.sound` verified by `lean_check.py`), every negative control (pre-fix buggy key where available and/or perturbed/swapped-variable wrong answer) is strictly rejected (`theorem neg_control : ¬ ProblemSpec wrong_ans` proved in Lean 4 or rejected by compilation check), and an independent symbolic/numeric check (`SymPy` / exact arithmetic / `numeric_check.py`) agrees.
  - `FORMALIZED_UNPROVED`: Faithful Lean 4 statement compiles and negative/numeric checks agree, but no complete proof compiles within the per-problem budget. Never counted or called verified.
  - `DISAGREES`: Lean 4 proof of a distinct answer (with `¬ ProblemSpec gold_ans`) and/or independent exact symbolic/numeric counterexample contradicts the stored gold answer (tracked separately against canonical `main` `v3`/`v4`, `audit_2026-12-10` `v4.1`, `v5-release-05dec`, and live `src/variations/putnam*.py` outputs). Every `DISAGREES` item is recorded in `expt_v1/corrections.json` without modifying `data/`.
  - `UNFORMALIZABLE`: Problem statement as written is ill-posed, ambiguous, or lacks an objective mathematical specification without altering the question text (documented with exact reason).

## Locked parameters

- **Pinned Lean toolchain & library:** `leanprover/lean4:v4.22.0` with `mathlib4` revision `v4.22.0` (`expt_v1/lean/lean-toolchain` and `expt_v1/lean/lake-manifest.json`).
- **Axiom & soundness gate:** `/Users/brandomiranda/.agents/skills/proof-lean-numeric/scripts/lean_check.py` (requires `exit_code == 0`, zero occurrences of `sorry`, `admit`, `sorryAx`, `warn.sorry`, `guard_msgs`, or unnamed `example`, and axioms strictly inside `{propext, Classical.choice, Quot.sound}`).
- **Full corpus manifest:**
  1. **Pilot (`N >= 30` items, foreground milestone):** Stratified across years (`1938`–`2023`), topics (Algebra, Analysis/Calculus, Geometry, Number Theory, Combinatorics, Probability, Linear Algebra), and variation types (`variable`, `constant`, `significant`), explicitly prioritizing Yuval Gerber / `audit_2026-12-10` key-changed variation templates and originals (`1938_3`, `1938_11`, `1938_13`, `1939_2`, `1955_6`, `1970_A5`, `1970_A6`, `1971_B4`, `1975_A4`, `2023_A6`, polygon square-side item, functional-equation exponent item, variable-switching items, etc.).
  2. **Dual-formalization faithfulness check:** A random one-third subset of the pilot (`>= 10` items, fixed seed `20261217`) receives a second independent formalization (`*_alt.lean`) verified to accept the true answer and reject the wrong negative-control answer.
  3. **Parameterized functional variation templates (`105` registered in `src/variations/putnam*.py`: `100` active in `v4`/`v5` + `5` orphan):** Verified once per template as a parameterized function in Lean 4 + tested against `20` random generator draws + edge parameters in Python 3.12 (`2,000+` instances).
  4. **Full Original corpus (`522` problems in `data/Putnam_AXIOM_Original_v3.json`):** Prioritized in waves (`Wave 1`: all `37` audit key-changed originals + all `24` audit key-changed variation templates; `Wave 2`: remaining `76` active + `5` orphan variation templates; `Wave 3`: remaining matched-100 originals; `Wave 4`: remaining `422` originals).
- **Per-problem proof budget:** Maximum `600` seconds wall-clock / `5` compile-repair iterations per problem before recording `FORMALIZED_UNPROVED` and advancing so no single hard Putnam olympiad proof stalls the full-corpus pass.
- **Autonomous background worker budget & stop rules:**
  - Account selection via `round-robin` live native meters (Tier-0 included subscription lanes first, currently `vals-codex` at `36%` weekly left / `64%` used, `credits.hasCredits = false`; `0` API spend, `0` overage/top-ups).
  - Hard weekly meter ceiling: stop launching new batches if weekly usage reaches `80%` (`<= 20%` left), if `STOP` sentinel file `expt_v1/logs/lean_gold_check/STOP` exists, or when all queued waves reach a terminal status (`PROVED`, `FORMALIZED_UNPROVED`, `DISAGREES`, `UNFORMALIZABLE`) or the `12`-hour bounded job window expires.
- **Dataset immutability gate:** `0` bytes modified in `data/Putnam_AXIOM_Original_v3.json` or `data/Putnam-AXIOM_Variations_v4/*.json`. All proposed dataset and `src/variations/` patches go into `expt_v1/corrections.json` (benchmark reference changes require Trigger Rule 43 strongest two-family sign-off before touching `data/`).

## Scale verification (no further normalization)

All counts and rates are reported as raw integer numerators over explicit fixed denominators (`N_pilot`, `100` active templates, `105` registered templates, `500` v4 variation rows, `522` originals) alongside exact Clopper-Pearson 95% confidence intervals where proportions are summarized. No rescaling is applied.

## Verified data layout

- `data/Putnam_AXIOM_Original_v3.json`: JSON array of `522` objects with keys `['id', 'original_problem', 'original_solution', 'problem', 'solution', 'answer_type', 'source', 'type']`; gold key is the final `\boxed{...}` substring of `solution`.
- `data/Putnam-AXIOM_Variations_v4/original.json`: JSON array of `100` matched original objects (`['year', 'id', 'problem', 'solution', 'answer_type']`).
- `data/Putnam-AXIOM_Variations_v4/test.json`: JSON array of `500` variation objects (`['year', 'id', 'problem', 'solution', 'type', 'answer_type', 'variation']`), `5` snapshots per template.
- `src/variations/putnam<YYYY>.py`: Python 3.12 generator modules registering `@putnam_variation(year=..., id_=...)` functions into `PUTNAM_VARIATIONS`.
- `expt_v1/results/results.csv`: One row per evaluated item (`item_id,scope,status,main_key,audit_key,verified_answer,lean_file,lean_decls,axioms,budget_sec,neg_control_result,independent_check_result,dual_formalization_result,notes`).

## Pre-conditions for run

1. Local checkout `~/putnam-axiom` on `main` synced with `origin/main`.
2. `elan` / `lake` / `lean` with `leanprover/lean4:v4.22.0` and pre-built Mathlib `v4.22.0` `.olean` packages linked at `expt_v1/lean/.lake/packages`.
3. Python `3.12` via `/Users/brandomiranda/.local/bin/uv` with `numpy==2.5.5` and `sympy==1.14.0` for PEP 701 generator execution and symbolic verification.
4. Registered row in `~/agents-config/automation/manifest.md` before launching any unattended background worker.

## Estimated wall-clock

- Step 0 inventory + `105`-template `2,100`-instance generator audit: ~2 minutes.
- Step 1 + Step 2 foreground pilot (`30+` Lean 4 theorems + negative controls + `10` dual formalizations + SymPy/numeric verification): ~20 minutes.
- Autonomous background full-corpus waves (`Wave 1`–`Wave 4`): ~6–12 hours bounded unattended run (checkpointing and pushing every batch).

## Pass/fail / abort rules

- **Smoke pass:** `PutnamAxiom/Smoke.lean` passes `lean_check.py` with `outcome == "passed"`, `0` `sorry`, core axioms only, and `neg_control` proved.
- **Pilot validity gate:** Every `PROVED` item MUST pass `lean_check.py`, prove or verify at least one negative control rejecting a wrong/pre-fix answer, and pass an independent Python symbolic/numeric check. Any item where a wrong answer passes the positive specification is immediately flagged as a weak specification and repaired before being counted.
- **Abort / pause triggers:** Touch `expt_v1/logs/lean_gold_check/STOP`, weekly account usage >= `80%`, unexpected credential/git-diff check failure, or `12`-hour job wall-clock bound. All completed and unattempted cells remain in the full denominator.

## Identity / contact crib (verified)

- **Repository:** `brando90/putnam-axiom` (`~/putnam-axiom`, branch `main`).
- **Owner / notification recipient:** Brando Miranda (`brando.science@gmail.com` To and only BCC via `brandojazz@gmail.com` SMTP per `mail` settings).
- **External auditor context:** Yuval Gerber (benchmark audit discussed `12-17-2026`; draft fixes on `origin/audit/dataset-key-text-fixes-2026-12-10`).
