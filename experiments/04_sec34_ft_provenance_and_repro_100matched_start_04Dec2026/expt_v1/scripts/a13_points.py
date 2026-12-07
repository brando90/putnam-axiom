#!/usr/bin/env python3
"""A13: recompute val curves, preregistered scoring points and the best-behaved LR from trainer_state.json (CPU only).
Bug being fixed: run_a13_arm.sh matched checkpoints by `abs(epoch-round(epoch))<1e-3`, but HF reports epoch=step/14.6875 (0.953, 1.906, ...)
for 14 updates per stop-rule epoch, so every a13_points.txt was empty and val_curve.json had colliding round(epoch) keys.
Fix: stop-rule epoch k = global_step / steps_per_epoch, steps_per_epoch = decision.global_step / decision.converged_epoch (exact integer).
Selection uses curves only (never Putnam scores or the probe), per PREREG_AMENDMENT_13/14."""
import json, glob, os, sys
W = "/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026"
GRID = ["lr1e-6", "lr3e-6", "lr1e-5", "lr3e-5", "lr1e-4", "lr3e-4", "lr1e-3"]
KNOB = ["lr1e-3-b8w50", "lr1e-3-b32w0", "lr1e-3-b8w0"]
WRITE = "--write" in sys.argv
out = {}
for arm in GRID + KNOB:
    d = f"{W}/runs/train_A13_{arm}"
    sd = json.load(open(f"{d}/stop_decision.json"))
    dec = sd["decision"]; conv = dec["converged_epoch"]; spe = dec["global_step"] // conv
    assert spe * conv == dec["global_step"], (arm, dec)
    cks = {}
    for c in glob.glob(f"{d}/checkpoint-*"):
        step = int(c.rsplit("-", 1)[1])
        if step % spe == 0 and os.path.exists(f"{c}/adapter_model.safetensors"): cks[step // spe] = c
    best = max(glob.glob(f"{d}/checkpoint-*"), key=lambda c: int(c.rsplit("-", 1)[1]))
    hist = json.load(open(f"{best}/trainer_state.json"))["log_history"]
    val = {}
    for h in hist:
        if "eval_loss" in h:
            k = h["step"] / spe
            if abs(k - round(k)) < 1e-6: val[round(k)] = h["eval_loss"]
            else: val.setdefault("offgrid", []).append((h["step"], h["eval_loss"]))
    vnum = {k: v for k, v in val.items() if k != "offgrid"}
    diverged = dec["reason"].startswith("DIVERGED")
    valopt_any = min(vnum, key=vnum.get) if vnum else None
    valopt = min((k for k in vnum if k in cks), key=lambda k: vnum[k], default=None)
    pts = {k: "fixed" for k in (1, 3, 10, 20, 50) if k in cks and k <= conv}
    for k in range(10, 50, 5):
        if k in cks and k <= conv and k not in pts: pts[k] = "mid"
    ctag = "div" if diverged else ("cap" if conv == 50 else "conv")
    if conv in cks: pts[conv] = (pts.get(conv, "") + "+" + ctag).strip("+")
    if valopt is not None: pts[valopt] = (pts.get(valopt, "") + "+valopt").strip("+")
    out[arm] = dict(steps_per_epoch=spe, conv=conv, reason=dec["reason"], diverged=diverged, n_ckpt=len(cks), n_val=len(vnum),
                    val_min=vnum[valopt_any] if vnum else None, valopt_any=valopt_any, valopt_saved=valopt,
                    val_final=vnum.get(max(vnum)) if vnum else None, offgrid=len(val.get("offgrid", [])),
                    points={k: (cks[k], t) for k, t in sorted(pts.items())})
    if WRITE:
        json.dump({"epoch_eval_loss": {str(k): v for k, v in sorted(vnum.items())}, "steps_per_epoch": spe,
                   "note": "recomputed from trainer_state log_history, step/steps_per_epoch"}, open(f"{d}/val_curve_fixed.json", "w"), indent=1)
        with open(f"{d}/a13_points.txt", "w") as f:
            for k, (c, t) in sorted(out[arm]["points"].items()): f.write(f"{k} {c} {t}\n")
# best-behaved LR among the 7 grid arms: non-diverged, lowest MINIMUM val loss over all logged epochs (prereg rule)
cand = [(out[a]["val_min"], a) for a in GRID if not out[a]["diverged"] and out[a]["val_min"] is not None]
best_arm = min(cand)[1]
print(f"{'arm':14} {'conv':>4} {'spe':>3} {'ckpts':>5} {'nval':>4} {'min val (epoch)':>16} {'final val':>9}  points")
for a in GRID + KNOB:
    o = out[a]
    ps = ",".join(f"{k}:{t}" for k, (c, t) in o["points"].items())
    print(f"{a:14} {o['conv']:>4} {o['steps_per_epoch']:>3} {o['n_ckpt']:>5} {o['n_val']:>4} {o['val_min']:.4f} (e{o['valopt_any']}, saved e{o['valopt_saved']})  {o['val_final']:.4f}  {ps}  [{o['reason'][:40]}] off={o['offgrid']}")
print("BEST-BEHAVED LR (prereg rule, recomputed):", best_arm, "min val", out[best_arm]["val_min"])
print("OLD a13_best_lr.txt said:", open(f"{W}/dispatch/a13_best_lr.txt").read().strip())
json.dump({"best_arm": best_arm, "arms": {a: {k: v for k, v in o.items()} for a, o in out.items()}}, open(f"{W}/tmp/a13_points_summary.json", "w"), indent=1, default=str)
n = {"full": 0, "fixed": 0, "mid": 0}
for a in GRID + KNOB:
    for k, (c, t) in out[a]["points"].items():
        n["full" if any(x in t for x in ("conv", "valopt", "div", "cap")) else ("fixed" if "fixed" in t else "mid")] += 1
print("point counts:", n, "WRITE" if WRITE else "(dry run)")
