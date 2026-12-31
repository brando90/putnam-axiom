# Rule 43 Cross-Family Verification of Experiment 11 Draft Answer Keys and Verified-Key Re-Scoring

**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/12_rule43_cross_family_verification_of_exp11_draft_keys_start_28Dec2026/README.md>

**TLDR:** Audits all `130` draft answer-key edits (`37` Originals + `93` Functional Variations across `24` template groups, plus the `5` Experiment 09 `K2` Original overlay proposals) behind Experiment 11 (`origin/audit/dataset-key-text-fixes-2026-12-10` at `9ce5bf2`, originally drafted by `claude-opus-5-5`) under Trigger Rule 43's strongest cross-family benchmark-reference gate (`gpt-6-astra` at `ultra` effort via `personal-codex` and `claude-fable-5-1` at `max` effort via `clauded-vals` / `clauded-su`, keeping `data/` gold files strictly untouched while any seat or item is pending). Then deterministically re-scores Experiment 11's `15` matched-100 and `7` full-set archived model outputs (`10,154` slot-rows) under strictly verified keys to test whether Experiment 11's headline `10.77 pp -> 0.00 pp` matched-pair variation-drop collapse survives after stripping any unverified or rejected draft key edits.

**How this experiment tests the project goal:** Putnam-AXIOM claims to measure genuine mathematical reasoning rather than memorization via functional variations; verifying whether the `130` draft key edits are mathematically sound settles whether the apparent ~`10–14 pp` frontier Original-vs-Variation reasoning drop on unchanged pairs is a real reasoning deficit or largely an artifact of defective variation answer keys.

## Hypothesis and decision criterion

- **Central uncertainty:** Experiment 11 (`0c4e988`) showed that under `9ce5bf2`'s unreviewed draft keys (`K1`), model rankings stay stable (`Spearman >= 0.9991`) while the median matched-pair Original-minus-Variation drop on the `65` text-unchanged pairs falls from `10.77 pp` to `0.00 pp`. Because `K1` was drafted by `claude-opus-5-5` without strongest opposite-family (`gpt-6-astra` `ultra`) or strongest Anthropic (`claude-fable-5-1` `max`) Trigger Rule 43 verification, it is unknown how many of those `37` Original and `93` Variation key edits are mathematically valid versus defective, and whether restricting strictly to verified edits restores a positive Original-vs-Variation drop.
- **Decision criteria (locked in [`PROTOCOL.md`](PROTOCOL.md)):**
  1. **H12a (Draft-Key Validity):** Measure exact acceptance, convention-caveat, and rejection rates across all `37` Original edits, `93` Variation edits (`24` template groups), and the `64` text-unchanged comparable edits (`19` Original + `45` Variation) with exact Clopper-Pearson 95% confidence intervals (`CP95`).
  2. **H12b (Rank Stability Under Verified Keys):** Model rankings count as stable if `Spearman >= 0.95` on all four panel-splits (`Matched-100 Orig`, `Matched-100 Var`, `Full Orig`, `Full Var`) under strictly verified keys (`K1_strict`, `K1_lenient`, `K1_clean_excl`).
  3. **H12c (Matched-Pair Drop Under Verified Keys):** Test whether the median matched-pair Original-minus-Variation drop remains near zero (`<= 2.0 pp` median, `0/15` models with 95% paired bootstrap lower bound `> 0`) or rebounds materially (`> 2.0 pp` median or `>= 1` frontier model with 95% CI excluding `0`) when unverified/rejected draft edits are reverted (`K1_strict`, `K1_lenient`) or mutually defective slots are excluded (`K1_clean_excl`).

## Structure

```text
experiments/12_rule43_cross_family_verification_of_exp11_draft_keys_start_28Dec2026/
├── README.md                                          # goal, criterion, structure, method, status
├── PROTOCOL.md                                        # frozen before model calls
├── results.md                                         # live result ledger
├── CKPT_exp12_rule43_draft_key_verification.md        # dated resumable checkpoint
└── expt_v1/
    ├── cc.md                                          # runnable execution prompt
    ├── scripts/
    │   ├── build_manifest_and_packets.py              # builds frozen 130+5 manifest & 8 blind packets
    │   ├── run_rule43_batches.py                      # dispatches Codex ultra & probes Fable 5.1 max
    │   └── rescore_verified_keys.py                   # CPU re-scoring under verified key subsets
    ├── data/
    │   ├── manifest_130_draft_key_edits.json          # frozen item manifest + SHA-256 hashes
    │   ├── review_schema.json                         # strict JSON schema for batch verdicts
    │   └── packets/                                   # 8 blind problem+key packets (zero model outputs)
    └── results/
        ├── raw_reviews/                               # raw JSON outputs + session rollout receipts
        ├── rule43_item_ledger.csv                     # 130 K1 + 5 K2 per-item producer/checker ledger
        ├── rule43_summary.json                        # acceptance counts, CP95 intervals, seat status
        ├── verified_rescore_model_summary.csv         # 15-model & 7-model accuracies across key policies
        ├── verified_paired_drop_matched100.json       # paired drop CIs under K0, K1_strict, K1_lenient, K1_clean_excl, K1_draft
        └── RESULTS_rule43_draft_key_verification.md   # canonical reader-facing report
```

## Method

1. Deterministically extract all `37` Original and `93` Variation rows (`24` template groups) whose final `\boxed{...}` key differs between `origin/main` (`0c4e988`) and `origin/audit/dataset-key-text-fixes-2026-12-10` (`9ce5bf2`), plus the `5` Experiment 09 `K2` Original patches, recording deterministic `mv_v2` self-parse checks, `K0`-vs-`K1` `mv_v2` algebraic equivalence checks, `text_same` flags, and historical producer attribution (`claude-opus-5-5`).
2. Freeze `PROTOCOL.md` and `manifest_130_draft_key_edits.json` (`8` blind packets with zero archived model responses or model consensus figures).
3. Run Seat A (`gpt-6-astra`, `Thinking effort: ultra`, via `personal-codex` `codex exec`, `$0.00` cash spend) with Python 3.12 + `sympy` verification across all `8` packets (`130/130` `K1` items + `5/5` `K2` items), capturing raw rollout `turn_context` model/effort receipts.
4. Probe Seat B (`claude-fable-5-1`, `Thinking effort: max`, via `clauded-vals` / `clauded-su` after `18:40 CST` / `19:10 CST` 5-hour window resets; never touching `clauded` personal on hold and never enabling paid API keys). Run all `8` packets on Seat B if subscription-entitled; otherwise record the exact verified CLI blocking receipt and keep Seat B `PENDING` per Hard Rule 8 and Trigger Rule 43.
5. Keep `data/` gold files 100% untouched (`0` bytes modified). Re-score Experiment 11's archived outputs (`10,154` slot-rows) across `K0`, `K1_strict`, `K1_lenient`, `K1_clean_excl`, and `K1_draft` (plus `K2_strict`).

## Offline packet and merge checks

As of 12-31-2026, [the offline verifier](expt_v1/scripts/verify_rule43_offline.py) checks the frozen blind review inputs and receipt-merging logic. Run both commands from the repository root with Git and Python 3.10 or later. The packet audit reads local Git objects, so the data files can stay outside a sparse checkout.

```bash
exp12=experiments/12_rule43_cross_family_verification_of_exp11_draft_keys_start_28Dec2026
python3 -B "$exp12/expt_v1/scripts/verify_rule43_offline.py" --revision 9ae6ed071ce20e52a166efc5ae82c4f3d1467a95
python3 -B "$exp12/expt_v1/scripts/test_verify_rule43_offline.py" -v
```

- **Packet integrity and completeness.** At `9ae6ed071ce20e52a166efc5ae82c4f3d1467a95`, the manifest and review schema matched freeze commit `1377c1a0abbd2b4e3fee63c798f00de593e2568f` by SHA-256. All 8 packet hashes matched the frozen manifest. In packet order, the four original batches contained 10, 9, 9 and 14 decisions, and the four variation batches contained 24, 23, 23 and 23. The hashed rosters covered all 135 decisions once, with 37 original and 93 variation `K1` edits and 5 original `K2` overlays. The verifier reports hashes and counts only.
- **Implementation tests.** The 19 tests exercised packet checks and a merge of 16 synthetic receipts and 270 synthetic verdict rows over 135 invented IDs. All 16 ordered verdict pairs were represented. Strict acceptance requires `ACCEPT` from both seats. Convention-dependent acceptance stays in `ACCEPT_WITH_CONVENTION_CAVEAT`, and either rejection blocks acceptance. Tests cover incomplete seats, a single missing receipt, repeated packets and runs, incorrect models and efforts, and missing, repeated or unexpected decision IDs.
- **Scientific status.** This work produced zero new scientific outcomes. The source tree contains 8 Seat A packet receipt files and 0 Seat B packet receipt files. The [12-31-2026 archived probe receipt](expt_v1/results/raw_reviews/fable51_max_wave4_reprobe_12-31-2026.json) records a usage-credit requirement and 0 packets sent. Thinking effort is `ultra` for Seat A (`gpt-6-astra`), `max` for pending Seat B (`claude-fable-5-1`), and inapplicable for the offline checks. Current entitlement was unverified. The outstanding gate is eligible included-subscription access and 135/135 verified Seat B decisions under the [frozen protocol](PROTOCOL.md).

`merge_receipts(packets, receipts)` is a standalone Python function for the coordinator to use with a trusted roster and normalized receipts. Pass a mapping from the eight packet labels to `PacketSpec` objects with the packet digest and ordered audit IDs. Each receipt carries `seat`, `packet_id`, `packet_sha256`, native `run_id`, `verified_model`, `verified_effort`, `returncode`, `schema_valid`, and ordered `reviews` rows with `audit_id` and `verdict`. The coordinator must derive those fields from verified runtime evidence and bind them to the packet and review content before calling the function. The existing Seat B runner records requested effort, which is insufficient evidence of verified effort. The function returns four disjoint groups keyed by the frozen verdicts after all receipts pass. The historical rescoring entry point remains separate, and no real verdicts were merged in this check.

## Dependencies

- Released datasets on `origin/main` (`0c4e988`): `data/Putnam_AXIOM_Original_v3.json`, `data/Putnam-AXIOM_Variations_v4/test.json`.
- Audit branch draft keys (`9ce5bf2`): `origin/audit/dataset-key-text-fixes-2026-12-10` and `experiments/09_lean4_statement_and_key_verification_522_originals_100_templates_start_17Dec2026/expt_v1/proposals/patches.json`.
- Archived model generations and scorer: `experiments/02_frontier_models_original_vs_variations_nov2026/`, `experiments/03_stair_open_and_gemini4_models_original_vs_variations_start_24Nov2026/`, `experiments/11_old_vs_corrected_key_rescoring_of_archived_outputs_start_20Dec2026/`, and `src/lm_evaluation_harness/tasks/putnam_axiom/utils.py` (`v2.0`).

**Companion Google Doc (12-28-2026):** <https://docs.google.com/document/d/1NeeI1e_hxXlgHIR7XnevfhIgBL_q_AecLArc890Gz-M/edit>

## Status (12-28-2026)

| Step | Thinking effort | Status | Notes |
|---|---|---|---|
| Protocol & 130+5 blind manifest freeze | `n/a (deterministic)` | `Done` | Frozen at `1377c1a` prior to measured calls |
| Seat A: `gpt-6-astra` (`ultra`) audit (`130` `K1` + `5` `K2`) | `ultra` | `Done` | `135/135` (`100%`) `SymPy`/numerically verified via `personal-codex` (`$0.00` spend) |
| Seat B: `claude-fable-5-1` (`max`) audit / preflight | `max` | `Pending` | Live `18:40 CST` post-reset preflight on `vals-claude` & `stanford-claude` returned Hypertext Transfer Protocol (HTTP) 429 credit gate (`fable51_max_preflight_receipt.json`); `clauded` personal untouched on hold |
| Pure-CPU verified-key re-scoring of Exp 11 archive | `n/a (deterministic)` | `Done` | `10,154` slot-rows re-scored across `K0`, `K1_strict`, `K1_lenient`, `K1_clean_excl`, `K1_draft`; `54` total `pytest` tests collected (`53 passed, 1 skipped` locally; `51 passed, 3 skipped` in Continuous Integration without `lm_eval`) |
| Quality Assurance (QA) & Companion Google Doc sync | `high` / `ultra` | `Done` | Companion Google Doc synced; Antigravity (`agy`, `gemini-4-carbon-high`) QA (`expt_v1/qa/agy_qa_12-28-2026/`) reconciled (`7/7` findings fixed) + Exp 11 Codex (`gpt-6-astra` `ultra`) post-fix re-check `MERGE` |
