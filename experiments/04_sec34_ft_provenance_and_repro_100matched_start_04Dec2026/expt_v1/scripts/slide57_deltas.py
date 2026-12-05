#!/usr/bin/env python3
"""Paired two-level delta CIs (FT minus matched base) for every slide-57 cell. No new runs."""
import gzip, json, glob, os
import numpy as np

X = "/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1"
EV = X + "/results/a12_eval"
A10 = X + "/results/a10"
OUT = X + "/results/SLIDE57_ABS_ACCURACIES_05Dec2026.md"
rng = np.random.default_rng(0)
N_BOOT = 10000

def load_snap(cell):
    S = {}
    for f in sorted(glob.glob(f"{EV}/{cell}_seed*.jsonl")):
        for l in open(f):
            r = json.loads(l)
            S.setdefault(r["seed"], []).append(r)
    return S

def mat_snap(S, split):
    seeds = sorted(S)
    ids = sorted({r["id"] for r in S[seeds[0]] if r["split"] == split})
    M = np.full((len(seeds), len(ids)), np.nan)
    ix = {i: k for k, i in enumerate(ids)}
    for a, s in enumerate(seeds):
        for r in S[s]:
            if r["split"] == split:
                M[a, ix[r["id"]]] = r["exact_match"]
    return M, ids, seeds

def load_a10(name, arm):
    fn_rs = f"{A10}/{name}-rs__{arm}.jsonl.gz"
    fn = f"{A10}/{name}__{arm}.jsonl.gz"
    path = fn_rs if os.path.exists(fn_rs) else fn
    if not os.path.exists(path):
        return None
    org, var = {}, {}
    with gzip.open(path, "rt") as f:
        for l in f:
            r = json.loads(l)
            store = org if r["split"] == "org" else var
            store.setdefault((r["seed"], r["vset"]), {})[r["doc_id"]] = r["em"]
    def to_mat(store):
        keys = list(store)
        seeds = sorted({k[0] for k in keys})
        ids = sorted({i for k in keys for i in store[k]})
        M = np.full((len(seeds), len(ids)), np.nan)
        ix = {i: j for j, i in enumerate(ids)}
        sx = {s: a for a, s in enumerate(seeds)}
        acc = {(s, i): [] for s in seeds for i in ids}
        for (s, vset), d in store.items():
            if s not in sx:
                continue
            for i, v in d.items():
                if i in ix:
                    acc[(s, i)].append(v)
        for (s, i), vs in acc.items():
            if vs:
                M[sx[s], ix[i]] = float(np.mean(vs))
        return M, ids, seeds
    Mo, io, so = to_mat(org)
    Mv, iv, sv = to_mat(var)
    return {"org": (Mo, io, so), "var": (Mv, iv, sv)}

def two_level(MA, ia, MB, ib):
    """Paired on problem ids; seeds resampled independently per model."""
    common = sorted(set(ia) & set(ib))
    xa = {i: k for k, i in enumerate(ia)}
    xb = {i: k for k, i in enumerate(ib)}
    MA = MA[:, [xa[i] for i in common]]
    MB = MB[:, [xb[i] for i in common]]
    keep = np.isfinite(MA).any(0) & np.isfinite(MB).any(0)
    MA, MB = MA[:, keep], MB[:, keep]
    n = MA.shape[1]
    pt = float(np.nanmean(MA) - np.nanmean(MB))
    st = np.empty(N_BOOT)
    for t in range(N_BOOT):
        sl = rng.integers(0, n, n)
        sa = rng.integers(0, MA.shape[0], MA.shape[0])
        sb = rng.integers(0, MB.shape[0], MB.shape[0])
        st[t] = np.nanmean(MA[np.ix_(sa, sl)]) - np.nanmean(MB[np.ix_(sb, sl)])
    lo, hi = np.percentile(st, [2.5, 97.5])
    base = float(np.nanmean(MB)) * 100
    ft = float(np.nanmean(MA)) * 100
    return base, ft, pt * 100, lo * 100, hi * 100, MA.shape[0], MB.shape[0], n

def fmt(d):
    if d is None:
        return "pending"
    base, ft, pt, lo, hi, nsf, nsb, n = d
    sign = f"{pt:+.1f}"
    return f"{base:.1f}% → {ft:.1f}% (Δ {sign} pts [{lo:+.1f}, {hi:+.1f}])"

def cell(o, v):
    if o is None or v is None:
        return "pending"
    return f"O {fmt(o)};  V {fmt(v)}"

PAIRS = [
    ("7B L vs base 7B", "L7", "base7B", "L-conv", "base7B"),
    ("14B L vs base 14B", "L14", "base14B", "L14-conv", "base14B"),
    ("ck800 vs base 14B", "ck800", "base14B", "ck800", "base14B"),
]
COLS = [
    ("eric_train", "a12", "eric_train"),
    ("train_noprefix", "a12", "train_noprefix"),
    ("p_raw", "a12", "p_raw"),
    ("a10_P", "a10", "P"),
    ("hpost", "a10", "Hpost"),
]

rows = []
for label, ft12, b12, ft10, b10 in PAIRS:
    rec = {"pair": label}
    for cname, src, key in COLS:
        if src == "a12":
            A = load_snap(f"A12-{ft12}-{key}")
            B = load_snap(f"A12-{b12}-{key}")
            if not A or not B or len(A) < 5 or len(B) < 5:
                rec[cname] = None
                continue
            ao, iao, _ = mat_snap(A, "original")
            bo, ibo, _ = mat_snap(B, "original")
            av, iav, _ = mat_snap(A, "variation")
            bv, ibv, _ = mat_snap(B, "variation")
            rec[cname] = (two_level(ao, iao, bo, ibo), two_level(av, iav, bv, ibv))
        else:
            A = load_a10(ft10, key)
            B = load_a10(b10, key)
            if not A or not B:
                rec[cname] = None
                continue
            rec[cname] = (
                two_level(A["org"][0], A["org"][1], B["org"][0], B["org"][1]),
                two_level(A["var"][0], A["var"][1], B["var"][0], B["var"][1]),
            )
    rows.append(rec)

L = []
p = lambda *a: L.append(" ".join(str(x) for x in a))
p("## Paired deltas (fine-tuned minus matched base)")
p()
p("Added 2026-12-05, 2:30 PM PT from the same on-disk files (no new runs). Each cell is `base % → FT % (Δ pts [95% CI])`. The CI is a two-level paired bootstrap: problems are resampled together across the two models, eval seeds are resampled independently per model (10,000 draws, seed 0). This is the same method as A12 / A14. A10 Hpost and A10 P have 3 eval seeds, so the seed half of those intervals is coarser than the 5-seed A12 columns. A10 P averages five variation sets per problem; A12 and Hpost use variation set 1 only.")
p()
p("| pair | training template (A12 eric_train; 5 seeds; set 1) | training template, no prefix (A12; 5 seeds; set 1) | Eric's 0-shot P (A12; 5 seeds; set 1) | Eric's 0-shot P (A10; 3 seeds; 5 sets) | 4-shot harness Hpost (A10; 3 seeds; set 1) |")
p("|---|---|---|---|---|---|")
for rec in rows:
    p("| {pair} | {et} | {np_} | {p12} | {p10} | {hp} |".format(
        pair=rec["pair"],
        et=cell(*rec["eric_train"]) if rec.get("eric_train") else "pending",
        np_=cell(*rec["train_noprefix"]) if rec.get("train_noprefix") else "pending",
        p12=cell(*rec["p_raw"]) if rec.get("p_raw") else "pending",
        p10=cell(*rec["a10_P"]) if rec.get("a10_P") else "pending",
        hp=cell(*rec["hpost"]) if rec.get("hpost") else "pending",
    ))
p()

text = open(OUT).read()
if "## Paired deltas (fine-tuned minus matched base)" in text:
    # replace prior delta section if re-run
    i = text.index("## Paired deltas (fine-tuned minus matched base)")
    text = text[:i].rstrip() + "\n\n"
open(OUT, "w").write(text + "\n".join(L) + "\n")
print("\n".join(L))
print("WROTE", OUT)
