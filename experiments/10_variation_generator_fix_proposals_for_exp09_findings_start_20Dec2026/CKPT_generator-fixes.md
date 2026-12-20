# Checkpoint: generator-fixes (Experiment 10)

- **Created:** 12-20-2026 00:26 CST. **Last updated:** 12-20-2026 00:45 CST.
- **State:** complete. Patches, oracles and results are in this folder; nothing landed.
- **Re-run:** `uv run --python ~/.local/bin/python3.12 --with numpy --with sympy --with scipy python expt_v1/scripts/apply_patches.py --work /tmp/pa10_work` then `verify_patches.py --pkgroot /tmp/pa10_work --label after --out expt_v1/results/verify_after.json`.
- **Stuck / blocked:** needs Brando's review of the diffs and the Trigger Rule 43 sign-off before any `src/` change.
