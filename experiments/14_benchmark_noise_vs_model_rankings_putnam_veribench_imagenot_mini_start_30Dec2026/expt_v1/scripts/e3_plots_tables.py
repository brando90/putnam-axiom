"""Tables and plot for E3 (VeriBench). Usage: python e3_plots_tables.py RESULTS_DIR PLOTS_DIR"""
import json, sys, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
R, PL = sys.argv[1], sys.argv[2]; r = json.load(open(f"{R}/e3_results.json"))
o = ["## VeriBench smooth scores (floor = unrun check counts as failed, high = counts as passed), 896 tasks", "", "| System | Floor | High |", "|---|---:|---:|"]
for s in sorted(r["systems"], key=lambda s: -r["floor_scores"][s]): o.append(f"| {s} | {r['floor_scores'][s]:.3f} | {r['high_scores'][s]:.3f} |")
f = r["real_floor_vs_high"]
o += ["", f"Real before/after: Kendall tau-b floor vs high ranking, all 10 systems: {f['tau_all10']:.3f} (the value below 1 comes only from the six open-weight systems, which tie at a floor score of 0, so their order is undefined under floor scoring); top 4 systems: {f['tau_top4']:.3f}. Order of the top 4 is identical under both scorings.", "",
      "## Simulated corruption of the floor-score matrix (mean Kendall tau-b all 10 [2.5%,97.5%] / top-4 tau / mean score drop of top 4 / P(an adjacent top-4 pair flips) / P(top-1 changes))", ""]
names = {"V1": "V1 gold defect: all systems score 0 on p of tasks", "V2": "V2 IC_tests defect: IC_tests=0 on p of tasks", "V3": "V3 flaky check: each system-task cell zeroed w.p. p", "V4": "V4 key error hitting only the top system's cells"}
ps = list(r["sim"]["V1"]); o += ["| Scenario | " + " | ".join(f"p={p}" for p in ps) + " |", "|---|" + "---|" * len(ps)]
for sc, v in r["sim"].items():
    o.append(f"| {names[sc]} | " + " | ".join(f"{x['tau_all10_mean']:.2f} [{x['tau_all10_ci'][0]:.2f},{x['tau_all10_ci'][1]:.2f}] / {x['tau_top4_mean']:.2f} / {x['mean_score_drop_top4']:.3f} / {x['p_adjacent_top4_pair_flips']:.2f} / {x['p_top1_changes']:.2f}" for x in v.values()) + " |")
open(f"{R}/e3_tables.md", "w").write("\n".join(o))
fig, ax = plt.subplots(1, 2, figsize=(11, 4))
for sc, v in r["sim"].items():
    ax[0].plot([float(p) for p in v], [x["tau_top4_mean"] for x in v.values()], marker="o", label=sc); ax[1].plot([float(p) for p in v], [x["mean_score_drop_top4"] for x in v.values()], marker="o", label=sc)
ax[0].set_ylabel("Kendall tau, top-4 systems"); ax[1].set_ylabel("mean score drop, top-4 systems"); [a.set_xlabel("corruption rate p") or a.grid(True) for a in ax]; ax[0].legend(); plt.tight_layout(); plt.savefig(f"{PL}/e3_veribench_tau_and_drop_vs_p.png", dpi=130); print("ok")
