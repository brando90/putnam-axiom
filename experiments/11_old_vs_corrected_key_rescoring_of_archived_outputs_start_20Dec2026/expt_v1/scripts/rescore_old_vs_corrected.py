#!/usr/bin/env python3
"""Experiment 11: re-score archived model outputs against old vs corrected answer keys (pure CPU, no model calls).

Key sets (all pinned by commit):
  K0  released keys on main (what the archived runs were scored against; equals the stored task solutions).
  K1  audit-branch draft keys and texts (origin/audit/dataset-key-text-fixes-2026-12-10 at AUDIT_SHA): 37 originals and 93 v4 rows with a key change.
  K2  K1 plus the five Experiment 09 proposed originals fixes (patches applied by UB9's dry-run script).
A slot is COMPARABLE under a key set only if the problem text of that set equals the text the model answered (whitespace-normalized);
otherwise the archived answer belongs to an obsolete question, so the slot is excluded from the comparison and counted separately.
Primary grader: mv_v2 (boxed-required math_verify, Experiment 07); secondary: em_v2. Thinking effort is read from the raw logs.
"""
from __future__ import annotations

import argparse
import csv
import gzip
import importlib.util
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from scipy.stats import kendalltau, spearmanr

REPO = Path(__file__).resolve().parents[4]
FRONTIER = REPO / "experiments/02_frontier_models_original_vs_variations_nov2026"
EXTENDED = REPO / "experiments/03_stair_open_and_gemini4_models_original_vs_variations_start_24Nov2026/expt_v1"
UTILS_PATH = REPO / "src/lm_evaluation_harness/tasks/putnam_axiom/utils.py"
AUDIT_REF = "origin/audit/dataset-key-text-fixes-2026-12-10"
PROPOSALS = "experiments/09_lean4_statement_and_key_verification_522_originals_100_templates_start_17Dec2026/expt_v1/proposals"
OUT = Path(__file__).resolve().parents[1] / "results"
BOOT, SEED = 10_000, 20261220
FULL_MODELS = ["astra6", "astra62", "gpt4o", "gpt55", "opus55", "qwen2math7b", "sonnet55"]  # 1,022 slots each


def git_show(ref: str, path: str) -> str:
    return subprocess.run(["git", "-C", str(REPO), "show", f"{ref}:{path}"], check=True, capture_output=True, text=True).stdout


def load_utils():
    spec = importlib.util.spec_from_file_location("pa_utils_v2", UTILS_PATH)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def lastbox(s: str):
    i = s.rfind("\\boxed{")
    if i < 0:
        return None
    j, d = i + 7, 1
    while j < len(s) and d:
        d += {"{": 1, "}": -1}.get(s[j], 0)
        j += 1
    return s[i + 7 : j - 1]


def read_gz(p: Path):
    with gzip.open(p, "rt", encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def model_list():
    meta = json.loads((FRONTIER / "data/models.json").read_text())
    for row in meta:
        yield row["id"], FRONTIER
    for n in ["gemini4_neon_xhigh", "gemini4_argon_high", "gemini4_carbon_high", "glm53", "kimik3", "deepseekv41flash"]:
        yield n, EXTENDED


def build_key_sets(tasks):
    """Return {key: {'K0':(problem,solution),'K1':..., 'K2':...}} for every task key."""
    orig_a = {"O:" + r["id"]: r for r in json.loads(git_show(AUDIT_REF, "data/Putnam_AXIOM_Original_v3.json"))}
    var_a = json.loads(git_show(AUDIT_REF, "data/Putnam-AXIOM_Variations_v4/test.json"))
    # K2: apply the Experiment 09 proposals with UB9's own dry-run script (it refuses to write under data/)
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        for f in ("apply_proposals_dryrun.py", "patches.json"):
            (td / f).write_text(git_show(AUDIT_REF, f"{PROPOSALS}/{f}"))
        (td / "orig_audit.json").write_text(git_show(AUDIT_REF, "data/Putnam_AXIOM_Original_v3.json"))
        subprocess.run([sys.executable, str(td / "apply_proposals_dryrun.py"), "--data", str(td / "orig_audit.json"), "--out", str(td / "patched.json")],
                       check=True, capture_output=True, text=True)
        orig_p = {"O:" + r["id"]: r for r in json.loads((td / "patched.json").read_text())}
    sets = {}
    for k, t in tasks.items():
        if t["set"] == "orig":
            a, p = orig_a[k], orig_p[k]
            sets[k] = {"K0": (t["problem"], t["solution"]), "K1": (a["problem"], a["solution"]), "K2": (p["problem"], p["solution"])}
        else:
            r = var_a[int(k[2:])]
            sets[k] = {"K0": (t["problem"], t["solution"]), "K1": (r["problem"], r["solution"]), "K2": (r["problem"], r["solution"])}
    return sets


def paired_boot_ci(diff: np.ndarray, rng):
    if len(diff) == 0:
        return (float("nan"),) * 3
    idx = rng.integers(0, len(diff), size=(BOOT, len(diff)))
    m = diff[idx].mean(axis=1) * 100
    return float(diff.mean() * 100), float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit-models", type=int, default=0)
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    u = load_utils()
    main_sha = subprocess.run(["git", "-C", str(REPO), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    audit_sha = subprocess.run(["git", "-C", str(REPO), "rev-parse", AUDIT_REF], capture_output=True, text=True).stdout.strip()
    tasks = {t["key"]: t for t in read_gz(FRONTIER / "data/tasks.jsonl.gz")}
    sets = build_key_sets(tasks)
    matched_o = [k for k, t in tasks.items() if t["set"] == "orig" and t["matched100"]]
    matched_v = [f"V:{i * 5:03d}" for i in range(100)]
    var_keys = [k for k in tasks if tasks[k]["set"] == "var"]
    orig_keys = [k for k in tasks if tasks[k]["set"] == "orig"]
    panels = {"A_matched100": (matched_o, matched_v), "B_full": (orig_keys, var_keys)}

    # classification of each key under K1/K2
    meta = {}
    for k, s in sets.items():
        row = {}
        for K in ("K1", "K2"):
            text_same = norm(s[K][0]) == norm(s["K0"][0])
            key_changed = lastbox(s[K][1]) != lastbox(s["K0"][1])
            row[K] = {"text_same": text_same, "key_changed": key_changed, "comparable": text_same}
        meta[k] = row

    rng = np.random.default_rng(SEED)
    slot_rows, summary_rows = [], []
    score_cache = {}
    per_model_scores = {}
    for slug, base in model_list():
        raw = read_gz(base / f"data/raw_outputs/{slug}.jsonl.gz")
        logs = {}
        for r in raw:
            if r["key"] in logs and logs[r["key"]]["ok"]:
                continue
            logs[r["key"]] = r
        model_id, effort = next(iter({(r["model"], r.get("effort")) for r in logs.values()}))
        effort = effort if effort else ("n/a (non-reasoning)" if slug in ("gpt4o", "qwen2math7b") else "default (unset)")
        for pname, (ok_, vk_) in panels.items():
            if pname == "B_full" and slug not in FULL_MODELS:
                continue
            for split, keys in (("orig", ok_), ("var", vk_)):
                for k in keys:
                    row = logs[k]
                    eligible = bool(row["ok"] and not row.get("tool_violation") and (row.get("output") or "").strip())
                    text = row.get("output") or ""
                    i = text.find("Problem:")
                    if i >= 0 and "\\boxed" in text[:i]:
                        text = text[:i]
                    sc = {}
                    for K in ("K0", "K1", "K2"):
                        gold = sets[k][K][1]
                        if K != "K0" and not meta[k][K]["key_changed"]:
                            sc[K] = sc["K0"]  # identical key -> identical score
                            continue
                        if not eligible:
                            sc[K] = (0, 0)
                            continue
                        ck = (slug, k, lastbox(gold) if False else gold)
                        if ck in score_cache:
                            sc[K] = score_cache[ck]
                            continue
                        mv = u.score_math_verify(text, gold, require_boxed=True)
                        cleaned = u.strip_thinking_trace(text)
                        try:
                            ans2 = u.ground_truth_boxed_answer(cleaned)
                        except Exception:
                            ans2 = u.get_generated_answer(cleaned)
                        graw = u.remove_boxed(u.last_boxed_only_string(gold)) if u.last_boxed_only_string(gold) else ""
                        em2 = int(u.is_equiv(ans2, u.normalize_final_answer(graw)))
                        score_cache[ck] = sc[K] = (int(mv), em2)
                    slot_rows.append({
                        "panel": pname, "model": slug, "model_id": model_id, "thinking_effort": effort, "split": split, "key": k, "eligible": int(eligible),
                        "key_changed_K1": int(meta[k]["K1"]["key_changed"]), "text_same_K1": int(meta[k]["K1"]["text_same"]),
                        "key_changed_K2": int(meta[k]["K2"]["key_changed"]), "text_same_K2": int(meta[k]["K2"]["text_same"]),
                        "mv_K0": sc["K0"][0], "mv_K1": sc["K1"][0], "mv_K2": sc["K2"][0], "em_K0": sc["K0"][1], "em_K1": sc["K1"][1], "em_K2": sc["K2"][1],
                    })
        print("scored", slug, flush=True)
        if a.limit_models and len({r["model"] for r in slot_rows}) >= a.limit_models:
            break

    with open(OUT / "slot_scores.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(slot_rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(slot_rows)

    # per model summary + rank stability
    import collections
    by = collections.defaultdict(list)
    for r in slot_rows:
        by[(r["panel"], r["model"], r["split"])].append(r)
    for (pname, slug, split), rows in sorted(by.items()):
        out = {"panel": pname, "model": slug, "thinking_effort": rows[0]["thinking_effort"], "split": split, "n_slots": len(rows)}
        old_all = np.array([r["mv_K0"] for r in rows])
        out["acc_K0_all_pct"] = round(old_all.mean() * 100, 2)
        for K in ("K1", "K2"):
            comp = [r for r in rows if r[f"text_same_{K}"] == 1]
            ch = [r for r in comp if r[f"key_changed_{K}"] == 1]
            d = np.array([r[f"mv_{K}"] - r["mv_K0"] for r in comp], dtype=float)
            m, lo, hi = paired_boot_ci(d, rng)
            out.update({
                f"{K}_n_text_changed_excluded": len(rows) - len(comp), f"{K}_n_comparable": len(comp), f"{K}_n_key_changed_comparable": len(ch),
                f"{K}_acc_old_on_comparable_pct": round(np.mean([r["mv_K0"] for r in comp]) * 100, 2) if comp else "",
                f"{K}_acc_new_on_comparable_pct": round(np.mean([r[f"mv_{K}"] for r in comp]) * 100, 2) if comp else "",
                f"{K}_delta_pp": round(m, 2), f"{K}_delta_ci95_lo": round(lo, 2), f"{K}_delta_ci95_hi": round(hi, 2),
                f"{K}_flips_fail_to_pass": int((d > 0).sum()), f"{K}_flips_pass_to_fail": int((d < 0).sum()),
            })
        summary_rows.append(out)
    with open(OUT / "model_summary.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(summary_rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(summary_rows)

    rank = {}
    for pname in panels:
        for split in ("orig", "var"):
            for K in ("K1", "K2"):
                rows = [r for r in summary_rows if r["panel"] == pname and r["split"] == split]
                if len(rows) < 3:
                    continue
                old = [r[f"{K}_acc_old_on_comparable_pct"] for r in rows]
                new = [r[f"{K}_acc_new_on_comparable_pct"] for r in rows]
                rho = spearmanr(old, new)
                tau = kendalltau(old, new)
                rank[f"{pname}/{split}/{K}"] = {"n_models": len(rows), "spearman": round(float(rho.statistic), 4), "kendall": round(float(tau.statistic), 4),
                                               "max_abs_delta_pp": round(max(abs(r[f"{K}_delta_pp"]) for r in rows), 2),
                                               "order_changed": [r["model"] for r in sorted(rows, key=lambda r: -r[f"{K}_acc_old_on_comparable_pct"])] != [r["model"] for r in sorted(rows, key=lambda r: -r[f"{K}_acc_new_on_comparable_pct"])]}

    # per changed key: how many models match old vs new key (consensus evidence, not a verdict)
    cons = []
    for k in sorted(sets):
        if not meta[k]["K1"]["key_changed"] and not meta[k]["K2"]["key_changed"]:
            continue
        for panel_name, scope in (("A_matched100", set(matched_o) | set(matched_v)), ("B_full", None)):
            rs = [r for r in slot_rows if r["key"] == k and r["panel"] == panel_name and r["eligible"] == 1]
            if not rs:
                continue
            cons.append({"panel": panel_name, "key": k, "old_key": lastbox(sets[k]["K0"][1]), "K1_key": lastbox(sets[k]["K1"][1]), "K2_key": lastbox(sets[k]["K2"][1]),
                         "text_same_K1": int(meta[k]["K1"]["text_same"]), "text_same_K2": int(meta[k]["K2"]["text_same"]), "n_models": len(rs),
                         "n_match_old": sum(r["mv_K0"] for r in rs), "n_match_K1": sum(r["mv_K1"] for r in rs), "n_match_K2": sum(r["mv_K2"] for r in rs)})
    with open(OUT / "changed_keys_model_consensus.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(cons[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(cons)

    counts = {}
    for K in ("K1", "K2"):
        counts[K] = {"orig_key_changed": sum(1 for k in orig_keys if meta[k][K]["key_changed"]), "orig_text_changed": sum(1 for k in orig_keys if not meta[k][K]["text_same"]),
                     "var_key_changed": sum(1 for k in var_keys if meta[k][K]["key_changed"]), "var_text_changed": sum(1 for k in var_keys if not meta[k][K]["text_same"]),
                     "matched_orig_key_changed": sum(1 for k in matched_o if meta[k][K]["key_changed"]), "matched_var_key_changed": sum(1 for k in matched_v if meta[k][K]["key_changed"]),
                     "matched_orig_text_changed": sum(1 for k in matched_o if not meta[k][K]["text_same"]), "matched_var_text_changed": sum(1 for k in matched_v if not meta[k][K]["text_same"])}
    (OUT / "rank_stability.json").write_text(json.dumps({"main_sha": main_sha, "audit_sha": audit_sha, "counts": counts, "rank_stability": rank}, indent=1) + "\n")
    print(json.dumps({"counts": counts, "rank": rank}, indent=1))


if __name__ == "__main__":
    main()
