"""E1c: Putnam-AXIOM originals vs functional variations as an ImageNot-style 'contrast' pair: same models, harder shifted split.
Does the model ranking on originals predict the ranking on variations while absolute accuracy drops? (released keys K0, all 100 matched slots per panel A; all slots panel B)
Bootstrap: originals and variations resampled independently with replacement (2000 draws). Usage: python e1c_putnam_orig_vs_variation_rank.py CSV OUTJSON"""
import sys, json, numpy as np, pandas as pd
from scipy.stats import kendalltau, spearmanr
d = pd.read_csv(sys.argv[1]); rng = np.random.default_rng(20261230); out = {}
for panel in ["A_matched100", "B_full"]:
    s = d[d.panel == panel]; models = sorted(s.model.unique()); M = {}
    for sp in ["orig", "var"]:
        t = s[s.split == sp]; keys = sorted(t.key.unique()); M[sp] = np.array([[t[(t.model == m)].set_index("key").mv_K0.get(k, np.nan) for k in keys] for m in models])
    ok = {sp: np.isnan(M[sp]).any(0) == False for sp in M}  # items with a score for every model (no-output slots are scored 0 in the CSV, so none are NaN)
    a_o, a_v = np.nanmean(M["orig"], 1), np.nanmean(M["var"], 1)
    taus, sps = [], []
    for _ in range(2000):
        io = rng.integers(0, M["orig"].shape[1], M["orig"].shape[1]); iv = rng.integers(0, M["var"].shape[1], M["var"].shape[1])
        x, y = np.nanmean(M["orig"][:, io], 1), np.nanmean(M["var"][:, iv], 1); taus.append(kendalltau(x, y).statistic); sps.append(spearmanr(x, y).statistic)
    q = lambda v: [float(np.nanpercentile(v, 2.5)), float(np.nanpercentile(v, 97.5))]
    out[panel] = {"n_models": len(models), "n_orig": int(M["orig"].shape[1]), "n_var": int(M["var"].shape[1]), "mean_acc_orig_pct": float(a_o.mean() * 100), "mean_acc_var_pct": float(a_v.mean() * 100),
        "mean_drop_pp": float((a_o - a_v).mean() * 100), "tau_point": float(kendalltau(a_o, a_v).statistic), "tau_ci95": q(taus), "spearman_point": float(spearmanr(a_o, a_v).statistic), "spearman_ci95": q(sps),
        "per_model_acc_orig_pct": dict(zip(models, map(float, a_o * 100))), "per_model_acc_var_pct": dict(zip(models, map(float, a_v * 100)))}
json.dump(out, open(sys.argv[2], "w"), indent=1)
for k, v in out.items(): print(k, {x: (round(y, 3) if isinstance(y, float) else y) for x, y in v.items() if not x.startswith("per_model")})
