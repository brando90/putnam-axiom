#!/usr/bin/env python3
"""Second-pass analyses for Experiment 11 (reads results/slot_scores.csv; run after rescore_old_vs_corrected.py).

1. Consensus per key set: for each panel and key set (K1, K2), restricted to items whose key changed under THAT key set and whose
   problem text is unchanged, count how many models match the old key vs the draft key (items where draft wins, tie, old wins,
   and originals matched by no model under either key). Writes results/consensus_by_keyset.json and changed_keys_model_consensus.csv.
2. Template-cluster bootstrap for the full panel: clusters are the source original of each variation row (rows 5j..5j+4 share (year, id)),
   so the five variations of one problem are resampled together; original slots are singleton clusters. Writes results/cluster_bootstrap_full.csv.
"""
import collections
import csv
import json
import subprocess
from pathlib import Path

import numpy as np

R = Path(__file__).resolve().parents[1] / "results"
REPO = Path(__file__).resolve().parents[4]
rows = list(csv.DictReader(open(R / "slot_scores.csv")))
old_csv = {}
if (R / "changed_keys_model_consensus.csv").exists():
    for c in csv.DictReader(open(R / "changed_keys_model_consensus.csv")):
        if "key_set" in c and c["key_set"]:
            old_csv[(c["panel"], c["key_set"], c["key"])] = c
        else:
            old_csv[(c["panel"], "K1", c["key"])] = c
            old_csv[(c["panel"], "K2", c["key"])] = c

# ---- 1. consensus per key set
by_pk = collections.defaultdict(list)
for r in rows:
    if r["eligible"] == "1":
        by_pk[(r["panel"], r["key"])].append(r)
out_rows, summary = [], {}
for panel in ("A_matched100", "B_full"):
    for K in ("K1", "K2"):
        items = []
        for (p, k), rs in by_pk.items():
            if p != panel or not rs:
                continue
            if rs[0][f"key_changed_{K}"] == "1" and rs[0][f"text_same_{K}"] == "1":
                n_old = sum(int(r["mv_K0"]) for r in rs)
                n_new = sum(int(r[f"mv_{K}"]) for r in rs)
                items.append((k, len(rs), n_old, n_new))
                prev = old_csv.get((panel, K, k), {})
                out_rows.append({"panel": panel, "key_set": K, "key": k, "n_models": len(rs), "n_match_old_key": n_old, f"n_match_{K}_key": n_new,
                                 "old_key": prev.get("old_key", ""), "draft_key": prev.get(f"{K}_key") or prev.get("draft_key", "")})
        orig = [i for i in items if i[0].startswith("O:")]
        summary[f"{panel}/{K}"] = {
            "changed_and_comparable_items": len(items), "originals": len(orig), "variations": len(items) - len(orig),
            "draft_key_matched_by_more_models": sum(1 for i in items if i[3] > i[2]), "ties": sum(1 for i in items if i[3] == i[2]),
            "old_key_matched_by_more_models": sum(1 for i in items if i[2] > i[3]),
            "old_wins_items": [i[0] for i in items if i[2] > i[3]],
            "originals_matched_by_no_model_under_either_key": sum(1 for i in orig if i[2] == 0 and i[3] == 0),
        }
(R / "consensus_by_keyset.json").write_text(json.dumps(summary, indent=1) + "\n")
with open(R / "changed_keys_model_consensus.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["panel", "key_set", "key", "n_models", "n_match_old_key", "n_match_K1_key", "n_match_K2_key", "old_key", "draft_key"], lineterminator="\n")
    w.writeheader()
    for r in out_rows:
        w.writerow({**r, "n_match_K1_key": r.get("n_match_K1_key", ""), "n_match_K2_key": r.get("n_match_K2_key", "")})

# ---- 2. template-cluster bootstrap, full panel
vm = json.loads(subprocess.run(["git", "-C", str(REPO), "show", "origin/main:data/Putnam-AXIOM_Variations_v4/test.json"], capture_output=True, text=True, check=True).stdout)
cluster = {f"V:{i:03d}": f"{vm[i]['year']}_{vm[i]['id']}" for i in range(500)}
rng = np.random.default_rng(20261220)
res = []
models = sorted({r["model"] for r in rows if r["panel"] == "B_full"})
for m in models:
    for split in ("orig", "var"):
        for K in ("K1", "K2"):
            rs = [r for r in rows if r["panel"] == "B_full" and r["model"] == m and r["split"] == split and r[f"text_same_{K}"] == "1"]
            groups = collections.defaultdict(list)
            for r in rs:
                groups[cluster.get(r["key"], r["key"])].append(int(r[f"mv_{K}"]) - int(r["mv_K0"]))
            names = list(groups)
            sums = np.array([sum(groups[g]) for g in names], dtype=float)
            cnts = np.array([len(groups[g]) for g in names], dtype=float)
            idx = rng.integers(0, len(names), size=(10000, len(names)))
            est = sums[idx].sum(axis=1) / cnts[idx].sum(axis=1) * 100
            res.append({"model": m, "split": split, "key_set": K, "n_slots": int(cnts.sum()), "n_clusters": len(names), "delta_pp": round(float(sums.sum() / cnts.sum() * 100), 2),
                        "cluster_ci95_lo": round(float(np.percentile(est, 2.5)), 2), "cluster_ci95_hi": round(float(np.percentile(est, 97.5)), 2)})
with open(R / "cluster_bootstrap_full.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(res[0].keys()), lineterminator="\n")
    w.writeheader()
    w.writerows(res)
print(json.dumps(summary, indent=1))
for r in res:
    if r["split"] == "var" and r["key_set"] == "K1":
        print(r)
