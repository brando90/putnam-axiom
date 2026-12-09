"""Compact A10 outcomes (v4 variations, sets 1-5; arms P and Hpost). Read only."""
import gzip, json, os, sys, collections
X = "/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/a10"
NAMES = {"base7B": "base7B-rs", "L7": "L-conv-rs", "base14B": "base14B", "L14": "L14-conv", "ck800": "ck800"}
HPOST = {"base7B": "base7B", "L7": "L-conv", "base14B": "base14B", "L14": "L14-conv", "ck800": "ck800"}
out = {}
for arm, names in (("P", NAMES), ("Hpost", HPOST)):
    for m, n in names.items():
        fn = f"{X}/{n}__{arm}.jsonl.gz"
        if not os.path.exists(fn): print("missing", fn); continue
        rows = [json.loads(l) for l in gzip.open(fn, "rt")]
        seeds = sorted({r["seed"] for r in rows}); si = {s: i for i, s in enumerate(seeds)}
        org = collections.defaultdict(lambda: [None] * len(seeds)); var = collections.defaultdict(lambda: collections.defaultdict(lambda: [None] * len(seeds)))
        for r in rows:
            if r["split"] == "org": org[r["doc_id"]][si[r["seed"]]] = int(r["em"])
            else: var[r["vset"]][r["doc_id"]][si[r["seed"]]] = int(r["em"])
        out[f"{arm}|{m}"] = {"file": os.path.basename(fn), "seeds": seeds, "original": org, "variation": {str(k): v for k, v in var.items()}}
        print(arm, m, len(seeds), len(org), {k: len(v) for k, v in var.items()})
json.dump(out, open(sys.argv[1], "w"), separators=(",", ":"))
