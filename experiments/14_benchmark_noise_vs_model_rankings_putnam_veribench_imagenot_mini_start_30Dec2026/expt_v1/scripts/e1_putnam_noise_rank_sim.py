"""E1: does systematic benchmark noise change model rankings? (Putnam-AXIOM archived per-item scores, CPU, $0)

Input : Experiment 11's slot_scores.csv (per model x item correctness under released keys K0 and draft keys K1).
Part A: real key change (K0 -> K1) on comparable slots: Kendall tau-b / Spearman between the K0 and K1 model rankings, paired item-bootstrap 95% CI,
        compared with the sampling-noise floor (tau between the full-set ranking and a bootstrap-resample ranking, same scorer).
Part B: simulated corruption of the K1 matrix (treated as the clean reference), 4 scenarios x p grid x N draws:
        S1 wrong key on random items, nobody matches it (systematic, ability-blind selection)
        S2 independent symmetric grader flips per cell (idiosyncratic, not systematic)
        S3 wrong key concentrated on the easiest items (systematic, hits strong models more)
        S4 wrong key on random items where failing models match the wrong answer w.p. q (systematic, favours weak models)
Usage : python e1_putnam_noise_rank_sim.py SLOT_SCORES_CSV OUTDIR [--draws 2000] [--seed 20261230]
"""
import argparse, json, numpy as np, pandas as pd
from scipy.stats import kendalltau, spearmanr

ap = argparse.ArgumentParser(); ap.add_argument("csv"); ap.add_argument("out"); ap.add_argument("--draws", type=int, default=2000); ap.add_argument("--seed", type=int, default=20261230)
a = ap.parse_args()
rng = np.random.default_rng(a.seed)
d = pd.read_csv(a.csv)
d = d[d.text_same_K1 == 1]  # comparable slots; slots with no model output keep their recorded score 0, as in Exp 11 headline accuracies

def mats(panel, split):
    s = d[(d.panel == panel) & (d.split == split)]
    models = sorted(s.model.unique())
    keys = sorted(set.intersection(*[set(s[s.model == m].key) for m in models]))
    M0 = np.array([[s[(s.model == m)].set_index("key").mv_K0[k] for k in keys] for m in models], dtype=float)
    M1 = np.array([[s[(s.model == m)].set_index("key").mv_K1[k] for k in keys] for m in models], dtype=float)
    return models, keys, M0, M1

def corr(x, y):
    return kendalltau(x, y).statistic, spearmanr(x, y).statistic

def ci(v): return [float(np.nanpercentile(v, 2.5)), float(np.nanpercentile(v, 97.5))]

res = {"seed": a.seed, "draws": a.draws, "partA": {}, "partB": {}}
P = [0, .05, .1, .2, .3, .4, .5]
for panel, split in [("A_matched100", "orig"), ("A_matched100", "var"), ("B_full", "orig"), ("B_full", "var")]:
    name = f"{panel}/{split}"
    models, keys, M0, M1 = mats(panel, split)
    n = M1.shape[1]
    acc0, acc1 = M0.mean(1), M1.mean(1)
    t, sp = corr(acc0, acc1)
    tb, sb, fl, dd = [], [], [], []
    for _ in range(a.draws):
        i = rng.integers(0, n, n)
        x0, x1 = M0[:, i].mean(1), M1[:, i].mean(1)
        tb.append(corr(x0, x1)[0]); sb.append(corr(x0, x1)[1])
        fl.append(corr(acc0, x0)[0]); dd.append((x0 - x1).mean())
    res["partA"][name] = {"n_models": len(models), "n_items": n, "mean_acc_old_pct": float(acc0.mean() * 100), "mean_acc_draft_pct": float(acc1.mean() * 100),
        "tau_point": t, "spearman_point": sp, "tau_boot_ci95": ci(tb), "spearman_boot_ci95": ci(sb),
        "sampling_floor_tau_mean": float(np.mean(fl)), "sampling_floor_tau_ci95": ci(fl),
        "mean_acc_shift_pp": float((acc1 - acc0).mean() * 100), "per_model_shift_pp": {m: float((acc1 - acc0)[j] * 100) for j, m in enumerate(models)}}
    # Part B
    base = acc1
    for sc in ["S1", "S2", "S3", "S4"]:
        for p in P:
            tau, spr, top1, drop, swaps = [], [], [], [], []
            for _ in range(a.draws):
                M = M1.copy()
                if sc == "S1":
                    sel = rng.random(n) < p; M[:, sel] = 0
                elif sc == "S2":
                    fl_ = rng.random(M.shape) < p; M = np.where(fl_, 1 - M, M)
                elif sc == "S3":
                    k = int(round(p * n)); easy = np.argsort(-M1.mean(0) + rng.random(n) * 1e-6)[:k]; M[:, easy] = 0
                else:
                    sel = rng.random(n) < p
                    for j in np.where(sel)[0]:
                        M[:, j] = (rng.random(M.shape[0]) < 0.3).astype(float)
                x = M.mean(1)
                tt, ss = corr(base, x) if p > 0 else (1.0, 1.0)
                tau.append(tt); spr.append(ss); top1.append(int(np.argmax(x) != np.argmax(base))); drop.append((base - x).mean() * 100)
                o = np.argsort(-base)[:5]; swaps.append(sum(1 for u in range(5) for v in range(u + 1, 5) if x[o[u]] < x[o[v]]))
            res["partB"].setdefault(name, {}).setdefault(sc, {})[str(p)] = {"tau_mean": float(np.nanmean(tau)), "tau_ci95": ci(tau), "spearman_mean": float(np.nanmean(spr)),
                "p_top1_changes": float(np.mean(top1)), "mean_abs_acc_drop_pp": float(np.mean(drop)), "top5_pair_inversions_mean": float(np.mean(swaps))}
    res["partB"][name]["_models_ranked_by_clean_acc"] = [models[j] for j in np.argsort(-base)]
json.dump(res, open(f"{a.out}/e1_results.json", "w"), indent=1)
print("done")
