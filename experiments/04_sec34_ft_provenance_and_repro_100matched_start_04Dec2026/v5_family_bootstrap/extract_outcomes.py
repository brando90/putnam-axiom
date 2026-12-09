"""Compact per-cell outcome extraction (read-only on raw jsonl). Writes one JSON: cells -> rows -> id -> list of exact_match per eval seed."""
import json, glob, os, sys, re
W = "/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026"
X = W + "/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results"
SRC = [("v5_rescore", W + "/v5_build/rescore/out"), ("a12_eval", X + "/a12_eval")]
out = {}; skipped = []
for tag, d in SRC:
    for sf in sorted(glob.glob(d + "/*_summary.json")):
        cell = os.path.basename(sf)[:-len("_summary.json")]
        S = json.load(open(sf))
        m = re.match(r"(V4|V5|A12)-(base7B|base14B|L7|L14|ck800)-(eric_train|p_raw|harness_exact|p_noprefix|train_noprefix)(?:-s([2-5]))?$", cell)
        if not m: skipped.append((cell, "name")); continue
        ver, model, prompt, sn = m.groups()
        snap = int(S.get("variation_snapshot") or (sn or 1))
        seeds = sorted(int(k) for k in S.get("seeds", {}))
        if seeds != [0, 1, 2, 3, 4] or S.get("seeding") != "per_request_A14":
            skipped.append((cell, f"seeds={seeds} seeding={S.get('seeding')}")); continue
        rows = {"original": {}, "variation": {}}; ok = True
        for s in seeds:
            fn = f"{d}/{cell}_seed{s}.jsonl"
            if not os.path.exists(fn): ok = False; break
            n = 0
            for l in open(fn):
                r = json.loads(l); n += 1
                rows[r["split"]].setdefault(r["id"], [None]*5)[s] = int(r["exact_match"])
            if n != 200: ok = False; skipped.append((cell, f"seed{s} rows={n}")); break
        if not ok or any(None in v for sp in rows.values() for v in sp.values()):
            skipped.append((cell, "incomplete")); continue
        out[cell] = {"version": "v4" if ver in ("V4", "A12") else "v5", "source": ("a12_eval" if ver == "A12" else "v5_rescore"), "model": model, "prompt": prompt, "snapshot": snap,
                     "n_original": len(rows["original"]), "n_variation": len(rows["variation"]), "rows": rows}
json.dump({"cells": out, "skipped": skipped}, open(sys.argv[1], "w"), separators=(",", ":"))
print(len(out), "cells;", len(skipped), "skipped", skipped)
