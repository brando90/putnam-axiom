"""A10 analysis (rules R1-R6 of PREREG_AMENDMENT_10). Usage: python analyze_a10.py <results/a10 dir> <out_prefix>"""
import glob, gzip, json, os, sys, statistics as st
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from leak import LEAK_PSHA
D, OUTP = sys.argv[1], sys.argv[2]
rng = np.random.default_rng(0)
EXPECT_SETS = {"P": [1, 2, 3, 4, 5], "Hpre": [1, 2, 3, 4, 5], "Hpost": [1]}
SKIPPED = []
def read_ok(fn):
    """Full gzip read; returns rows or None if the file is truncated/corrupt (A10 truncation incident, 12-05 10:32/10:37 PT)."""
    try:
        with gzip.open(fn, "rt") as f: return [json.loads(l) for l in f]
    except Exception as e:
        SKIPPED.append((os.path.basename(fn), f"unreadable: {type(e).__name__}")); return None
def load():
    R = {}; files = sorted(glob.glob(f"{D}/*__*.jsonl.gz"))
    # a "-rs" clean rescore replaces the same-name original for that arm, whatever the original's state
    rs = {(os.path.basename(f)[:-9].split("__")[0][:-3], os.path.basename(f)[:-9].split("__")[1]) for f in files if os.path.basename(f)[:-9].split("__")[0].endswith("-rs")}
    for fn in files:
        name, arm = os.path.basename(fn)[:-9].split("__")
        canon = name[:-3] if name.endswith("-rs") else name
        if not name.endswith("-rs") and (name, arm) in rs:
            SKIPPED.append((os.path.basename(fn), "superseded by -rs rescore")); continue
        try:
            if json.load(open(f"{D}/{name}__summary.json"))["arms"].get(arm) != "done": continue
        except Exception: continue
        rows = read_ok(fn)
        if not rows: continue
        org = {}; var = {}; varx = {}; fin = []; nt = []; nleak = 0
        for r in rows:
            (org if r["split"] == "org" else var).setdefault((r["seed"], r["vset"]), {})[r["doc_id"]] = r["em"]
            if r["split"] != "org":
                lk = (r["vset"], r["psha"]) in LEAK_PSHA; nleak += lk
                varx.setdefault((r["seed"], r["vset"]), {})[r["doc_id"]] = float("nan") if lk else r["em"]
            fin.append(r["finish"] == "length"); nt.append(r["ntok"])
        seeds = sorted({k[0] for k in org}); sets = sorted({k[1] for k in var})
        complete = (len(seeds) == 3 and sets == EXPECT_SETS[arm] and all(len(v) == 100 for v in list(org.values()) + list(var.values()))
                    and len(var) == 3 * len(sets))
        if not complete:
            SKIPPED.append((os.path.basename(fn), f"incomplete: seeds {seeds} sets {sets}")); continue
        R[(canon, arm)] = dict(org=org, var=var, varx=varx, nleak=nleak, cap=float(np.mean(fin)), med=float(np.median(nt)), seeds=seeds, sets=sets,
                               complete=True, src=os.path.basename(fn))
    return R
def mat(d, keys):
    return np.array([[d[k][i] for i in range(100)] for k in keys if k in d and len(d[k]) == 100], float)  # cells x 100
def acc_slots(c, which):
    d = c[which]; M = mat(d, sorted(d))
    if not len(M): return None
    return np.nanmean(M, 0) if which == "varx" else M.mean(0)  # per-slot mean over seeds/sets
def boot(a, b, n=10000):
    """a,b per-slot vectors (len 100); returns mean diff and 95% CI of mean(a)-mean(b) with paired resampling of slots."""
    d = a - b; d = d[np.isfinite(d)]; m = len(d); idx = rng.integers(0, m, (n, m))
    s = d[idx].mean(1); return d.mean() * 100, np.percentile(s, 2.5) * 100, np.percentile(s, 97.5) * 100
def boot_gap(ao, bo, av, bv, n=10000):
    """(originals gain) - (variations gain); org and var slots resampled independently (conservative)."""
    do = ao - bo; dv = av - bv; dv = dv[np.isfinite(dv)]
    i1 = rng.integers(0, len(do), (n, len(do))); i2 = rng.integers(0, len(dv), (n, len(dv)))
    g = do[i1].mean(1) - dv[i2].mean(1); return (do.mean() - dv.mean()) * 100, np.percentile(g, 2.5) * 100, np.percentile(g, 97.5) * 100
R = load(); L = []
def p(*a): L.append(" ".join(str(x) for x in a))
def cell(name, arm):
    c = R.get((name, arm)); 
    if not c: return None
    o = acc_slots(c, "org"); v = acc_slots(c, "var")
    so = [mat(c["org"], [(s, 0)]).mean() * 100 for s in c["seeds"] if (s, 0) in c["org"]]
    return c, o, v, so
names = sorted({n for n, _ in R}, key=lambda s: (("14" in s) or s == "ck800", s))
p("## A10 table: Eric's pinned pipeline (P) and harness arms, 3 seeds, merged fp16 models\n")
p("| checkpoint | arm | originals % (seeds) | variations % (mean of sets) | variations % leak-excluded | gap | per-set var % | capped % | median tokens | complete |"); p("|---|---|---|---|---|---|---|---|---|---|")
for n in names:
    for arm in ("P", "Hpost", "Hpre"):
        x = cell(n, arm)
        if not x: continue
        c, o, v, so = x
        persets = " ".join(f"{k}:{mat(c['var'], [(s, k) for s in c['seeds']]).mean() * 100:.0f}" for k in c["sets"])
        p(f"| {n} | {arm} | {o.mean()*100:.1f} ({', '.join(f'{s:.0f}' for s in so)}) | {v.mean()*100:.1f} | {np.nanmean(acc_slots(c, 'varx'))*100:.1f} (leaked rows {c['nleak']}) | {(o.mean()-v.mean())*100:+.1f} | {persets} | {c['cap']*100:.0f} | {c['med']:.0f} | {'yes' if c['complete'] else 'NO'} |")
p("\n## R1: base 7B in P vs Eric 15.4 (12.2 to 18.6) originals, 11.8 variations; paper 23 / 12")
x = cell("base7B", "P")
if x: p(f"ours: originals {x[1].mean()*100:.1f}, variations {x[2].mean()*100:.1f}; inside Eric interval: {12.2 <= x[1].mean()*100 <= 18.6}")
p("\n## R2/R3: gains vs base in P (95% CI, paired bootstrap on 100 slots)\n")
p("| checkpoint | ref | originals gain | variations gain | originals gain minus variations gain | R2 verdict | variations gain leak-excl | gap leak-excl | R2 leak-excl |"); p("|---|---|---|---|---|---|---|---|---|")
def ref_of(n): return "base14B" if (n in ("ck800", "L14-conv")) else "base7B"
for n in names:
    if n in ("base7B", "base14B"): continue
    a, b = cell(n, "P"), cell(ref_of(n), "P")
    if not a or not b: continue
    go = boot(a[1], b[1]); gv = boot(a[2], b[2]); gg = boot_gap(a[1], b[1], a[2], b[2])
    v = "SUPPORTED" if (go[1] > 0 and gg[1] > 0) else ("PARTIAL" if go[1] > 0 else "NOT SUPPORTED")
    ax = acc_slots(a[0], "varx"); bx = acc_slots(b[0], "varx"); gvx = boot(ax, bx); ggx = boot_gap(a[1], b[1], ax, bx)
    vx = "SUPPORTED" if (go[1] > 0 and ggx[1] > 0) else ("PARTIAL" if go[1] > 0 else "NOT SUPPORTED")
    p(f"| {n} | {ref_of(n)} | {go[0]:+.1f} [{go[1]:+.1f}, {go[2]:+.1f}] | {gv[0]:+.1f} [{gv[1]:+.1f}, {gv[2]:+.1f}] | {gg[0]:+.1f} [{gg[1]:+.1f}, {gg[2]:+.1f}] | {v} | {gvx[0]:+.1f} [{gvx[1]:+.1f}, {gvx[2]:+.1f}] | {ggx[0]:+.1f} [{ggx[1]:+.1f}, {ggx[2]:+.1f}] | {vx} |")
p("\n## R4: harness-version effect, Hpre minus Hpost (originals, variation set 1)\n"); p("| checkpoint | originals diff | var set 1 diff |"); p("|---|---|---|")
for n in names:
    a, b = cell(n, "Hpre"), cell(n, "Hpost")
    if not a or not b: continue
    do = boot(a[1], b[1]); av = acc_slots({"v": {k: v for k, v in a[0]["var"].items() if k[1] == 1}}, "v"); bv = acc_slots({"v": {k: v for k, v in b[0]["var"].items() if k[1] == 1}}, "v")
    dv = boot(av, bv)
    p(f"| {n} | {do[0]:+.1f} [{do[1]:+.1f}, {do[2]:+.1f}] | {dv[0]:+.1f} [{dv[1]:+.1f}, {dv[2]:+.1f}] |")
p("\n## R5: prompt-format effect, P (0-shot raw) minus Hpost (4-shot), originals and variation set 1\n"); p("| checkpoint | originals diff | var set 1 diff |"); p("|---|---|---|")
for n in names:
    a, b = cell(n, "P"), cell(n, "Hpost")
    if not a or not b: continue
    do = boot(a[1], b[1]); av = acc_slots({"v": {k: v for k, v in a[0]["var"].items() if k[1] == 1}}, "v"); bv = acc_slots({"v": {k: v for k, v in b[0]["var"].items() if k[1] == 1}}, "v")
    dv = boot(av, bv); p(f"| {n} | {do[0]:+.1f} [{do[1]:+.1f}, {do[2]:+.1f}] | {dv[0]:+.1f} [{dv[1]:+.1f}, {dv[2]:+.1f}] |")
p("\n## R6: A09 no-op vs base 7B in P\n")
a, b = cell("A09-lr0-e1", "P"), cell("base7B", "P")
if a and b:
    d = boot(a[1], b[1]); dv = boot(a[2], b[2]); p(f"originals diff {d[0]:+.1f} [{d[1]:+.1f}, {d[2]:+.1f}], variations diff {dv[0]:+.1f} [{dv[1]:+.1f}, {dv[2]:+.1f}] -> no-op OK: {d[1] <= 0 <= d[2] and dv[1] <= 0 <= dv[2]}")
else: p("not scored yet")
p("\n## Files used / skipped\n"); [p(f"- used `{c['src']}`") for c in R.values()]; [p(f"- skipped `{f}`: {why}") for f, why in SKIPPED]
tmp = OUTP + ".md.tmp"; open(tmp, "w").write("\n".join(L)); os.replace(tmp, OUTP + ".md"); print("\n".join(L))
