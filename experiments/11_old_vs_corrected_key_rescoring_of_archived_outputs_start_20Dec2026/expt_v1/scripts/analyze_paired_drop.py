#!/usr/bin/env python3
"""Paired original-vs-variation drop on the matched-100 pairs, old keys vs draft-corrected keys (reads results/slot_scores.csv).
A pair is used only if BOTH its original and its variation slot are comparable (problem text unchanged) under the key set."""
import csv
import json
import statistics as st
import subprocess
from pathlib import Path

import numpy as np

R = Path(__file__).resolve().parents[1] / "results"
REPO = Path(__file__).resolve().parents[4]
rows = list(csv.DictReader(open(R / "slot_scores.csv")))
vm = json.loads(subprocess.run(["git", "-C", str(REPO), "show", "origin/main:data/Putnam-AXIOM_Variations_v4/test.json"], capture_output=True, text=True, check=True).stdout)
pairs = [(f"O:{vm[i * 5]['year']}_{vm[i * 5]['id']}", f"V:{i * 5:03d}") for i in range(100)]
by = {}
for r in rows:
    if r["panel"] == "A_matched100":
        by[(r["model"], r["key"])] = r
models = sorted({r["model"] for r in rows if r["panel"] == "A_matched100"})
rng = np.random.default_rng(20261220)
out = {"pairs_total": 100}
res = {}
for K in ("K1", "K2"):
    okp = [(o, v) for o, v in pairs if by[(models[0], o)][f"text_same_{K}"] == "1" and by[(models[0], v)][f"text_same_{K}"] == "1"]
    out[f"{K}_pairs_both_comparable"] = len(okp)
    per = []
    for m in models:
        so0 = np.array([int(by[(m, o)]["mv_K0"]) for o, v in okp]); sv0 = np.array([int(by[(m, v)]["mv_K0"]) for o, v in okp])
        so1 = np.array([int(by[(m, o)][f"mv_{K}"]) for o, v in okp]); sv1 = np.array([int(by[(m, v)][f"mv_{K}"]) for o, v in okp])
        d0 = (so0 - sv0); d1 = (so1 - sv1)
        idx = rng.integers(0, len(okp), size=(10000, len(okp)))
        b0 = d0[idx].mean(axis=1) * 100; b1 = d1[idx].mean(axis=1) * 100
        per.append({"model": m, "thinking_effort": by[(m, okp[0][0])]["thinking_effort"], "drop_old_pp": round(d0.mean() * 100, 2),
                    "drop_old_ci95": [round(float(np.percentile(b0, 2.5)), 2), round(float(np.percentile(b0, 97.5)), 2)],
                    "drop_new_pp": round(d1.mean() * 100, 2), "drop_new_ci95": [round(float(np.percentile(b1, 2.5)), 2), round(float(np.percentile(b1, 97.5)), 2)]})
    out[f"{K}_per_model"] = per
    out[f"{K}_median_drop_old_pp"] = round(st.median(p["drop_old_pp"] for p in per), 2)
    out[f"{K}_median_drop_new_pp"] = round(st.median(p["drop_new_pp"] for p in per), 2)
    out[f"{K}_models_with_positive_new_drop_ci_excluding_0"] = sum(1 for p in per if p["drop_new_ci95"][0] > 0)
(R / "paired_drop_matched100.json").write_text(json.dumps(out, indent=1) + "\n")
print({k: v for k, v in out.items() if not k.endswith("per_model")})
for p in out["K1_per_model"]:
    print(p["model"], p["drop_old_pp"], p["drop_old_ci95"], "->", p["drop_new_pp"], p["drop_new_ci95"])
