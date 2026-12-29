# Light QA of Experiment 11 (12-20-2026)

**TLDR:** One Codex review (opposite family to the Claude builder) returned DO-NOT-MERGE on the first version for three major reporting and statistics problems; all three, and the four minor findings, are fixed in this version. The scoring, classification and the 65-pair median reproduced. `1 model, 1 stage`; the reviewer did not re-run the fixed version, so the fixes are checked only by my own deterministic reruns.

- **Reviewer:** `codex exec` `gpt-6-astra`, effort `ultra`, as recorded in the session turn context; personal Codex plan (picked by the round-robin picker), no paid API. Files: [light_qa.md](light_qa.md), [prompt.md](prompt.md), its scripts [independent_qa.py](independent_qa.py) and [followup_checks.py](followup_checks.py).
- **Reproduced by the reviewer:** classification of all 10,154 slot rows; 60 sampled slots re-scored (0 mismatches); 44 model summaries and 60 intervals; 486 table cells; Experiment 07 reproduction (0 of 30 mismatches); the 65-pair median.

| Finding | Disposition |
|---|---|
| Major 1: "about 12 pp on key-changed slots" mislabels the denominator (it is all comparable variation slots; key-changed slots go 0 to 41 of 45) | **Fixed** in the report, results and TeX |
| Major 2: consensus counts mixed K1 and K2; "old key never wins" fails for K2 (`1947_12`); "15" and "77" were wrong | **Fixed**: counts recomputed per key set (matched 10 and 10; full 64 and 66; old wins 0 and 1; zero-match originals 9 and 10) in [consensus_by_keyset.json](../../results/consensus_by_keyset.json); "15" and "77" removed |
| Major 3: full-set intervals resampled correlated variation rows independently | **Fixed**: template-cluster bootstrap added ([cluster_bootstrap_full.csv](../../results/cluster_bootstrap_full.csv)); the reviewer's Opus and Qwen intervals reproduce, and Qwen's lower bound moves to 0.0 |
| Minor 1: "erase" overstates; five degenerate [0, 0] intervals | **Fixed** wording; the five models are named |
| Minor 2: "one snapshot-1 draw" true for the matched panel only; "close models swap" is a tie | **Fixed** |
| Minor 3: "upper-end estimate" unsupported | **Removed**; shifts are described as conditional on comparable slots |
| Minor 4: protocol says excluded slots are never re-scored, but the CSV stores numbers for them | **Fixed** wording in PROTOCOL and the report |
| Not established: run-time metadata; 20:40 stamp was in the future | **Fixed** (reconciled 12-28-2026 to actual git commit time `20:40 CST` at `0c30147`; TeX result time `20:25`; fresh post-fix re-check in `../postfix_recheck_12-28-2026/`) |
