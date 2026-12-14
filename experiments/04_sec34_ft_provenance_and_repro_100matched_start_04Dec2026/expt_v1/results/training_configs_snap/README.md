# Training configs of the L and M runs, copied from SNAP (T5)

Copied 13 December 2026 (about 22:30 PT) from `skampere1:/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026/runs/<run>/resolved_config.json`, byte for byte. These files are written by `train_sft.py` when a run starts and record the resolved settings, including the training seed.

| Run | File | Training seed | Model | Loss |
|---|---|---|---|---|
| L, 10 fixed epochs (not a headline run) | `train_L_resolved_config.json` | 0 | 7B | full text |
| 7B L, stop rule (headline) | `train_LC_resolved_config.json` | 0 | 7B | full text |
| 14B L, stop rule (headline) | `train_LC_14B_resolved_config.json` | 0 | 14B | full text |
| 1.5B L, stop rule | `train_LC_15B_resolved_config.json` | 0 | 1.5B | full text |
| M, 10 fixed epochs (not a headline run) | `train_M_resolved_config.json` | 0 | 7B | prompt-masked |
| 7B M, stop rule (headline) | `train_MC_resolved_config.json` | 0 | 7B | prompt-masked |

SHA-256:

```
59957d7e2a67a6337fad43f3608589e26b13db71975c42442e7e40696732cd92  train_L_resolved_config.json
c8a759f3df536f9ce1f42259f170cf0d890f5848d2af5e6e2adab633a8b09a0a  train_LC_resolved_config.json
88fd60810eaf78dcc4ca10dbae01844d9266df3525c1e8468318770de01ef056  train_LC_14B_resolved_config.json
e8607085bc0bcf3d4a43eeed7403703f863164a09c8171100bcf85d3831f0719  train_LC_15B_resolved_config.json
f762feb601def85097dfe3bc4e4ff14aae40d33ad80dca3bb18d2c4447733080  train_M_resolved_config.json
0d1f79f4db3507571af4c280b378702bbe0628542c356972a2896add22d6a2db  train_MC_resolved_config.json
```

Reading: every L and M run used training seed 0, which is the `train_sft.py` default and matches `PREREG_snap_run_04Dec2026.md` ("Training seed 0"). The A09 and A13 runs on the same node record seed 42 (checked on SNAP, not copied here). So `check-log.md` (T2) and `REPRODUCTION.md` on main, which say every fine-tuning run used seed 42, are wrong for the L and M runs. Those two files are not edited here. The seed value does not change any result; each run still has a single training seed.
