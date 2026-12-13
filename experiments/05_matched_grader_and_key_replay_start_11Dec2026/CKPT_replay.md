# Putnam-AXIOM replay • 12-11-2026

Created 12-11-2026, 14:05 PST. As of 12-11-2026, 14:28 PST, Codex completed the exploratory parser replay for 3,000 slots across 15 archived configurations, including all failed and empty final answers. Thinking effort is configuration-specific in [the manifest](expt_v1/results/manifest.json). The historical replay reproduced all 8,754 archived scores. The broader reference revision requires further adjudication.

**Inputs** are frozen Putnam repository commits 6fba777, 71862a1 and 89dacaf. Reproduction commands are in [README](README.md). The scripts write to experiment-specific paths, with no new inference. For a rerun, use a fresh output directory for both replay scripts and the analysis to preserve these receipts. Per-run charges are $0.

**Handoff** goes to the coordinating Codex session for the paper and written dissertation. It owns independent review, integration and publication. The parser patch targets the proposed grader commit and does not change any benchmark labels.
