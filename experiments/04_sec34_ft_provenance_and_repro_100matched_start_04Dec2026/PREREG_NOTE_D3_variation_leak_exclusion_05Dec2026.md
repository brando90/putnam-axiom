# PREREG NOTE (D3): leaked variation items, reported both ways (12-05-2026, 11:12 PT)

Grok Bot for Brando. Approved by Brando via the parent agent at 11:10 PT. Written and committed BEFORE any leak-excluded number is computed.

## Finding
The ml-training-recipe check D3 (leakage) failed. Found 12-05-2026 at about 11:08 PT.

Three items in the published variation dataset (`Putnam-AXIOM_Variations_v4/test.json`, which is also used by Eric's pipeline and the
harness) are byte-identical to their own original problem. Those originals are in the fine-tuning data (`Putnam_AXIOM_Original_v3.json`).

| variation set | item | type field |
|---|---|---|
| 1 | 1970_A6 | variable |
| 2 | 1938_11 | variable |
| 5 | 1939_6_i | variable |

Sets 3 and 4 are clean. For these three slots the "variation" is a training item, which can only inflate fine-tuned models' variation
scores. At most 1 point on that set, and about 0.6 points averaged over 5 sets.

## Deviation (disclosed)
- Every variation number (A10, A11, A12, A13 and the existing results) is reported BOTH ways:
  - (1) all items, as preregistered;
  - (2) leak-excluded: the three item x set cells dropped, and the per-problem mean taken over the remaining cells.
- A problem slot left with no cells (single-set arms, e.g. Hpost set 1 for 1970_A6) is dropped from the paired bootstrap for both
  models.
- Decision rules (R2, C1 to C3, A12-R1/R2, the A13 verdict) are evaluated both ways. If the two disagree, both are reported, and the
  preregistered all-items reading stays primary.
- Originals are unaffected.
- Implementation: `expt_v1/scripts/leak.py` matches by exact problem text (strip) against the training file and asserts exactly these
  3 items. Rows are matched in A10 by sha1(problem)[:12] plus set, and in snap_eval rows by id plus snapshot.
