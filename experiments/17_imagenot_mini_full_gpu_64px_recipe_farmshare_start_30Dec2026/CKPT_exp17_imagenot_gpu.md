# Checkpoint: Experiment 17 — ImageNot-mini full GPU recipe

- **Created:** 12-30-2026 · **Last updated:** 12-31-2026
- **Task owner:** ultimate_brando9 (Brando's assistant), asked by Brando Miranda on 12-30-2026 ("Do them yes, later, we have time eg January 8th icml opens the submission. But I do want everything.")
- **Current state:** `9-architecture run COMPLETE (54/54). googlenet addendum (job 2320065, 6 runs) pending.`
- **Thinking effort:** `n/a (code)`

## Route (why FarmShare)
Sherlock `gpu` allows 100 submitted jobs per user and Brando's own jobs fill it; holding jobs does not free submit slots, so no Sherlock job was held, changed or cancelled. Sherlock `dev` slices are 6 GB and ran out of memory. FarmShare `gpu` (L40S) was used instead (Brando, 12-30-2026: "Farm share, Sherlock could work! Go"). SNAP was not used (lab complaint about GPU use). FarmShare home quota is full, so work lives in `/scratch/users/brando9/at4628` (not backed up).

## Completed
- Data rebuilt on FarmShare (job 2310940), hashes equal Sherlock's.
- Array 2310947: 27/27 tasks COMPLETED, 54 result files, packed with `pack_results.py`, analysed with `aggregate_rank.py`.

## Addendum done (12-31-2026 20:05)
Job 2320065 finished (6/6 COMPLETED); bundle_gpu10 analysed: tau-b 0.911 [0.778, 0.956]; results.md updated.

## (historical) Next resume action
When job 2320065 (array 28-30, manifest lines 55-60, googlenet x 2 datasets x 3 seeds) finishes: repack `results` on FarmShare as `bundle_gpu10`, analyse with 10 architectures, add the addendum to `results.md`, update the Doc.
