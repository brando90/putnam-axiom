#!/usr/bin/env python3
"""Absolute accuracies with two-level 95% CIs for slide 57 speaker notes. No new runs."""
import gzip, json, glob, os, sys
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
    return M

def load_a10(name, arm, sets=None):
    # prefer -rs if present
    fn_rs = f"{A10}/{name}-rs__{arm}.jsonl.gz"
    fn = f"{A10}/{name}__{arm}.jsonl.gz"
    path = fn_rs if os.path.exists(fn_rs) else fn
    if not os.path.exists(path):
        return None, path
    org, var = {}, {}
    with gzip.open(path, "rt") as f:
        for l in f:
            r = json.loads(l)
            store = org if r["split"] == "org" else var
            store.setdefault((r["seed"], r["vset"]), {})[r["doc_id"]] = r["em"]
    def to_mat(store, keep_sets):
        keys = [k for k in store if keep_sets is None or k[1] in keep_sets]
        seeds = sorted({k[0] for k in keys})
        ids = sorted({i for k in keys for i in store[k]})
        # average over requested sets for each (seed, id)
        M = np.full((len(seeds), len(ids)), np.nan)
        ix = {i: j for j, i in enumerate(ids)}
        sx = {s: a for a, s in enumerate(seeds)}
        acc = {(s, i): [] for s in seeds for i in ids}
        for (s, vset), d in store.items():
            if keep_sets is not None and vset not in keep_sets:
                continue
            if s not in sx:
                continue
            for i, v in d.items():
                if i in ix:
                    acc[(s, i)].append(v)
        for (s, i), vs in acc.items():
            if vs:
                M[sx[s], ix[i]] = float(np.mean(vs))
        return M, seeds, ids
    if sets is None:
        # originals use vset 0 typically; variations all sets present
        Mo, so, io = to_mat(org, None)
        # variation sets actually present
        vsets = sorted({k[1] for k in var})
        Mv, sv, iv = to_mat(var, vsets)
        return {"org": Mo, "var": Mv, "n_seeds": Mo.shape[0], "n_org": Mo.shape[1], "n_var": Mv.shape[1], "vsets": vsets, "path": os.path.basename(path)}, path
    return None, path

def abs_ci(M, n=N_BOOT):
    """Two-level bootstrap: resample problems and seeds. Returns (mean, lo, hi) in percent, plus n_seed, n_prob, n_nan."""
    if M is None or M.size == 0:
        return None
    keep = np.isfinite(M).any(0)
    M = M[:, keep]
    n_s, n_p = M.shape
    pt = float(np.nanmean(M))
    st = np.empty(n)
    for t in range(n):
        sl = rng.integers(0, n_p, n_p)
        sa = rng.integers(0, n_s, n_s)
        st[t] = np.nanmean(M[np.ix_(sa, sl)])
    lo, hi = np.percentile(st, [2.5, 97.5])
    return pt * 100, lo * 100, hi * 100, n_s, n_p

def fmt(c):
    if c is None:
        return "pending"
    m, lo, hi, ns, np_ = c
    return f"{m:.1f} [{lo:.1f}, {hi:.1f}] (n={np_}, {ns} seeds)"

def pair(co, cv):
    if co is None or cv is None:
        return "pending"
    mo, lo, ho, ns, npo = co
    mv, lv, hv, nsv, npv = cv
    return f"O {mo:.1f} [{lo:.1f}, {ho:.1f}]  /  V {mv:.1f} [{lv:.1f}, {hv:.1f}]  (n_O={npo}, n_V={npv}, {ns} seeds)"

MODELS = [
    ("base 7B", "base7B", "base7B"),
    ("7B L", "L7", "L-conv"),
    ("base 14B", "base14B", "base14B"),
    ("14B L", "L14", "L14-conv"),
    ("ck800", "ck800", "ck800"),
]

rows = []
raw = {}
for label, a12, a10 in MODELS:
    rec = {"model": label}
    for fmt_name, cell_suf in (("eric_train", "eric_train"), ("train_noprefix", "train_noprefix"), ("p_raw", "p_raw")):
        S = load_snap(f"A12-{a12}-{cell_suf}")
        if not S or len(S) < 5:
            rec[fmt_name] = None
            rec[fmt_name + "_detail"] = f"incomplete ({0 if not S else len(S)} seeds)"
            continue
        Mo = mat_snap(S, "original")
        Mv = mat_snap(S, "variation")
        rec[fmt_name] = (abs_ci(Mo), abs_ci(Mv))
    # A10 P: 3 seeds, 5 sets
    d, path = load_a10(a10, "P")
    if d:
        rec["a10_P"] = (abs_ci(d["org"]), abs_ci(d["var"]))
        rec["a10_P_meta"] = d
    else:
        rec["a10_P"] = None
    # A10 Hpost: 3 seeds, set 1
    d2, path2 = load_a10(a10, "Hpost")
    if d2:
        rec["a10_Hpost"] = (abs_ci(d2["org"]), abs_ci(d2["var"]))
        rec["a10_Hpost_meta"] = d2
    else:
        rec["a10_Hpost"] = None
    rows.append(rec)

L = []
p = lambda *a: L.append(" ".join(str(x) for x in a))
p("# Absolute accuracies for slide 57 speaker notes")
p()
p("Written 2026-12-05, 2:25 PM PT from files already on disk (no new runs). Accuracies are percent exact match. 95% CIs are a two-level bootstrap that resamples problems and eval seeds (10,000 draws, seed 0), the same method as A14 / A12 gains. O = originals, V = variations (preregistered all-items reading). Evaluation is always the 100 matched originals and their variations — not the full 522.")
p()
p("| model | training template (A12 eric_train; 5 seeds; variation set 1) | training template, no prefix (A12 train_noprefix; 5 seeds; set 1) | Eric's 0-shot P (A12; 5 seeds; set 1) | Eric's 0-shot P (A10; 3 seeds; 5 variation sets) | 4-shot harness Hpost (A10; 3 seeds; set 1) |")
p("|---|---|---|---|---|---|")
for rec in rows:
    p("| {model} | {et} | {np_} | {p12} | {p10} | {hp} |".format(
        model=rec["model"],
        et=pair(*rec["eric_train"]) if rec.get("eric_train") else "pending",
        np_=pair(*rec["train_noprefix"]) if rec.get("train_noprefix") else "pending",
        p12=pair(*rec["p_raw"]) if rec.get("p_raw") else "pending",
        p10=pair(*rec["a10_P"]) if rec.get("a10_P") else "pending",
        hp=pair(*rec["a10_Hpost"]) if rec.get("a10_Hpost") else "pending",
    ))
p()
p("A12 P and A10 P differ in seeds (5 vs 3) and in how many variation sets are averaged (set 1 vs sets 1–5). They are not interchangeable; both are shown. A10 P used the `-rs` clean rescores for base 7B and 7B L. Hpre is omitted because it is output-identical to Hpost (A10 R4, difference 0.0).")
p()
p("## What the L-run models were trained on")
p()
p("The L runs (7B L = `runs/train_LC`, 14B L = `runs/train_LC_14B`) were fine-tuned on **all 522 original problems** in `Putnam_AXIOM_Original_v3.json` (`historical_train_on_all_522: true`; `holdout.train_n=522`). All 100 matched evaluation originals are inside that 522 (`matched_ids_found_in_train: 100`). They were not trained only on the 100-item eval slice. Loss is full-text (instruction + problem + solution; pad labels −100). The stop rule, applied to the epoch-mean train loss, is: stop at the end of epoch e if (a) that mean is ≤ 0.03, or (b) the relative improvement is < 1% for 2 consecutive epochs; cap 50 epochs. 7B L stopped at **epoch 49** (relative improvement < 1% for 2 consecutive epochs; step 3250). 14B L stopped at **epoch 23** (epoch-mean loss 0.0290 ≤ 0.03; step 1518). Checkpoints were not chosen by test score. Source: each run's `resolved_config.json` and `stop_decision.json`.")
p()
p("## Meaning of L vs M")
p()
p("**L (LC) is full-text loss**: next-token loss on the instruction, the problem, and the solution. **M (MC) is prompt-masked loss**: tokens before the solution marker are set to −100, so loss is only on the solution. Both are LoRA fine-tunes of the same 7B base, on the same 522 originals, with the same stop rule; 7B M stopped at epoch 34 (loss 0.0261 ≤ 0.03). The slide table uses the L runs (and ck800). Source: `resolved_config.json` (`loss: full_text` vs `prompt_masked`) and PREREG_AMENDMENT_03.")
p()
p("## Exact model names")
p()
p("Base 7B, 7B L, and 7B M: `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B`. Base 14B, 14B L, and ck800: `deepseek-ai/DeepSeek-R1-Distill-Qwen-14B`. ck800 is Eric's recovered LoRA adapter at `checkpoint-800`, loaded on the 14B base (48 layers, q_proj width 5120). Source: each adapter's `adapter_config.json` `base_model_name_or_path`.")
p()
p("## File sources")
p()
p("- A12 cells: `expt_v1/results/a12_eval/A12-{base7B,L7,base14B,L14,ck800}-{eric_train,train_noprefix,p_raw}_seed{0-4}.jsonl`")
p("- A10 P: `expt_v1/results/a10/{base7B-rs,L-conv-rs,base14B,L14-conv,ck800}__P.jsonl.gz`")
p("- A10 Hpost: `expt_v1/results/a10/{base7B,L-conv,base14B,L14-conv,ck800}__Hpost.jsonl.gz`")
p("- Script: this file was produced by `abs_acc.py` (committed beside the table).")

open(OUT, "w").write("\n".join(L) + "\n")
print("\n".join(L))
print("WROTE", OUT)
