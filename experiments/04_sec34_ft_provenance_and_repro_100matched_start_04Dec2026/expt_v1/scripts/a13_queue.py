#!/usr/bin/env python3
"""Build the A13 scoring queue from a13_points_summary.json: full points first (grid arms, then knob arms), then fixed, then intermediate."""
import json
W = "/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026"
S = W + "/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/scripts"
sm = json.load(open(W + "/tmp/a13_points_summary.json"))["arms"]
ORDER = ["lr1e-5", "lr3e-5", "lr1e-4", "lr3e-4", "lr1e-3", "lr1e-6", "lr3e-6", "lr1e-3-b8w50", "lr1e-3-b32w0", "lr1e-3-b8w0"]
jobs = {"full": [], "fixed": [], "mid": []}
for a in ORDER:
    for k, (ck, t) in sm[a]["points"].items():
        kd = "full" if any(x in t for x in ("conv", "valopt", "div", "cap")) else ("fixed" if "fixed" in t else "mid")
        jobs[kd].append(f"a13s-{a}-e{k}|bash {S}/run_a13_score.sh {a} {k} {ck} {{GPU}} {kd}")
lines = jobs["full"] + jobs["fixed"] + jobs["mid"]
assert len(set(l.split("|")[0] for l in lines)) == len(lines)
open(W + "/tmp/a13_queue_build.txt", "w").write("\n".join(lines) + "\n")
print({k: len(v) for k, v in jobs.items()}, "total", len(lines))
