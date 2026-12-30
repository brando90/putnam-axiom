#!/usr/bin/env python3
"""ImageNot-mini aggregation. Reads {arch}_{dataset}_s{seed}.json/.npz from --results (+ test_labels_{dataset}.npy), computes
 1. per-arch mean +/- std (ddof=1) test accuracy per dataset,
 2. Kendall tau-b and Spearman rho between the ImageNet-subset ranking and the contrast-set ranking (+ Pearson r / slope, the paper's
    summary stats), bootstrap 95% CI over TEST IMAGES (paired across archs) and SEEDS (resampled per arch/dataset),
    and a seed-noise reference (tau between two disjoint seed-halves of the SAME dataset),
 3. the paper's second analysis: correlation of consecutive-model accuracy gains (chronological order and dataset-A rank order)
    and of relative improvement over AlexNet (X_i / X_AlexNet),
 4. post-hoc test-label-noise analysis with the saved predictions (models were trained on clean labels): symmetric flips and
    class-conditional (confusable-pair) flips at rates 0..0.5, re-rank, tau vs clean ranking per rate.
Usage: python aggregate_rank.py --results DIR --out DIR [--boot 2000] [--noise_draws 200] [--dsA imagenet100 --dsB places100]"""
import argparse, glob, json, os
import numpy as np
from scipy import stats

CHRONO = ['alexnet', 'vgg11_bn', 'googlenet', 'resnet18', 'resnet50', 'densenet121', 'mobilenet_v3_large', 'efficientnet_b0', 'vit_s8', 'convnext_tiny']
RATES = [0.0, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5]

def load(results, dsets):
    """R[ds][arch] = list of (seed, pred, test_acc). Reads the packed bundle (collect.sh) or raw per-run json/npz files."""
    R = {}
    bp = os.path.join(results, 'bundle_preds.npz')
    if os.path.exists(bp):
        P = np.load(bp); runs = json.load(open(os.path.join(results, 'bundle_runs.json')))
        for j in runs:
            if j['dataset'] not in dsets: continue
            if j.get('diverged'): print('WARNING diverged run excluded', j['arch'], j['dataset'], j['seed']); continue
            R.setdefault(j['dataset'], {}).setdefault(j['arch'], []).append((j['seed'], P[f"{j['arch']}_{j['dataset']}_s{j['seed']}"].astype(np.int64), j['test_acc']))
        return R
    for ds in dsets:
        for f in sorted(glob.glob(os.path.join(results, f'*_{ds}_s*.json'))):
            j = json.load(open(f))
            if j.get('diverged'):
                print('WARNING diverged run excluded', f); continue
            npz = f[:-5] + '.npz'
            if not os.path.exists(npz):
                print('WARNING missing npz', npz); continue
            R.setdefault(ds, {}).setdefault(j['arch'], []).append((j['seed'], np.load(npz)['pred'].astype(np.int64), j['test_acc']))
    return R

def tau_rho(a, b):
    if np.allclose(a, a[0]) or np.allclose(b, b[0]): return np.nan, np.nan
    return stats.kendalltau(a, b)[0], stats.spearmanr(a, b)[0]

def order_gains(acc, order):
    s = [acc[a] for a in order]
    return np.diff(s)

def ci(x):
    x = np.asarray(x, float); x = x[np.isfinite(x)]
    return [round(float(np.percentile(x, 2.5)), 4), round(float(np.percentile(x, 97.5)), 4)] if len(x) else [np.nan, np.nan]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--results', required=True); ap.add_argument('--out', required=True)
    ap.add_argument('--dsA', default='imagenet100'); ap.add_argument('--dsB', default='places100')
    ap.add_argument('--boot', type=int, default=2000); ap.add_argument('--noise_draws', type=int, default=200)
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    A, B = a.dsA, a.dsB
    R = load(a.results, [A, B])
    Y = {ds: np.load(os.path.join(a.results, f'test_labels_{ds}.npy')).astype(np.int64) for ds in (A, B)}
    archs = [x for x in CHRONO if x in R.get(A, {}) and x in R.get(B, {})]
    if len(archs) < 3: raise SystemExit(f'need >=3 archs with results on both datasets, have {archs}')
    NC = int(max(Y[A].max(), Y[B].max()) + 1)
    # correctness tensors C[ds][arch] -> [nseed, n_test] (int8)
    C = {ds: {x: np.stack([(p == Y[ds]).astype(np.int8) for _, p, _ in sorted(R[ds][x], key=lambda t: t[0])]) for x in archs} for ds in (A, B)}
    P = {ds: {x: np.stack([p for _, p, _ in sorted(R[ds][x], key=lambda t: t[0])]) for x in archs} for ds in (A, B)}
    out = {'archs': archs, 'n_seeds': {ds: {x: int(C[ds][x].shape[0]) for x in archs} for ds in (A, B)}, 'n_test': {ds: int(len(Y[ds])) for ds in (A, B)}}
    # 1. table
    acc = {ds: {x: C[ds][x].mean(1) for x in archs} for ds in (A, B)}  # per-seed accuracies
    mean = {ds: {x: float(acc[ds][x].mean()) for x in archs} for ds in (A, B)}
    sd = {ds: {x: float(acc[ds][x].std(ddof=1)) if len(acc[ds][x]) > 1 else float('nan') for x in archs} for ds in (A, B)}
    out['table'] = {x: {ds: {'mean': mean[ds][x], 'std': sd[ds][x], 'per_seed': acc[ds][x].tolist()} for ds in (A, B)} for x in archs}
    rank = {ds: {x: int(r) for x, r in zip(sorted(archs, key=lambda y: -mean[ds][y]), range(1, len(archs) + 1))} for ds in (A, B)}
    out['rank'] = rank
    with open(os.path.join(a.out, 'acc_table.csv'), 'w') as f:
        f.write(f'arch,{A}_mean,{A}_std,{A}_rank,{B}_mean,{B}_std,{B}_rank,n_seeds_A,n_seeds_B\n')
        for x in sorted(archs, key=lambda y: -mean[A][y]):
            f.write(f'{x},{mean[A][x]:.4f},{sd[A][x]:.4f},{rank[A][x]},{mean[B][x]:.4f},{sd[B][x]:.4f},{rank[B][x]},{len(acc[A][x])},{len(acc[B][x])}\n')
    va = np.array([mean[A][x] for x in archs]); vb = np.array([mean[B][x] for x in archs])
    # 2. rank agreement (point estimate + bootstrap)
    tau, rho = tau_rho(va, vb); pr = stats.pearsonr(va, vb); sl = stats.linregress(va, vb)
    rng = np.random.default_rng(0)
    nA, nB = len(Y[A]), len(Y[B]); T, S, PR, SL, GT, GS, RG, RGP = [], [], [], [], [], [], [], []
    chrono_gain_idx = [i for i, x in enumerate(archs)]
    for _ in range(a.boot):
        bm = {}
        for ds, n in ((A, nA), (B, nB)):
            idx = rng.integers(0, n, n); v = []
            for x in archs:
                per_seed = C[ds][x][:, idx].mean(1); ns = len(per_seed)
                pick = rng.integers(0, ns, ns); v.append(per_seed[pick].mean())
            bm[ds] = np.array(v)
        t, s = tau_rho(bm[A], bm[B]); T.append(t); S.append(s)
        PR.append(stats.pearsonr(bm[A], bm[B])[0]); SL.append(stats.linregress(bm[A], bm[B]).slope)
        # 3. consecutive gains (chronological order) and relative improvement over AlexNet
        ga, gb = np.diff(bm[A]), np.diff(bm[B]); GT.append(stats.pearsonr(ga, gb)[0] if len(ga) > 2 else np.nan); GS.append(stats.spearmanr(ga, gb)[0] if len(ga) > 2 else np.nan)
        if 'alexnet' in archs:
            i0 = archs.index('alexnet'); ra, rb = bm[A] / bm[A][i0], bm[B] / bm[B][i0]
            m = np.arange(len(archs)) != i0; RG.append(stats.pearsonr(ra[m], rb[m])[0])
    out['rank_agreement'] = {'kendall_tau_b': {'point': float(tau), 'ci95': ci(T)}, 'spearman': {'point': float(rho), 'ci95': ci(S)},
        'pearson_acc': {'point': float(pr[0]), 'ci95': ci(PR)}, 'slope_B_on_A': {'point': float(sl.slope), 'ci95': ci(SL)},
        'bootstrap': {'n': a.boot, 'unit': 'test images (paired across archs, resampled independently per dataset) x seeds (resampled per arch)'}}
    # seed-noise reference: tau between rankings from two disjoint seed halves, same dataset (needs >=2 seeds)
    ref = {}
    for ds in (A, B):
        ns = min(C[ds][x].shape[0] for x in archs)
        if ns >= 2:
            taus = []
            for s1 in range(ns):
                for s2 in range(s1 + 1, ns):
                    taus.append(tau_rho(np.array([acc[ds][x][s1] for x in archs]), np.array([acc[ds][x][s2] for x in archs]))[0])
            ref[ds] = {'mean_pairwise_seed_tau': float(np.mean(taus)), 'min': float(np.min(taus)), 'pairs': len(taus)}
    out['seed_noise_reference_tau'] = ref
    # 3. gains
    chrono = [x for x in CHRONO if x in archs]
    gA, gB = order_gains(mean[A], chrono), order_gains(mean[B], chrono)
    byA = sorted(archs, key=lambda y: mean[A][y]); gA2, gB2 = order_gains(mean[A], byA), order_gains(mean[B], byA)
    ra = np.array([mean[A][x] / mean[A]['alexnet'] for x in archs if x != 'alexnet']) if 'alexnet' in archs else None
    rb = np.array([mean[B][x] / mean[B]['alexnet'] for x in archs if x != 'alexnet']) if 'alexnet' in archs else None
    out['gains'] = {
        'chronological_order': chrono,
        'consecutive_gains_A': gA.tolist(), 'consecutive_gains_B': gB.tolist(),
        'pearson_chrono': {'point': float(stats.pearsonr(gA, gB)[0]), 'ci95': ci(GT)}, 'spearman_chrono': {'point': float(stats.spearmanr(gA, gB)[0]), 'ci95': ci(GS)},
        'A_rank_order_ascending': byA, 'consecutive_gains_A_rankorder': gA2.tolist(), 'consecutive_gains_B_rankorder': gB2.tolist(),
        'pearson_rankorder_point': float(stats.pearsonr(gA2, gB2)[0]), 'spearman_rankorder_point': float(stats.spearmanr(gA2, gB2)[0]),
        'rank_order_note': 'gains in A-rank order are all >=0 by construction on A; their correlation with B gains mostly reflects rank agreement',
        'relative_improvement_vs_alexnet': ({'pearson': {'point': float(stats.pearsonr(ra, rb)[0]), 'ci95': ci(RG)},
                                              'slope': float(stats.linregress(ra, rb).slope)} if ra is not None else None)}
    # 4. label-noise analysis on saved predictions
    # confusable pairs from POOLED confusion over all archs/seeds (greedy matching of classes by symmetrised confusion mass)
    partner = {}
    for ds in (A, B):
        M = np.zeros((NC, NC))
        for x in archs:
            for p in P[ds][x]: np.add.at(M, (Y[ds], p), 1)
        np.fill_diagonal(M, 0); Sm = M + M.T; iu = np.triu_indices(NC, 1)
        order = np.argsort(-Sm[iu]); used = np.zeros(NC, bool); part = np.arange(NC)
        for k in order:
            i, j = iu[0][k], iu[1][k]
            if not used[i] and not used[j]: used[i] = used[j] = True; part[i], part[j] = j, i
        partner[ds] = part
    out['noise'] = {'rates': RATES, 'draws': a.noise_draws, 'note': 'predictions fixed (trained on clean labels); test labels flipped; confusable pairs = greedy matching on pooled confusion of all models/seeds of that dataset (circular by construction: pairs come from the same test predictions)'}
    rng2 = np.random.default_rng(1)
    def noisy_labels(y, kind, p, part):
        flip = rng2.random(len(y)) < p
        if kind == 'symmetric':
            other = (y + rng2.integers(1, NC, len(y))) % NC; return np.where(flip, other, y)
        return np.where(flip, part[y], y)
    def model_acc(ds, yn):
        return np.array([np.mean([(p == yn).mean() for p in P[ds][x]]) for x in archs])
    clean = {ds: model_acc(ds, Y[ds]) for ds in (A, B)}
    for kind in ('symmetric', 'confusable_pair'):
        out['noise'][kind] = {}
        for ds in (A, B):
            other = B if ds == A else A
            rows = []
            for p in RATES:
                tt, ss, ab, accs, topchg = [], [], [], [], []
                for _ in range(a.noise_draws if p > 0 else 1):
                    yn = noisy_labels(Y[ds], kind, p, partner[ds]); an = model_acc(ds, yn)
                    t, s = tau_rho(clean[ds], an); tt.append(t); ss.append(s)
                    ab.append(tau_rho(an, clean[other])[0]); accs.append(an)
                    topchg.append(float(np.argmax(an) != np.argmax(clean[ds])))
                accs = np.mean(accs, 0)
                rows.append({'rate': p, 'tau_vs_clean_same_ds_mean': float(np.nanmean(tt)), 'tau_ci95': ci(tt), 'spearman_vs_clean_mean': float(np.nanmean(ss)),
                             'tau_noisy_vs_clean_other_ds_mean': float(np.nanmean(ab)), 'tau_other_ci95': ci(ab), 'p_top_model_changes': float(np.mean(topchg)),
                             'mean_acc_by_arch': dict(zip(archs, accs.round(4).tolist())), 'ranking': [archs[i] for i in np.argsort(-accs)]})
            out['noise'][kind][ds] = rows
    json.dump(out, open(os.path.join(a.out, 'summary.json'), 'w'), indent=1)
    # figures
    try:
        import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
        fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
        ax[0].errorbar(va, vb, xerr=[sd[A][x] if np.isfinite(sd[A][x]) else 0 for x in archs], yerr=[sd[B][x] if np.isfinite(sd[B][x]) else 0 for x in archs], fmt='o', color='#0072B2', ecolor='#999999')
        for x, u, v in zip(archs, va, vb): ax[0].annotate(x, (u, v), fontsize=7, xytext=(3, 3), textcoords='offset points')
        ax[0].set_xlabel(f'{A} test accuracy'); ax[0].set_ylabel(f'{B} test accuracy')
        ax[0].set_title(f"tau-b={tau:.2f} [{out['rank_agreement']['kendall_tau_b']['ci95'][0]:.2f},{out['rank_agreement']['kendall_tau_b']['ci95'][1]:.2f}]  (ImageNot-mini analog)", fontsize=9)
        cols = {'symmetric': '#0072B2', 'confusable_pair': '#D55E00'}; ls = {A: '-', B: '--'}
        for kind in cols:
            for ds in (A, B):
                r = out['noise'][kind][ds]; ax[1].plot([q['rate'] for q in r], [q['tau_vs_clean_same_ds_mean'] for q in r], ls[ds], marker='o', color=cols[kind], label=f'{kind}, {ds}')
        ax[1].set_xlabel('test-label flip rate'); ax[1].set_ylabel('Kendall tau-b vs clean ranking'); ax[1].legend(fontsize=7); ax[1].set_ylim(-0.1, 1.05)
        plt.tight_layout(); plt.savefig(os.path.join(a.out, 'rank_and_noise.png'), dpi=150)
    except Exception as e:
        print('figure skipped:', e)
    ra_ = out['rank_agreement']
    print(open(os.path.join(a.out, 'acc_table.csv')).read())
    print('Kendall tau-b %.3f %s | Spearman %.3f %s | Pearson %.3f slope %.3f' % (ra_['kendall_tau_b']['point'], ra_['kendall_tau_b']['ci95'], ra_['spearman']['point'], ra_['spearman']['ci95'], ra_['pearson_acc']['point'], ra_['slope_B_on_A']['point']))
    print('seed-noise reference tau:', out['seed_noise_reference_tau'])
    print('gains (chrono) pearson %.3f %s spearman %.3f' % (out['gains']['pearson_chrono']['point'], out['gains']['pearson_chrono']['ci95'], out['gains']['spearman_chrono']['point']))
    for kind in ('symmetric', 'confusable_pair'):
        for ds in (A, B):
            print(kind, ds, ' '.join('%.2f:%.2f' % (q['rate'], q['tau_vs_clean_same_ds_mean']) for q in out['noise'][kind][ds]))

if __name__ == '__main__':
    main()
