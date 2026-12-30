# Execution brief • 12-30-2026

As of 12-30-2026 run from the repository root with Python 3. Keep every archived failure. Generate only aggregate evidence, signed score changes and identifiers. No solver prompt or key edits. Thinking effort is inapplicable.

```bash
shasum -a 256 -c experiments/15_matched65_key_subset_sensitivity_start_30Dec2026/inputs.sha256
python3 experiments/15_matched65_key_subset_sensitivity_start_30Dec2026/expt_v1/scripts/replay.py
python3 experiments/15_matched65_key_subset_sensitivity_start_30Dec2026/expt_v1/scripts/verify_numbers.py
```
