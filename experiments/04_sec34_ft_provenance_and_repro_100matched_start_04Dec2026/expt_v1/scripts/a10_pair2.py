"""A14 two-level paired bootstrap for A10 arm P (per-request seeds): resamples problem slots AND eval seeds (independently per model), 10,000 draws, seed 0.
Variations pooled over the 5 sets, reported all-items, leak-excluded, and split near-copy / changed-answer / rest (PREREG_AMENDMENT_14 (b)).
Usage: a10_pair2.py <arm> <A> <B> [<A> <B> ...]   (names in results/a10)"""
import gzip, json, sys, os, hashlib
import numpy as np
X = "/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1"
D = "/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026/putnam-axiom/data/Putnam-AXIOM_Variations_v4"
sys.path.insert(0, X + "/scripts"); from leak import LEAK_PSHA
CLS = json.load(open(X + "/results/variation_classes.json"))["classes"]
PS = {}
for r in json.load(open(D + "/test.json")):
    k = int(r["variation"]); iid = f"{r['year']}_{r['id']}" if "year" in r else r["id"]
    PS[(k, hashlib.sha1(r["problem"].encode()).hexdigest()[:12])] = CLS[f"{k}|{iid}"]["class"]
rng = np.random.default_rng(0); arm = sys.argv[1]
def load(n):
    rows = [json.loads(l) for l in gzip.open(f"{X}/results/a10/{n}__{arm}.jsonl.gz", "rt")]
    seeds = sorted({r["seed"] for r in rows}); si = {s: i for i, s in enumerate(seeds)}
    O = np.full((len(seeds), 100), np.nan); V = np.full((len(seeds), 5, 100), np.nan); C = np.full((5, 100), "", dtype=object); LK = np.zeros((5, 100), bool)
    for r in rows:
        if r["split"] == "org": O[si[r["seed"]], r["doc_id"]] = r["em"]
        else:
            k = r["vset"] - 1; V[si[r["seed"]], k, r["doc_id"]] = r["em"]; C[k, r["doc_id"]] = PS[(r["vset"], r["psha"])]; LK[k, r["doc_id"]] = (r["vset"], r["psha"]) in LEAK_PSHA
    return O, V, C, LK, np.mean([r["finish"] == "length" for r in rows]) * 100
def two_level(A, B, mask=None):
    """A,B: [seed, ..., 100] ; mask: boolean [..., 100] selecting cells (same for both models) or None."""
    if mask is not None:
        A = np.where(mask[None], A, np.nan); B = np.where(mask[None], B, np.nan)
    f = lambda M, s, sl: np.nanmean(M[s][..., sl]) if M.ndim == 2 else np.nanmean(M[s][..., sl])
    pt = np.nanmean(A) - np.nanmean(B); st = np.empty(10000)
    for t in range(10000):
        sl = rng.integers(0, 100, 100); sa = rng.integers(0, len(A), len(A)); sb = rng.integers(0, len(B), len(B))
        st[t] = np.nanmean(A[sa][..., sl]) - np.nanmean(B[sb][..., sl])
    return pt * 100, np.percentile(st, 2.5) * 100, np.percentile(st, 97.5) * 100
f3 = lambda g: f"{g[0]:+.1f} [{g[1]:+.1f}, {g[2]:+.1f}]"
args = sys.argv[2:]; L = [f"| comparison (arm {arm}) | seeds | originals | variations all | variations leak-excl | near-copy | changed-answer | rest | gap (orig - var all) |", "|---|---|---|---|---|---|---|---|---|"]
import warnings; warnings.filterwarnings("ignore")
for i in range(0, len(args), 2):
    a, b = args[i], args[i + 1]; Ao, Av, C, LK, ca = load(a); Bo, Bv, _, _, cb = load(b)
    go = two_level(Ao, Bo); gv = two_level(Av, Bv); gx = two_level(Av, Bv, ~LK)
    gc = [two_level(Av, Bv, C == c) for c in ("near_copy", "changed_answer", "rest")]
    # gap: resample jointly (same draws for originals and variations)
    st = np.empty(10000)
    for t in range(10000):
        sl = rng.integers(0, 100, 100); sa = rng.integers(0, len(Ao), len(Ao)); sb = rng.integers(0, len(Bo), len(Bo))
        st[t] = (np.nanmean(Ao[sa][:, sl]) - np.nanmean(Bo[sb][:, sl])) - (np.nanmean(Av[sa][..., sl]) - np.nanmean(Bv[sb][..., sl]))
    gap = ((go[0] - gv[0]), np.percentile(st, 2.5) * 100, np.percentile(st, 97.5) * 100)
    L.append(f"| {a} vs {b} | {len(Ao)}/{len(Bo)} | {np.nanmean(Ao)*100:.1f} vs {np.nanmean(Bo)*100:.1f}: {f3(go)} | {np.nanmean(Av)*100:.1f} vs {np.nanmean(Bv)*100:.1f}: {f3(gv)} | {f3(gx)} | {f3(gc[0])} | {f3(gc[1])} | {f3(gc[2])} | {f3(gap)} |")
print("\n".join(L))
