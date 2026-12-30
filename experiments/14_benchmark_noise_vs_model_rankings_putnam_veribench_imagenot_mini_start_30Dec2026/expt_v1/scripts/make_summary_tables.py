"""Condensed summary tables (p = 0.1, 0.3, 0.5) for results.md from e1_results.json, e1c_results.json, e3_results.json. Usage: python make_summary_tables.py RESULTS_DIR"""
import json, sys
R = sys.argv[1]; e1 = json.load(open(f"{R}/e1_results.json")); e1c = json.load(open(f"{R}/e1c_results.json")); e3 = json.load(open(f"{R}/e3_results.json"))
o = ["### E1 Putnam-AXIOM simulated noise, condensed: Kendall tau vs clean [95% interval] / mean accuracy drop pp / P(top-1 model changes)", ""]
names = {"S1": "S1 wrong key on random items, nobody matches it", "S2": "S2 independent grader flips per model-item", "S3": "S3 wrong key on the easiest items", "S4": "S4 wrong key, failing models match it w.p. 0.3"}
for pn, v in e1["partB"].items():
    o += [f"**{pn}** ({e1['partA'][pn]['n_models']} models, {e1['partA'][pn]['n_items']} items)", "", "| Scenario | p=0.1 | p=0.3 | p=0.5 |", "|---|---|---|---|"]
    for sc in ["S1", "S2", "S3", "S4"]:
        c = lambda p: (lambda x: f"{x['tau_mean']:.2f} [{x['tau_ci95'][0]:.2f}, {x['tau_ci95'][1]:.2f}] / {x['mean_abs_acc_drop_pp']:.1f} / {x['p_top1_changes']:.2f}")(v[sc][p])
        o.append(f"| {names[sc]} | {c('0.1')} | {c('0.3')} | {c('0.5')} |")
    o.append("")
o += ["### E1c Putnam-AXIOM originals vs variations (released keys, same models): ImageNot-style contrast pair", "", "| Panel | Models | Mean acc originals % | Mean acc variations % | Mean drop pp | Kendall tau [95% CI] | Spearman [95% CI] |", "|---|---:|---:|---:|---:|---|---|"]
for k, v in e1c.items(): o.append(f"| {k} | {v['n_models']} | {v['mean_acc_orig_pct']:.1f} | {v['mean_acc_var_pct']:.1f} | {v['mean_drop_pp']:.1f} | {v['tau_point']:.3f} [{v['tau_ci95'][0]:.3f}, {v['tau_ci95'][1]:.3f}] | {v['spearman_point']:.3f} [{v['spearman_ci95'][0]:.3f}, {v['spearman_ci95'][1]:.3f}] |")
open(f"{R}/summary_tables.md", "w").write("\n".join(o)); print("ok")
