"""Plots and markdown tables for E1 from e1_results.json. Usage: python e1_plots_tables.py RESULTS_DIR PLOTS_DIR"""
import json, sys, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
R, PL = sys.argv[1], sys.argv[2]
r = json.load(open(f"{R}/e1_results.json"))
out = ["## Part A: real key change (released keys K0 -> draft keys K1), comparable slots", "",
       "| Panel/split | Models | Items | Mean acc old % | Mean acc draft % | Mean shift pp | Kendall tau (K0 vs K1) [95% CI] | Spearman [95% CI] | Sampling floor tau (K0 vs bootstrap of K0) [95%] |", "|---|---:|---:|---:|---:|---:|---|---|---|"]
for k, v in r["partA"].items():
    out.append(f"| {k} | {v['n_models']} | {v['n_items']} | {v['mean_acc_old_pct']:.1f} | {v['mean_acc_draft_pct']:.1f} | {v['mean_acc_shift_pp']:.1f} | {v['tau_point']:.3f} [{v['tau_boot_ci95'][0]:.3f}, {v['tau_boot_ci95'][1]:.3f}] | {v['spearman_point']:.3f} [{v['spearman_boot_ci95'][0]:.3f}, {v['spearman_boot_ci95'][1]:.3f}] | {v['sampling_floor_tau_mean']:.3f} [{v['sampling_floor_tau_ci95'][0]:.3f}, {v['sampling_floor_tau_ci95'][1]:.3f}] |")
names = {"S1": "S1 wrong key, random items, nobody matches", "S2": "S2 independent grader flips", "S3": "S3 wrong key on easiest items", "S4": "S4 wrong key, failing models match w.p. 0.3"}
out += ["", "## Part B: simulated corruption of the draft-key matrix (clean reference), mean Kendall tau [2.5%, 97.5%] / mean accuracy drop pp / P(top-1 changes)", ""]
fig, axs = plt.subplots(2, 4, figsize=(18, 7))
for c, (pn, v) in enumerate(r["partB"].items()):
    out += [f"### {pn}", "", "| Scenario | " + " | ".join(f"p={p}" for p in v["S1"]) + " |", "|---|" + "---|" * len(v["S1"])]
    for sc in ["S1", "S2", "S3", "S4"]:
        row = [f"{x['tau_mean']:.2f} [{x['tau_ci95'][0]:.2f},{x['tau_ci95'][1]:.2f}] / {x['mean_abs_acc_drop_pp']:.1f} / {x['p_top1_changes']:.2f}" for x in v[sc].values()]
        out.append(f"| {names[sc]} | " + " | ".join(row) + " |")
    out.append("")
    for sc in ["S1", "S2", "S3", "S4"]:
        ps = [float(p) for p in v[sc]]
        axs[0, c].plot(ps, [x["tau_mean"] for x in v[sc].values()], marker="o", label=sc)
        axs[1, c].plot(ps, [x["mean_abs_acc_drop_pp"] for x in v[sc].values()], marker="o", label=sc)
    axs[0, c].set_title(pn); axs[0, c].set_ylabel("Kendall tau vs clean"); axs[0, c].set_ylim(0.4, 1.02); axs[0, c].grid(True)
    axs[1, c].set_ylabel("mean accuracy drop (pp)"); axs[1, c].set_xlabel("corruption rate p"); axs[1, c].grid(True)
axs[0, 0].legend()
plt.tight_layout(); plt.savefig(f"{PL}/e1_tau_and_drop_vs_p.png", dpi=130)
open(f"{R}/e1_tables.md", "w").write("\n".join(out))
print("ok")
