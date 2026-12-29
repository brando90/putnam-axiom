# Experiment 12 Live Results: Rule 43 Cross-Family Verification of Experiment 11 Draft Answer Keys

**Status:** COMPLETE (started 12-28-2026 18:10 CST; completed 12-29-2026 14:09 CST)
**Last updated:** 12-29-2026 14:09 CST
**Predicted vs actual time:** predicted `35 mins (± 15 mins)`; actual `31 mins` for all `8` blind Seat A packets + deterministic re-scoring (`18:10`–`18:41 CST`), plus post-QA verification and rebuild.
**Thinking effort:** Seat A `ultra` (`gpt-6-astra` via `personal-codex`, verified in `turn_context`); Seat B `max` (`claude-fable-5-1`, `PENDING`); deterministic central processing unit (CPU) re-scoring `n/a (code)`; archived model thinking efforts reported per model in [`RESULTS_rule43_draft_key_verification.md`](expt_v1/results/RESULTS_rule43_draft_key_verification.md).

| Phase / Metric | Thinking effort | Status | Verified Measurement |
|---|---|---|---|
| Phase 1: Frozen `130` `K1` + `5` `K2` blind manifest | `n/a (code)` | `DONE` | `37` Originals + `93` Variations (`24` template groups) + `5` `K2` patches; `0` model-output leaks |
| Phase 2: Seat A (`gpt-6-astra`, `ultra`) verification | `ultra` | `DONE` | `130/130` `K1` + `5/5` `K2` audited (`130/130` SymPy/numerically checked; `$0.00` spend) |
| Phase 3: Seat B (`claude-fable-5-1`, `max`) check | `max` | `PENDING` | `0/135` items (`clauded` personal untouched on hold; `data/` `0` bytes edited) |
| H12a: All `130` `K1` draft key edits | `ultra` | `DONE` | Strict `ACCEPT`: `64/130` (`49.23%` `[40.36, 58.14]`); Lenient: `91/130` (`70.0%`); Rejected: `39/130` (`30.0%`) |
| H12a: `45` Comparable (`text_same=1`) Variation edits | `ultra` | `DONE` | Strict `ACCEPT`: `32/45` (`71.11%` `[55.69, 83.63]`); Lenient: `41/45` (`91.11%`); Matched-100 Var: `6/9` strict (`8/9` lenient; Orig+Var `6/10` strict) |
| H12b: Rank stability (`K1_strict` / `K1_lenient`) | `n/a (code)` | `DONE` | Spearman `>= 0.9991` (strict) and `>= 0.9991` (lenient) across all `4` panel-splits |
| H12c: Matched-pair drop (`65` unchanged pairs) | `n/a (code)` | `DONE` | Median `10.77 pp` (`K0`) -> `1.54 pp` (`K1_strict`), `0.0 pp` (`K1_lenient`), `0.0 pp` (`K1_clean_excl`, `65` retained unchanged-text pairs), `0.0 pp` (`K1_draft`) |

Canonical report: [`expt_v1/results/RESULTS_rule43_draft_key_verification.md`](expt_v1/results/RESULTS_rule43_draft_key_verification.md). Item ledger: [`expt_v1/results/rule43_item_ledger.csv`](expt_v1/results/rule43_item_ledger.csv).

**Companion Google Doc (12-28-2026):** <https://docs.google.com/document/d/1NeeI1e_hxXlgHIR7XnevfhIgBL_q_AecLArc890Gz-M/edit>

**TLDR-end:** [putnam-axiom: exp12-rule43-draft-key-verification] Blind `gpt-6-astra` (`ultra`) verification of all `130` Experiment 11 `K1` draft key edits accepts `64/130` strictly (`91/130` lenient, `39/130` rejected) and `32/45` comparable variation edits, confirming Experiment 11's matched-pair drop collapse (`10.77 pp` -> `1.54 pp` strict / `0.0 pp` lenient) survives under verified keys while `data/` remains untouched (`claude-fable-5-1` `max` Seat B `PENDING`).
