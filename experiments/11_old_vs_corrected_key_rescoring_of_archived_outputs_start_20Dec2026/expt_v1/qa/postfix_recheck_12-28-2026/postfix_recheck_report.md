**The post-fix results reproduce. All three prior Major findings and four prior Minor findings are resolved.** The Timestamp item remains partially unresolved, and one additional Minor rerun bug was confirmed. Neither affects the committed numerical results.

**Scope:** commit `0c4e988`, **1 model, 1 stage**. Repository content remained unchanged; no network or paid APIs were used.

Artifacts: [full QA report](/tmp/pa_exp11_postfix_qa_1228/postfix_recheck_report.md), [verification script](/tmp/pa_exp11_postfix_qa_1228/verify_exp11_postfix.py), [JSON evidence](/tmp/pa_exp11_postfix_qa_1228/verify_exp11_postfix.json), [document claim ledger](/tmp/pa_exp11_postfix_qa_1228/document_audit.md).

## Verification summary

### Key and text changes

Counts were independently reconstructed from the pinned datasets and K2’s applied proposals.

| Population | Key changed | Both key/text changed | Text changed | Comparable | Changed-key comparable |
|---|---:|---:|---:|---:|---:|
| K1 full originals | 37 | 18 | 75 | 447 | 19 |
| K1 full variations | 93 | 48 | 170 | 330 | 45 |
| K1 matched originals | 7 | 6 | 13 | 87 | 1 |
| K1 matched variations | 19 | 10 | 33 | 67 | 9 |
| K2 full originals | 40 | 19 | 76 | 446 | 21 |

K2’s variation and matched-panel counts equal K1’s. All requested counts are confirmed. **447 original clusters applies to K1; K2 correctly uses 446**, because it additionally excludes `1940_3`.

### Raw scoring and statistical artifacts

- **192 eligible slots directly re-scored** under K0/K1/K2: **576 scorer calls, zero mismatches**. These represent 189 distinct model/item outputs because the panels overlap.
- Coverage includes **all 10 matched changed-comparable items**, **all 64 full K1 items**, and **all 66 full K2 items**. All 15 models are represented.
- **238 additional ineligible slots** correctly retain zero scores.
- All classification flags across **10,154 rows** match independently reconstructed masks.
- Every field in **44 model-summary rows**, **28 cluster-bootstrap rows**, **eight rank records**, **four consensus summaries**, and **150 per-key consensus rows** reproduces.
- All paired-drop fields reproduce, including **60 old/new confidence intervals** across K1/K2.
- Experiment 07 reproduction: **30/30 percentages agree**.
- **578 numeric report-table values** agree. Prose and TeX claims were checked separately; the timestamp exception appears below.
- All **59 model-level thinking-effort cells** are complete and consistent with **8,756 raw records**.

The requested Python 3.12 environment ran offline. Its `antlr4-python3-runtime==4.11` resolves to **4.11.0**, versus the historical protocol’s recorded **4.11.1**; the results nevertheless reproduce.

### Key statistical results

Full variations use **330 comparable rows in 76 template clusters**. The corrected intervals reproduce:

| Model | Thinking effort | Gain, percentage points | Template-cluster 95% interval |
|---|---|---:|---|
| Opus 5.5 | default (unset) | 12.42 | [5.62, 20.24] |
| Qwen2-Math-7B-Instruct | n/a (non-reasoning) | 2.73 | [0.00, 6.27] |

Opus’s two denominators are correctly distinguished: **272/330 → 313/330** across all comparable variations, versus **0/45 → 41/45** among changed-key comparable variations.

Consensus also reproduces:

| Population | Items | Draft wins | Ties | Old wins | Originals unmatched under either key |
|---|---:|---:|---:|---:|---:|
| Matched K1 | 10 | 8 | 2 | 0 | 1 |
| Matched K2 | 10 | 8 | 2 | 0 | 1 |
| Full K1 | 64 | 50 | 14 | 0 | 9 |
| Full K2 | 66 | 50 | 15 | 1 | 10 |

Both draft conditions retain **65/100 pairs**. The across-model median drop reproduces as **10.77 → 0.0 percentage points**. Exactly five models have degenerate **[0,0]** intervals, and none has a positive lower endpoint.

Spearman values reproduce as **1.0, 0.9991, 1.0, 1.0**, meeting the stated **≥0.95** criterion. The matched-variation ordering change breaks an old tie; it is not a strict reversal.

## Disposition of the eight prior findings

| Finding | Disposition | Verified evidence |
|---|---|---|
| **Major 1: gain denominator** | **Resolved** | Report distinguishes the 330-slot accuracy gain from passes among 45 changed-key slots. |
| **Major 2: mixed consensus populations** | **Resolved** | Separate K1/K2 masks yield 10/10 matched and 64/66 full items. K2’s `1947_12` old-key win is explicitly reported and directly reproduced. |
| **Major 3: correlated-row bootstrap** | **Resolved** | Full-panel reporting prioritizes the template-cluster intervals. All endpoints reproduce; Qwen’s lower bound is zero. |
| **Minor 1: “erase” and zero-width intervals** | **Resolved** | Five degenerate cases are named; the report denies that these prove equivalence and states that the median has no confidence interval. |
| **Minor 2: snapshot/ranking descriptions** | **Resolved** | Matched snapshot 1 is distinguished from full snapshots 1–5; tie breaking replaces the “swap” claim. |
| **Minor 3: unsupported upper bound** | **Resolved** | Changes are explicitly conditional on comparable slots, neither upper nor lower benchmark bounds. |
| **Minor 4: excluded-score description** | **Resolved** | Stored excluded-row scores are disclosed, and independently verified aggregation masks exclude them. |
| **Timestamp** | **Partially resolved** | The revised duration arithmetic is coherent, but actual runtime remains unverified and the revision timestamp remains inconsistent. |

The scientific framing is appropriately limited to **sensitivity analysis on unreviewed draft keys**. Selection of 65 retained pairs, possible model-informed key edits, and the limits of bootstrap uncertainty are disclosed. No substantive residual denominator error or statistical overclaim was found.

## Residual findings

**Blocker: 0. Major: 0. Minor: 2.**

### Minor — Revision timestamp remains inconsistent

Locations: [PROTOCOL.md:12](/Users/brandomiranda/putnam-axiom/experiments/11_old_vs_corrected_key_rescoring_of_archived_outputs_start_20Dec2026/PROTOCOL.md:12) and [results.md:3](/Users/brandomiranda/putnam-axiom/experiments/11_old_vs_corrected_key_rescoring_of_archived_outputs_start_20Dec2026/results.md:3).

Both claim revision at **12-20-2026 21:05 CST**, but local author and committer timestamps are:

- Fix commit `0c30147`: **20:40:16 CST**.
- Target commit `0c4e988`: **20:43:16 CST**.

The claimed revision is **24m44s after the fix commit** and **21m44s after the target commit**. These records cannot establish the true revision time. Likewise, no execution receipt independently establishes the claimed 19-minute scoring duration.

### Minor — Standalone analysis rerun erases draft-key strings

Location: [analyze_consensus_and_clusters.py:40](/Users/brandomiranda/putnam-axiom/experiments/11_old_vs_corrected_key_rescoring_of_archived_outputs_start_20Dec2026/expt_v1/scripts/analyze_consensus_and_clusters.py:40), with the input read at **line 21** and output schema at **lines 51–54**.

The script reads legacy `K1_key`/`K2_key` fields, but the committed CSV already uses `draft_key`. A scratch-only standalone rerun reproduced:

- Nonempty draft-key strings: **150 → 0**.
- Exit status: **0**.
- Numeric rows: **unchanged**.
- Original repository CSV: still **150/150 populated**.

A full scoring-then-analysis run avoids this because it recreates the legacy input. This is a reproducibility bug in repeat execution, not an error in the committed results. [Reproduction evidence](/tmp/pa_exp11_postfix_qa_1228/consensus_rerun_sandbox/evidence.json).

## What could not be checked

- Mathematical validity and independent provenance of every draft key.
- Every eligible raw score; direct scoring was sampled, while classifications and aggregation were exhaustive. Secondary `em_v2` scores were not independently replayed.
- Historical runtime or billing.
- Remote GitHub/Drive contents under the offline constraint.
- Compiled PDF layout; the requested TeX source was audited.

**TLDR-end:** [Putnam-AXIOM: Experiment 11 post-fix Light QA] Numerical results reproduce; all seven numbered prior findings are resolved. Two nonblocking Minor issues remain, including the partially unresolved Timestamp item.

VERDICT: MERGE