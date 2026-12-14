# A10 arm P (Eric pinned Apr 2025 pipeline, merged fp16, per-request seeds, 3 seeds x (100 originals + 5 variation sets)), paired bootstrap over 100 problem slots (10,000 draws, seed 0), 2026-12-05 11:56 PST

Source files: results/a10/{ck800,L14-conv,base14B,base7B-rs,L-conv-rs,M-conv-rs}__P.jsonl.gz (clean, atomic writes). Script: expt_v1/scripts/a10_pair.py. Variations shown all-items and leak-excluded (PREREG_NOTE_D3).

- ck800 vs base14B (P; rows 1800/1800) | originals 14.3 vs 9.3: +5.0 [-1.0, +11.0] | variations all 8.8 vs 8.7: +0.1 [-3.8, +3.8] | variations leak-excl 8.8 vs 8.7: +0.1 [-3.8, +3.8] | gap all +4.9 [-2.1, +11.7] | gap leak-excl +4.9 [-2.1, +12.1]
- L14-conv vs base14B (P; rows 1800/1800) | originals 25.0 vs 9.3: +15.7 [+9.0, +22.7] | variations all 9.3 vs 8.7: +0.7 [-3.6, +4.6] | variations leak-excl 9.3 vs 8.7: +0.7 [-3.6, +4.6] | gap all +15.0 [+7.1, +23.1] | gap leak-excl +15.0 [+7.2, +23.1]
- ck800 vs base7B-rs (P; rows 1800/1800) | originals 14.3 vs 14.7: -0.3 [-5.7, +5.3] | variations all 8.8 vs 13.3: -4.5 [-8.1, -1.3] | variations leak-excl 8.8 vs 13.3: -4.5 [-8.1, -1.4] | gap all +4.2 [-2.2, +10.9] | gap leak-excl +4.2 [-2.2, +10.9]
- L-conv-rs vs base7B-rs (P; rows 1800/1800) | originals 11.3 vs 14.7: -3.3 [-9.0, +2.3] | variations all 12.5 vs 13.3: -0.9 [-4.9, +3.3] | variations leak-excl 12.4 vs 13.3: -0.9 [-5.1, +3.1] | gap all -2.5 [-9.5, +4.5] | gap leak-excl -2.4 [-9.3, +4.5]
- M-conv-rs vs base7B-rs (P; rows 1800/1800) | originals 15.0 vs 14.7: +0.3 [-5.7, +6.3] | variations all 10.7 vs 13.3: -2.7 [-6.7, +1.2] | variations leak-excl 10.7 vs 13.3: -2.7 [-6.7, +1.2] | gap all +3.0 [-4.1, +10.5] | gap leak-excl +3.0 [-4.2, +10.3]
- base14B vs base7B-rs (P; rows 1800/1800) | originals 9.3 vs 14.7: -5.3 [-9.7, -1.0] | variations all 8.7 vs 13.3: -4.7 [-8.1, -1.4] | variations leak-excl 8.7 vs 13.3: -4.7 [-8.1, -1.4] | gap all -0.7 [-6.3, +4.8] | gap leak-excl -0.6 [-6.3, +4.9]
