"""E3: does systematic noise change VeriBench system rankings? (committed per-item scores, CPU, $0)

Input : veribench experiments/116_*/expt_v10_audit_and_heldout_validation_11-18-2026/data/{agents_896,open_weight_896}.json.gz
        rows {system, task_id, floor:[IC_tests, IC_proofs, FSC], high:[...]}; floor = a check never run counts as failed, high = counts as passed.
Score : smooth system score = (mean IC_tests * mean IC_proofs * mean FSC)^(1/3) over tasks (as recomputed in the repo's exp 137 README; verified: see results).
Real  : ranking under floor vs high scoring of the same systems (measurement-uncertainty pair), tau-b with bootstrap-over-tasks CI.
Sim   : V1 whole-item defect (all systems score 0 on p of the tasks), V2 one-factor defect (IC_tests=0 on p of tasks for all systems),
        V3 independent per-cell zeroing with prob p (flaky check), V4 defect that zeroes only the top system's cell (key error that penalises the best system).
Usage : python e3_veribench_noise_rank_sim.py DATA_DIR OUTDIR [--draws 2000] [--seed 20261230]
"""
import argparse, gzip, json, numpy as np
from scipy.stats import kendalltau, spearmanr
ap = argparse.ArgumentParser(); ap.add_argument("data"); ap.add_argument("out"); ap.add_argument("--draws", type=int, default=2000); ap.add_argument("--seed", type=int, default=20261230)
a = ap.parse_args(); rng = np.random.default_rng(a.seed)
rows = []
for f in ["agents_896", "open_weight_896"]: rows += json.load(gzip.open(f"{a.data}/{f}.json.gz"))
systems = sorted({r["system"] for r in rows}); tasks = sorted({r["task_id"] for r in rows})
ti = {t: i for i, t in enumerate(tasks)}; si = {s: i for i, s in enumerate(systems)}
F = np.zeros((len(systems), len(tasks), 3)); H = np.zeros_like(F)
for r in rows: F[si[r["system"]], ti[r["task_id"]]] = r["floor"]; H[si[r["system"]], ti[r["task_id"]]] = r["high"]
def score(X, idx=slice(None)):
    m = X[:, idx, :].mean(1); return np.prod(m, axis=1) ** (1 / 3)
fl, hi = score(F), score(H)
top = np.argsort(-fl)[:4]
def tau(x, y): 
    t = kendalltau(x, y).statistic; return 1.0 if np.isnan(t) else t
def ci(v): return [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))]
res = {"systems": systems, "n_tasks": len(tasks), "floor_scores": dict(zip(systems, map(float, fl))), "high_scores": dict(zip(systems, map(float, hi))), "seed": a.seed, "draws": a.draws}
n = len(tasks)
bt, tf, bt4 = [], [], []
for _ in range(a.draws):
    i = rng.integers(0, n, n); f2, h2 = score(F, i), score(H, i)
    bt.append(tau(f2, h2)); bt4.append(tau(f2[top], h2[top])); tf.append(tau(fl, f2))
res["real_floor_vs_high"] = {"tau_all10": tau(fl, hi), "tau_all10_ci": ci(bt), "tau_top4": tau(fl[top], hi[top]), "tau_top4_ci": ci(bt4), "sampling_floor_tau_all10_floorscore_vs_bootstrap": [float(np.mean(tf)), *ci(tf)],
    "order_floor": [systems[j] for j in np.argsort(-fl)], "order_high": [systems[j] for j in np.argsort(-hi)]}
P = [0, .05, .1, .2, .3, .4, .5]; res["sim"] = {}
for sc in ["V1", "V2", "V3", "V4"]:
    for p in P:
        t10, t4, drop, flip_pair, top1 = [], [], [], [], []
        for _ in range(a.draws):
            G = F.copy()
            if sc == "V1": G[:, rng.random(n) < p, :] = 0
            elif sc == "V2": G[:, rng.random(n) < p, 0] = 0
            elif sc == "V3": G[rng.random(G.shape[:2]) < p] = 0
            else: G[top[0], rng.random(n) < p, :] = 0
            g = score(G)
            t10.append(tau(fl, g) if p > 0 else 1.0); t4.append(tau(fl[top], g[top]) if p > 0 else 1.0)
            drop.append(float((fl[top] - g[top]).mean())); flip_pair.append(int((g[top[0]] < g[top[1]]) or (g[top[1]] < g[top[2]]) or (g[top[2]] < g[top[3]])))
            top1.append(int(np.argmax(g) != top[0]))
        res["sim"].setdefault(sc, {})[str(p)] = {"tau_all10_mean": float(np.mean(t10)), "tau_all10_ci": ci(t10), "tau_top4_mean": float(np.mean(t4)), "tau_top4_ci": ci(t4),
            "mean_score_drop_top4": float(np.mean(drop)), "p_adjacent_top4_pair_flips": float(np.mean(flip_pair)), "p_top1_changes": float(np.mean(top1))}
json.dump(res, open(f"{a.out}/e3_results.json", "w"), indent=1); print("done")
