# Training environment package list (T9)

`pip_freeze_skampere1_venv.txt` is `pip freeze` of the SNAP training environment `/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026/venv` (the venv used by the L and M runs and by A13), copied 13 December 2026. `pip_freeze_note.txt` is the note next to it on SNAP.

- Freeze file written on SNAP: 4 December 2026, 15:59 PT. SHA-256 `b7c5c1e64c021e5cabc2cc00c96acb91cf56c136ecb28dc350f7b5cf9d141b87`. 165 packages.
- Note: "setuptools<80 added 12-04-2026 17:59 (triton needs it)". The freeze was taken at 15:59, before that change, so it does not show the setuptools pin.
- Main versions: torch 2.6.0, transformers 4.51.3, peft 0.15.2, vllm 0.8.5, datasets 2.14.4, accelerate 1.16.0, numpy 2.2.6.
- This is the environment as recorded on 4 December. Later runs (A13, A15) used the same venv or their own; no later freeze was found next to it.
