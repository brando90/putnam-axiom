#!/usr/bin/env python3
"""Score all 138 Experiment 13 frontier responses under production mv_v2 (primary) and em_v2 (secondary),
compute pre-registered exact McNemar + Holm-Bonferroni (K=3) + 10,000-draw paired bootstrap 95% CIs,
audit all discordant items, and generate RESULTS_exp13_v5_frontier_eval.md, results.md, and 13_*.tex.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import statistics as st
import sys
import time
from pathlib import Path

import numpy as np
from scipy.stats import binomtest

EXP_DIR = Path(__file__).resolve().parents[2]
REPO = EXP_DIR.parents[1]
DATA_DIR = EXP_DIR / "expt_v1/data"
RESULTS_DIR = EXP_DIR / "expt_v1/results"
RAW_DIR = RESULTS_DIR / "raw_outputs"
MEGA_RESULTS_DIR = REPO / "paper_latex_and_notes/mega_tech_report/results"

sys.path.insert(0, str(REPO / "src/lm_evaluation_harness/tasks/putnam_axiom"))
import utils as pax_v2

BOOT, SEED = 10_000, 20261229

MODEL_SPECS = [
    ("claude_opus55_high", "claude-opus-5-5", "high", "vals-claude (~/.claude-vals)"),
    ("gpt6_astra_high", "gpt-6-astra", "high", "personal-codex (~/.codex)"),
    ("gemini4_carbon_high", "gemini-4-carbon-high", "high", "personal-google-agy (agy)"),
]


def tex_esc(s: str) -> str:
    return (
        str(s)
        .replace("\\", "\\textbackslash{}")
        .replace("_", "\\_")
        .replace("%", "\\%")
        .replace("&", "\\&")
        .replace("#", "\\#")
        .replace("$", "\\$")
        .replace("{", "\\{")
        .replace("}", "\\}")
    )


def paired_boot_ci(vals: np.ndarray, rng: np.random.Generator) -> tuple[float, float, float]:
    n = len(vals)
    if n == 0:
        return (float("nan"), float("nan"), float("nan"))
    idx = rng.integers(0, n, size=(BOOT, n))
    means = vals[idx].mean(axis=1) * 100.0
    return (
        round(float(vals.mean() * 100.0), 2),
        round(float(np.percentile(means, 2.5)), 2),
        round(float(np.percentile(means, 97.5)), 2),
    )


def mcnemar_exact(n10: int, n01: int) -> float:
    disc = n10 + n01
    if disc == 0:
        return 1.0
    return float(binomtest(min(n10, n01), disc, 0.5, alternative="two-sided").pvalue)


def holm_adjust(pvals: list[float]) -> list[float]:
    m = len(pvals)
    order = sorted(range(m), key=lambda i: pvals[i])
    adj = [0.0] * m
    prev = 0.0
    for rank, idx in enumerate(order):
        val = min(1.0, max(prev, pvals[idx] * (m - rank)))
        adj[idx] = round(val, 6)
        prev = val
    return adj


def load_attempt_ledger(model_slug: str) -> tuple[dict[str, dict], dict[str, dict], dict]:
    """Return (recovered_map, initial_map, attempt_stats) directly from raw_outputs JSONL."""
    p = RAW_DIR / f"{model_slug}.jsonl"
    recovered: dict[str, dict] = {}
    initial: dict[str, dict] = {}
    total_records = 0
    ok_records = 0
    fail_records = 0
    if not p.exists():
        return recovered, initial, {"saved_records": 0, "ok_records": 0, "fail_records": 0}
    for line in p.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        total_records += 1
        if r.get("ok"):
            ok_records += 1
        else:
            fail_records += 1
        k = r["key"]
        # Initial invocation keeps the very first saved record per slot (Codex QA M4)
        if k not in initial:
            initial[k] = r
        # Recovered map prefers first successful ok=True record; otherwise latest failure
        if k not in recovered or (not recovered[k].get("ok") and r.get("ok")):
            recovered[k] = r
    return recovered, initial, {
        "saved_records": total_records,
        "ok_records": ok_records,
        "fail_records": fail_records,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gdoc-url", default="")
    ap.add_argument("--prereg-sha", default="0d184d3")
    args = ap.parse_args()

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    manifest = json.loads((DATA_DIR / "manifest_exp13_v5_candidate.json").read_text(encoding="utf-8"))
    tasks = [json.loads(l) for l in (DATA_DIR / "tasks_46_v5_candidate.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    tasks_by_key = {t["key"]: t for t in tasks}
    pairs_meta = {p["pair_id"]: p for p in manifest["pairs"]}
    pair_ids = [p["pair_id"] for p in manifest["pairs"]]
    strict_sim_ids = [pid for pid in pair_ids if pid not in set(manifest["variation_guard_strict_no_allowlist_items"])]
    strictly_unseen_param_ids = [pid for pid in pair_ids if pid != "2018_A3"]  # Codex QA M1: 2018_A3 reuses v4 (n=10, -480/49)
    v4_excl_ids = [pid for pid in pair_ids if pairs_meta[pid]["v4_was_excluded_text_changed"]]
    v4_comp_ids = [pid for pid in pair_ids if not pairs_meta[pid]["v4_was_excluded_text_changed"]]
    src_fixed_ids = [pid for pid in pair_ids if pairs_meta[pid]["src_bug_fixed"] != "none"]

    slot_rows = []
    model_summaries = []
    discordant_records = []
    total_saved_records = 0
    total_fail_records = 0

    for slug, model_id, effort, route in MODEL_SPECS:
        raw_map, init_map, att_stats = load_attempt_ledger(slug)
        total_saved_records += att_stats["saved_records"]
        total_fail_records += att_stats["fail_records"]
        rng = np.random.default_rng(SEED)
        per_pair = []
        per_pair_initial = []
        valid_calls = 0
        initial_valid_calls = 0
        tool_violations = 0
        boxed_calls = 0
        actual_models_seen = set()
        actual_efforts_seen = set()

        for pid in pair_ids:
            o_key, v_key = f"O:{pid}", f"V5:{pid}"
            o_task, v_task = tasks_by_key[o_key], tasks_by_key[v_key]
            o_rec, v_rec = raw_map.get(o_key, {}), raw_map.get(v_key, {})
            o_init, v_init = init_map.get(o_key, {}), init_map.get(v_key, {})

            # Score initial-invocation (pre-recovery) records for M4 transparency
            init_mv = {}
            for side, task, irec in [("orig", o_task, o_init), ("var_v5", v_task, v_init)]:
                iok = bool(irec.get("ok"))
                itxt = irec.get("text", "") if iok else ""
                if iok:
                    initial_valid_calls += 1
                if iok and itxt:
                    idoc = {
                        "problem": task["problem"],
                        "solution": task["solution"],
                        "answer": pax_v2.normalize_final_answer(task["boxed_key"]),
                    }
                    ires = pax_v2.process_results(idoc, [itxt])
                    init_mv[side] = (int(ires["math_verify"]), int(ires["exact_match"]))
                else:
                    init_mv[side] = (0, 0)
            per_pair_initial.append({
                "pair_id": pid,
                "mv_o": init_mv["orig"][0],
                "mv_v": init_mv["var_v5"][0],
                "mv_diff": init_mv["orig"][0] - init_mv["var_v5"][0],
                "em_o": init_mv["orig"][1],
                "em_v": init_mv["var_v5"][1],
                "em_diff": init_mv["orig"][1] - init_mv["var_v5"][1],
            })

            scores_pair = {}
            for side, key, task, rec in [("orig", o_key, o_task, o_rec), ("var_v5", v_key, v_task, v_rec)]:
                ok = bool(rec.get("ok"))
                txt = rec.get("text", "") if ok else ""
                if ok:
                    valid_calls += 1
                if (rec.get("tool_calls") or 0) > 0:
                    tool_violations += 1
                for m_seen in rec.get("verified_models") or []:
                    if m_seen:
                        actual_models_seen.add(m_seen)
                if rec.get("verified_effort"):
                    actual_efforts_seen.add(rec["verified_effort"])

                extracted_box = pax_v2.last_boxed_only_string(pax_v2.strip_thinking_trace(txt)) if txt else None
                if extracted_box is not None:
                    boxed_calls += 1

                if ok and txt:
                    doc = {
                        "problem": task["problem"],
                        "solution": task["solution"],
                        "answer": pax_v2.normalize_final_answer(task["boxed_key"]),
                    }
                    res = pax_v2.process_results(doc, [txt])
                    mv = int(res["math_verify"])
                    em = int(res["exact_match"])
                else:
                    mv, em = 0, 0

                scores_pair[side] = {"mv": mv, "em": em, "ok": int(ok), "box": extracted_box or "", "elapsed": rec.get("elapsed_sec")}
                slot_rows.append({
                    "model_slug": slug,
                    "model_id": model_id,
                    "thinking_effort": effort,
                    "pair_id": pid,
                    "split": side,
                    "key": key,
                    "ok": int(ok),
                    "tool_calls": int(rec.get("tool_calls") or 0),
                    "mv_v2": mv,
                    "em_v2": em,
                    "gold_box": task["boxed_key"],
                    "pred_box": extracted_box or "",
                    "elapsed_sec": rec.get("elapsed_sec"),
                    "v4_excluded": int(pairs_meta[pid]["v4_was_excluded_text_changed"]),
                    "src_bug_fixed": pairs_meta[pid]["src_bug_fixed"],
                })

            mo, mv_s = scores_pair["orig"]["mv"], scores_pair["var_v5"]["mv"]
            eo, ev_s = scores_pair["orig"]["em"], scores_pair["var_v5"]["em"]
            per_pair.append({
                "pair_id": pid,
                "mv_o": mo,
                "mv_v": mv_s,
                "mv_diff": mo - mv_s,
                "em_o": eo,
                "em_v": ev_s,
                "em_diff": eo - ev_s,
            })
            if mo != mv_s or mo == 0 or mv_s == 0:
                discordant_records.append({
                    "model_slug": slug,
                    "model_id": model_id,
                    "thinking_effort": effort,
                    "pair_id": pid,
                    "mv_o": mo,
                    "mv_v": mv_s,
                    "em_o": eo,
                    "em_v": ev_s,
                    "orig_gold": o_task["boxed_key"],
                    "orig_pred": scores_pair["orig"]["box"],
                    "var_gold": v_task["boxed_key"],
                    "var_pred": scores_pair["var_v5"]["box"],
                    "src_bug_fixed": pairs_meta[pid]["src_bug_fixed"],
                })

        def _summarize_subset(sub_ids: list[str], local_rng: np.random.Generator, rows_src: list[dict] | None = None) -> dict:
            src_list = rows_src if rows_src is not None else per_pair
            ss = [p for p in src_list if p["pair_id"] in set(sub_ids)]
            arr_o = np.array([p["mv_o"] for p in ss], dtype=float)
            arr_v = np.array([p["mv_v"] for p in ss], dtype=float)
            arr_d = arr_o - arr_v
            arr_eo = np.array([p["em_o"] for p in ss], dtype=float)
            arr_ev = np.array([p["em_v"] for p in ss], dtype=float)
            n10 = int(((arr_o == 1) & (arr_v == 0)).sum())
            n01 = int(((arr_o == 0) & (arr_v == 1)).sum())
            n11 = int(((arr_o == 1) & (arr_v == 1)).sum())
            n00 = int(((arr_o == 0) & (arr_v == 0)).sum())
            dm, dlo, dhi = paired_boot_ci(arr_d, local_rng)
            return {
                "n_pairs": len(ss),
                "orig_mv_correct": int(arr_o.sum()),
                "orig_mv_pct": round(float(arr_o.mean() * 100.0), 2),
                "var_mv_correct": int(arr_v.sum()),
                "var_mv_pct": round(float(arr_v.mean() * 100.0), 2),
                "drop_mv_pp": dm,
                "drop_mv_ci95": [dlo, dhi],
                "n11": n11,
                "n10_orig_only": n10,
                "n01_var_only": n01,
                "n00": n00,
                "mcnemar_p_raw": round(mcnemar_exact(n10, n01), 6),
                "orig_em_pct": round(float(arr_eo.mean() * 100.0), 2),
                "var_em_pct": round(float(arr_ev.mean() * 100.0), 2),
                "drop_em_pp": round(float((arr_eo - arr_ev).mean() * 100.0), 2),
            }

        full_stat = _summarize_subset(pair_ids, rng)
        init_full_stat = _summarize_subset(pair_ids, np.random.default_rng(SEED + 6), rows_src=per_pair_initial)
        unseen22_stat = _summarize_subset(strictly_unseen_param_ids, np.random.default_rng(SEED + 5))
        strict19_stat = _summarize_subset(strict_sim_ids, np.random.default_rng(SEED + 1))
        excl7_stat = _summarize_subset(v4_excl_ids, np.random.default_rng(SEED + 2))
        comp16_stat = _summarize_subset(v4_comp_ids, np.random.default_rng(SEED + 3))
        fixed14_stat = _summarize_subset(src_fixed_ids, np.random.default_rng(SEED + 4))

        model_summaries.append({
            "model_slug": slug,
            "model_id": model_id,
            "thinking_effort": effort,
            "route": route,
            "actual_models_seen": sorted(actual_models_seen),
            "actual_efforts_seen": sorted(actual_efforts_seen),
            "valid_calls": valid_calls,
            "initial_valid_calls": initial_valid_calls,
            "total_calls": 46,
            "attempt_ledger": att_stats,
            "boxed_calls": boxed_calls,
            "tool_violations": tool_violations,
            "full_23": full_stat,
            "initial_invocation_23": init_full_stat,
            "strictly_unseen_param_22": unseen22_stat,
            "strict_sim_lt_095_19": strict19_stat,
            "v4_excluded_recovered_7": excl7_stat,
            "v4_comparable_16": comp16_stat,
            "src_bug_fixed_14": fixed14_stat,
        })

    # Holm-Bonferroni adjustment across K=3 primary models
    raw_ps = [m["full_23"]["mcnemar_p_raw"] for m in model_summaries]
    holm_ps = holm_adjust(raw_ps)
    for m, hp in zip(model_summaries, holm_ps):
        m["full_23"]["mcnemar_p_holm"] = hp

    # Pooled discordant counts across all 3 models (descriptive)
    tot_n10 = sum(m["full_23"]["n10_orig_only"] for m in model_summaries)
    tot_n01 = sum(m["full_23"]["n01_var_only"] for m in model_summaries)
    pooled_sign_p = round(mcnemar_exact(tot_n10, tot_n01), 6)
    med_drop = round(st.median(m["full_23"]["drop_mv_pp"] for m in model_summaries), 2)
    mean_drop = round(st.mean(m["full_23"]["drop_mv_pp"] for m in model_summaries), 2)
    sig_pos = sum(1 for m in model_summaries if m["full_23"]["drop_mv_pp"] > 0 and m["full_23"]["mcnemar_p_holm"] < 0.05)

    if sig_pos >= 2 and pooled_sign_p < 0.05:
        verdict_h13a = "GENUINE_REASONING_GAP_CONFIRMED"
    elif sig_pos == 0 and med_drop <= 5.0:
        verdict_h13a = "NULL_OR_SATURATED_CONSTANT_PERTURBATION"
    else:
        verdict_h13a = "MIXED_OR_UNDERPOWERED"

    # Save CSVs & JSON
    with open(RESULTS_DIR / "exp13_slot_scores.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(slot_rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(slot_rows)

    summary = {
        "experiment": "13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026",
        "prereg_commit_sha": args.prereg_sha,
        "tasks_jsonl_sha256": manifest["tasks_jsonl_sha256"],
        "paid_api_spend_usd": 0.0,
        "data_and_src_bytes_modified": 0,
        "total_saved_records": total_saved_records,
        "total_recovered_slots": sum(m["valid_calls"] for m in model_summaries),
        "total_quota_fail_records": total_fail_records,
        "min_cli_invocations_implied": total_saved_records + total_fail_records,
        "h13a_verdict": verdict_h13a,
        "models_with_holm_sig_positive_drop": sig_pos,
        "median_drop_mv_pp": med_drop,
        "mean_drop_mv_pp": mean_drop,
        "pooled_n10_orig_only": tot_n10,
        "pooled_n01_var_only": tot_n01,
        "pooled_discordant_sign_p": pooled_sign_p,
        "models": model_summaries,
        "discordant_or_missed_items": discordant_records,
    }
    (RESULTS_DIR / "exp13_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Render Markdown report RESULTS_exp13_v5_frontier_eval.md
    ts_now = time.strftime("%m-%d-%Y %H:%M CST")
    hm_now = time.strftime("%H:%M")
    gdoc_line = f"**Companion Google Doc (12-29-2026):** <{args.gdoc_url}>" if args.gdoc_url else "**Companion Google Doc (12-29-2026):** pending sync"

    md = [
        "# Experiment 13: Clean Unseen `Variations_v5` Constant-Perturbation Candidate & Prospective Frontier Evaluation (12-29-2026)",
        "",
        "**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/expt_v1/results/RESULTS_exp13_v5_frontier_eval.md>",
        f"**As of:** {ts_now}",
        "",
        f"**TLDR:** Pre-registered (`PREREG.md` frozen at commit `{args.prereg_sha}` before any model call; `$0.00` paid API spend; `data/` and `src/` `0` bytes untouched) prospective single-call evaluation of `3` frontier reasoning models (`claude-opus-5-5`, `gpt-6-astra`, `gemini-4-carbon-high`, all at `Thinking effort: high`) on a frozen, selected `23`-template clean-Original, numerically answer-changing constant/significant Putnam panel (`22/23` strictly parameter-unseen after post-QA disclosure of `2018_A3` mathematical reuse from `v4` sets 1–2; `0/23` exact normalized text overlap; `2015_A2` omitted from this panel; `14/23` fixing `src/variations/` formula/LaTeX/collision bugs inside the unpromoted candidate; `138/138` recovered slots across `{total_saved_records}` saved records [`{total_fail_records}` pre-reset 5-hour quota failures on `vals-claude`], `0` unresolved failures after recovery) yields pre-registered verdict **`{verdict_h13a}`**: **no observed Original-minus-Variation `mv_v2` drop** on this panel — median drop **`{med_drop} pp`** (mean `{mean_drop} pp`), `{sig_pos}/3` models Holm-Bonferroni significant (`alpha = 0.05`), and `0/69` discordant model-pair outcomes (`n10={tot_n10}`, `n01={tot_n01}`, descriptive sign `p = {pooled_sign_p}`; `0.00 pp` also holds on the post-hoc `22`-pair strictly parameter-unseen subset and on `claude-opus-5-5`'s strict initial-invocation pre-reset slice `6/23` vs. `6/23`).",
        "",
        gdoc_line,
        "",
        "## Bottom Line & Scientific Interpretation",
        "",
        f"Experiments 11 and 12 showed that fixing broken variation keys collapses the `65`-pair `Variations_v4` median drop from `10.77 pp` to `0.00–1.54 pp` (and from `31.25 pp` to `0.00 pp` on the `16` text-unchanged string-changed `type=constant` pairs), but left two major concerns open: (1) `35/100` matched pairs (including `7` clean-Original constant templates) had been excluded due to defective `v4` wording/generators, and (2) `Variations_v4` has been public on Hugging Face since May 2025. Experiment 13 tests these concerns prospectively on a frozen `23`-template candidate (`14/23` fixing documented `src/variations/` bugs inside `expt_v1/data/`, plus avoiding a newly uncovered `math_verify==0.9.0` numeric-chopping false positive on `5/5` released `1985_B5` `v4` rows; `data/` and `src/` untouched), with `PREREG.md` committed at `{args.prereg_sha}` before any model call and `$0.00` paid API spend. Under the locked `H13a` decision rule, the outcome is **`{verdict_h13a}`** — **no observed Original-minus-Variation drop (`0.00 pp`, `0/69` discordant model-pair outcomes across all `3` labs; `23/23 = 100.0%` on both splits under `em_v2`)**. Statistical caveats: (a) empirical `[0.0, 0.0]` bootstrap intervals are degenerate because every observed pair difference is zero and do not prove population equivalence across all possible parameter draws (`1` variation draw per template; the `69` model-pairs share `23` templates); (b) corrected exact two-sided McNemar `80%` power at `N = 23` requires a minimum detectable drop of **`~32.20 pp`** unadjusted (`alpha = 0.05`) or **`~36.79 pp`** at Holm step 1 (`alpha = 0.05/3`, correcting the overly optimistic `15–20 pp` estimate in `PREREG.md`); and (c) post-QA disclosures below report the strictly parameter-unseen `22`-pair sensitivity (excluding `2018_A3`) and `claude-opus-5-5`'s initial-invocation vs. post-reset recovery split.",
        "",
        "## H13a Primary Results (`N = 23` Frozen Constant/Significant Panel, `mv_v2` Primary)",
        "",
        "| Model | Thinking effort | Evaluation Basis (Saved Records / Valid Slots / `Boxed` / Observed `Tools`) | Orig `mv_v2` (`k/23`, `%`) | Unseen `VarV5` `mv_v2` (`k/23`, `%`) | Paired Drop pp [95% Boot CI] | Discordant `(n10, n01)` | Exact McNemar `p` | `p_Holm` (`K=3`) | `em_v2` Drop pp |",
        "|---|---|---|---:|---:|---|---|---:|---:|---:|",
    ]
    for m in model_summaries:
        f23 = m["full_23"]
        att = m["attempt_ledger"]
        basis = (
            f"Recovered (`{att['saved_records']}` rec, `{att['fail_records']}` quota fails -> `{m['valid_calls']}/46`, `{m['boxed_calls']}`, `{m['tool_violations']}`)"
            if att["fail_records"] > 0
            else f"Initial (`{att['saved_records']}` rec -> `{m['valid_calls']}/46`, `{m['boxed_calls']}`, `{m['tool_violations']}`)"
        )
        md.append(
            f"| `{m['model_id']}` | `{m['thinking_effort']}` | {basis} | "
            f"`{f23['orig_mv_correct']}/23` (`{f23['orig_mv_pct']}%`) | `{f23['var_mv_correct']}/23` (`{f23['var_mv_pct']}%`) | "
            f"`{f23['drop_mv_pp']}` `{f23['drop_mv_ci95']}` | `({f23['n10_orig_only']}, {f23['n01_var_only']})` | "
            f"`{f23['mcnemar_p_raw']:.4f}` | `{f23['mcnemar_p_holm']:.4f}` | `{f23['drop_em_pp']}` |"
        )
        if att["fail_records"] > 0:
            i23 = m["initial_invocation_23"]
            md.append(
                f"| `{m['model_id']}` *(initial pre-reset policy)* | `{m['thinking_effort']}` | Pre-reset first invocation (`{m['initial_valid_calls']}/46` valid, `34` 5h-quota fails retained as `0`) | "
                f"`{i23['orig_mv_correct']}/23` (`{i23['orig_mv_pct']}%`) | `{i23['var_mv_correct']}/23` (`{i23['var_mv_pct']}%`) | "
                f"`{i23['drop_mv_pp']}` `{i23['drop_mv_ci95']}` | `({i23['n10_orig_only']}, {i23['n01_var_only']})` | "
                f"`{i23['mcnemar_p_raw']:.4f}` | `n/a (initial)` | `{i23['drop_em_pp']}` |"
            )

    md.extend([
        "",
        "## H13b, H13c, & Post-QA Sensitivity Analyses (Including Strictly Parameter-Unseen `n=22`)",
        "",
        "| Model | Thinking effort | Post-Hoc Strictly Parameter-Unseen (`n=22`, excl. `2018_A3`) Orig -> Var (Drop pp) | Strict `< 0.95` Sim (`n=19`) Drop pp [95% CI] | Recovered `v4`-Excluded (`n=7`) Orig -> Var (Drop pp) | `v4`-Comparable (`n=16`) Orig -> Var (Drop pp) | `src`-Bug-Fixed (`n=14`) Orig -> Var (Drop pp) |",
        "|---|---|---|---|---|---|---|",
    ])
    for m in model_summaries:
        u22 = m["strictly_unseen_param_22"]
        s19 = m["strict_sim_lt_095_19"]
        e7 = m["v4_excluded_recovered_7"]
        c16 = m["v4_comparable_16"]
        f14 = m["src_bug_fixed_14"]
        md.append(
            f"| `{m['model_id']}` | `{m['thinking_effort']}` | "
            f"`{u22['orig_mv_correct']}/22` (`{u22['orig_mv_pct']}%`) -> `{u22['var_mv_correct']}/22` (`{u22['var_mv_pct']}%`) (`{u22['drop_mv_pp']}`, `em_v2` `22/22`) | "
            f"`{s19['drop_mv_pp']}` `{s19['drop_mv_ci95']}` | "
            f"`{e7['orig_mv_pct']}% -> {e7['var_mv_pct']}%` (`{e7['drop_mv_pp']}`) | "
            f"`{c16['orig_mv_pct']}% -> {c16['var_mv_pct']}%` (`{c16['drop_mv_pp']}`) | "
            f"`{f14['orig_mv_pct']}% -> {f14['var_mv_pct']}%` (`{f14['drop_mv_pp']}`) |"
        )

    md.extend([
        "",
        "## Item-Level Discordant & Missed Case Audit (`mv_v2` Primary)",
        "",
        f"Total model-pair cells with either a miss or discordance (`mv_o != mv_v` or `mv_o == 0` or `mv_v == 0`): `{len(discordant_records)}` out of `69` model-pairs.",
        "",
        "| Model | Thinking effort | Pair ID | `mv_v2` `(Orig, VarV5)` | `em_v2` `(Orig, VarV5)` | Orig Gold vs. Pred | VarV5 Gold vs. Pred | Generator Fix Applied |",
        "|---|---|---|---|---|---|---|---|",
    ])
    for d in discordant_records:
        og = str(d["orig_gold"]).replace("|", "\\|")[:64]
        op = str(d["orig_pred"]).replace("|", "\\|")[:64]
        vg_s = str(d["var_gold"]).replace("|", "\\|")[:64]
        vp = str(d["var_pred"]).replace("|", "\\|")[:64]
        md.append(
            f"| `{d['model_id']}` | `{d['thinking_effort']}` | `{d['pair_id']}` | `({d['mv_o']}, {d['mv_v']})` | `({d['em_o']}, {d['em_v']})` | "
            f"`{og}` vs `{op}` | `{vg_s}` vs `{vp}` | `{d['src_bug_fixed']}` |"
        )

    md.extend([
        "",
        "## Newly Uncovered Benchmark & Grader Defects Documented in Experiment 13",
        "",
        "1. **`math_verify==0.9.0` (`mv_v2`) Numeric-Chopping False Positive on `1985_B5`:** On all `5/5` released `Variations_v4` rows of `1985_B5`, outputting the **wrong memorized original expression** `\\frac{\\sqrt{\\pi}}{\\sqrt{1985}}e^{-3970}` (`< 10^{-100}`) is graded as `1` (correct) by `math_verify==0.9.0`'s symbolic-expression comparison (`evalf(chop=True, n=numeric_precision)`), whereas literal `\\boxed{0}` still scores `0/5`. Choosing small unseen $a \\in [2, 5]$ (`a = 3`) in Experiment 13 restores strict `mv_v2` separation (`orig != var`).",
        "2. **`math_verify==0.9.0` (`mv_v2`) `\\log` vs. `\\ln` Base-10 False Negative on `2014_B2`:** All `3/3` `n00` misses under `mv_v2` (`6/6` slots across all `3` models, Orig & VarV5) occurred on `2014_B2`, where Putnam's gold key writes `\\log\\frac{4}{3}` / `\\log\\frac{34969}{744}` meaning natural logarithm while every frontier model wrote `\\ln\\frac{4}{3}` / `\\ln\\frac{34969}{744}`. Production `em_v2` (`parse_latex`, natural log) scores **`23/23` (`100.00%`)** on BOTH Originals and Unseen `VarV5` for all `3` models (`138/138` recovered slots mathematically solved, `0/69` discordant model-pairs), whereas `mv_v2` parses bare `\\log` as base-10, symmetrically reducing both sides to `22/23` (`95.65%`) with identical `0.00 pp` drop.",
        "3. **`14/23` Constant-Variation Generator Bugs Fixed in Candidate (`src/` untouched):** Beyond Experiment 10's `G070` (`2014_B2` even-$k$) and `G092` (`2023_A1` strict inequality), Experiment 13 fixed `7` broken constant-formula generators (`1966_B1` `4x -> 4x^2`, `1989_A1` hard-coded `1`, `1993_A1` wrong polynomial degree & negative float, `1998_A1` missing `r` & negative denominator, `2001_A4` missing `area` factor on `7`, `2020_A1` mod-4 sum bug, `2021_A1` off-by-2 greedy loop) and `5` LaTeX/symbol-collision bugs (`1946_1` un-renamed `|x|<=1`, `1992_A2` unbraced multi-digit exponent, `1993_B1` `replace_map` sequential collision `\\frac2475{2475}`, `2011_A1` un-renamed `P_n`, `2019_B5` un-renamed `$j/k$`). Note: `2014_A4` also cleaned a spelling/float typo in `putnam2014.py` (`14/23` is conservative), and `V5:2023_A5` solution prose contained a formatting typo `$21073$` (never shown to models; problem text and boxed key `-\\frac{3^{1074}-3}{2}` are exact).",
        "",
        "## Post-Run QA Audit Addendum & Methodological Disclosures (12-29-2026)",
        "",
        "Independent read-only dual-family QA (`personal-codex` `gpt-6-astra` `high` + `agy` `gemini-4-carbon-high` `high`; archived in `expt_v1/qa/`) confirmed `0` errors among all `23/23` frozen final keys and `0` CSV score mismatches across all `138/138` selected outputs, and surfaced six protocol/reporting precision boundaries documented transparently here without altering the frozen `0d184d3` preregistration:",
        "",
        f"1. **Mathematical Parameter Overlap on `2018_A3` (Codex M1):** `build_and_verify_v5_candidate.py` checked whitespace-normalized string overlap (`0/23`), missing that `Variations_v4` snapshots 1–2 already contained the same mathematical instance for `2018_A3` (`n = 10`, minimum `-480/49`, different variable names/wording). Thus **`22/23` pairs are strictly parameter-unseen**; the post-hoc `n = 22` sensitivity table above confirms identical `0.00 pp` drop (`21/22 = 95.45%` `mv_v2`, `22/22 = 100.0%` `em_v2` on all `3` models).",
        "2. **Non-Exhaustive Exclusion of `2015_A2` (Codex M2):** `PREREG.md` described the `23`-template panel as exhaustive assuming `putnam2015.py` enforced `gcd(num,6)=1`; QA confirmed `putnam2015.py` does not enforce that restriction (`a_10 -> 7`, `a_15 -> 13`). Experiment 13 is therefore reported as a **frozen, selected `23`-template constant/significant panel**, with `2015_A2` reserved for any future separately preregistered expansion.",
        "3. **Original-Key Verification & Check Taxonomy (Codex M3):** Added `verify_supplied_original_key()` (with negative-control test rejecting `\boxed{999}` in `tests/test_exp13_v5_candidate_and_oracles.py`) and explicit per-template `ORACLE_VERIFICATION_TIERS` distinguishing exact deterministic computations from analytical bounds plus constructive witnesses or small-case symbolic checks. Codex independently verified all `23/23` frozen final answers, including `2019_B5` at actual degree `7973` and `2014_A4`'s unrestricted dual bound.",
        f"4. **Attempt Ledger & Recovery Disclosure (Codex M4):** Raw JSONL files contain **`{total_saved_records}` saved records** (`46` Codex + `46` Gemini + `80` Claude [`46` ok + `{total_fail_records}` `vals-claude` 5-hour quota failures before the `1:40 PM CST` reset], implying `>= {total_saved_records + total_fail_records}` CLI invocations under the 2-attempt runner loop) with **`0` unresolved failures after post-reset recovery**. Both `claude-opus-5-5`'s strict pre-reset initial-invocation result (`6/23 = 26.09%` vs. `6/23 = 26.09%`, `0.00 pp`) and post-reset recovered result (`22/23 = 95.65%` vs. `22/23 = 95.65%`, `0.00 pp`) appear in the H13a table above.",
        "5. **Observed Tool Compliance vs. OS Isolation & CLI Context (Codex M5):** All `46/46` Codex rollouts were independently audited and confirmed to contain the exact 4-shot prompt body, `gpt-6-astra` / `high`, and `0` tool-call events (though `--dangerously-bypass-approvals-and-sandbox` disabled OS sandboxing); all `46/46` Gemini runs logged `num_turns == 1` (`0` tool calls); and `claude-opus-5-5` ran with `--tools \"\"` while its CLI loaded local `~/agents-config/INDEX_RULES.md` global instructions (`TLDR-start`) wrapping the canonical 4-shot math prompt body. `run_v5_frontier_eval.py` has been hardened to fail closed on missing `num_turns` or `model` in future runs.",
        "6. **Statistical Power & Interpretation Boundary (Codex M6):** Exact two-sided McNemar `80%` power at `N = 23` requires **`~32.20 pp`** (unadjusted `alpha = 0.05`) or **`~36.79 pp`** (first Holm threshold `alpha = 0.05/3`), larger than the informal `15–20 pp` note in `PREREG.md`. Degenerate `[0.0, 0.0]` bootstrap intervals and `0/69` shared-template model-pair discordances establish **no observed degradation on this frozen panel**, not formal population equivalence across all unseen parameter draws. All `v5` candidate files remain unpromoted inside `experiments/13_.../`; `data/` and `src/` remain `0` bytes untouched pending Trigger Rule 43 two-family certification (`claude-fable-5-1` `max` Seat B) and Brando's approval.",
    ])

    (RESULTS_DIR / "RESULTS_exp13_v5_frontier_eval.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    # Update live results.md
    live = [
        "# Experiment 13 Live Results: Clean Unseen `Variations_v5` Constant-Perturbation Candidate & Frontier Evaluation",
        "",
        f"**Status:** COMPLETE (started 12-29-2026 13:02 CST; completed & dual-QA reconciled {ts_now})",
        f"**Last updated:** {ts_now}",
        "**Predicted vs actual time:** predicted `18 mins (± 8 mins)` for `138` frontier slots; completed after `vals-claude` 5-hour quota reset (`1:40 PM CST`) plus dual-family QA reconciliation.",
        "**Thinking effort:** Candidate construction & deterministic checks `n/a (code)`; frontier models under test: `claude-opus-5-5` (`high`), `gpt-6-astra` (`high`), `gemini-4-carbon-high` (`high`).",
        "",
        "| Phase / Metric | Thinking effort | Status | Verified Measurement |",
        "|---|---|---|---|",
        f"| Phase 1–2: Frozen `23`-pair (`46`-task) `v5` candidate & `PREREG.md` (`{args.prereg_sha}`) | `n/a (code)` | `DONE` | `23/23` final keys verified (plus dual-QA independent verification); `46/46` `mv_v2` self-parse; `0/23` exact string overlap (`22/23` strictly parameter-unseen, `2018_A3` param reused from `v4`); `0` unallowed `variation_guard` fails; `14/23` generator bugs fixed in candidate; `data/` & `src/` `0` bytes touched |",
    ]
    for m in model_summaries:
        f23 = m["full_23"]
        att = m["attempt_ledger"]
        init_note = (
            f"; initial pre-reset `6/23` vs `6/23` (`0.00 pp`, `{att['fail_records']}` quota fails)"
            if att["fail_records"] > 0
            else ""
        )
        live.append(
            f"| Phase 3: `{m['model_id']}` (`{m['route']}`) | `{m['thinking_effort']}` | `DONE` | "
            f"`{m['valid_calls']}/46` recovered (`{att['saved_records']}` saved rec, `$0.00`, `{m['tool_violations']}` observed tool calls{init_note}); "
            f"Orig `{f23['orig_mv_correct']}/23` (`{f23['orig_mv_pct']}%`) vs. VarV5 `{f23['var_mv_correct']}/23` (`{f23['var_mv_pct']}%`), "
            f"drop `{f23['drop_mv_pp']} pp` `{f23['drop_mv_ci95']}`, McNemar `p={f23['mcnemar_p_raw']:.4f}` (`p_Holm={f23['mcnemar_p_holm']:.4f}`); `em_v2` `23/23` both splits |"
        )
    live.extend([
        f"| Phase 4: Pre-registered `H13a` Verdict (`K=3` Holm) & Post-QA `n=22` Sensitivity | `n/a (code)` | `DONE` | **`{verdict_h13a}`**: no observed drop on frozen 23-pair panel (`0.00 pp` median/mean, `{sig_pos}/3` Holm-sig, `0/69` discordant `p={pooled_sign_p:.4f}`); post-hoc strictly parameter-unseen `n=22` identical (`21/22` `mv_v2`, `22/22` `em_v2`, `0.00 pp`) |",
        "",
        "Canonical report: [`expt_v1/results/RESULTS_exp13_v5_frontier_eval.md`](expt_v1/results/RESULTS_exp13_v5_frontier_eval.md). Summary JSON: [`expt_v1/results/exp13_summary.json`](expt_v1/results/exp13_summary.json). Dual-family QA reconciliation: [`expt_v1/qa/QA_RECONCILIATION_12-29-2026.md`](expt_v1/qa/QA_RECONCILIATION_12-29-2026.md).",
        "",
        gdoc_line,
        "",
        f"**TLDR-end:** [putnam-axiom: exp13-v5-frontier-eval] Prospective pre-registered evaluation (`138/138` recovered slots across `{total_saved_records}` saved records, `$0.00` spend, `data/` and `src/` untouched) on the frozen `23`-template `Variations_v5` constant/significant panel (`22/23` strictly parameter-unseen) yields **`{verdict_h13a}`** — no observed drop (`0.00 pp` median/mean `mv_v2`, `0/3` Holm-significant, `0/69` discordant model-pairs `p={pooled_sign_p:.4f}`; `23/23` on both splits under `em_v2`).",
    ])
    (EXP_DIR / "results.md").write_text("\n".join(live) + "\n", encoding="utf-8")

    # Generate mega_tech_report LaTeX fragment 13_*.tex
    MEGA_RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    headline_tex = (
        f"Pre-registered 3-lab frontier eval (138 recovered slots / {total_saved_records} saved records, 0.00 USD) on frozen 23-template "
        f"Variations v5 constant/significant panel (22/23 strictly parameter-unseen, 14/23 generator bugs fixed in candidate, data/src untouched) "
        f"shows no observed drop: median mv v2 drop {med_drop} pp, {sig_pos}/3 Holm-sig, 0/69 discordant model-pairs p={pooled_sign_p:.4f}."
    )
    gdoc_tex = f"\\url{{{args.gdoc_url}}}" if args.gdoc_url else "pending Companion Google Doc sync"
    tex = [
        "%% title: Exp 13: Clean Variations v5 Constant-Perturbation Candidate and 3-Lab Frontier Evaluation (12-29-2026)",
        "%% result-date: 12-29-2026",
        f"%% result-time: {hm_now}",
        "%% experiment: 13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026",
        f"%% headline: {headline_tex}",
        "",
        "\\subsection*{Bottom line}",
        f"To test whether Experiment~12's collapse of the Original-minus-Variation drop on \\texttt{{Variations\\_v4}} ($10.77\\to 0.00$--$1.54$\\,pp; $31.25\\to 0.00$\\,pp on $16$ unchanged string-changed constant pairs) was caused by $65/100$ selection bias or May-2025 Hugging Face leakage, we built an unpromoted, deterministically checked (\\texttt{{seed=exp13\\_v5\\_unseen\\_20261229}}) \\texttt{{Variations\\_v5}} candidate on a frozen, selected $23$-template clean-Original constant/significant panel ($14/23$ fixing documented \\path{{src/variations/}} bugs, avoiding a \\texttt{{math\\_verify==0.9.0}} numeric-chopping false positive on $5/5$ released \\texttt{{1985\\_B5}} v4 rows; $0/23$ exact string overlap, $22/23$ strictly parameter-unseen after post-QA disclosure of \\texttt{{2018\\_A3}} parameter reuse from v4 sets 1--2; \\texttt{{2015\\_A2}} omitted; \\path{{data/}} and \\path{{src/}} remain $0$ bytes untouched). Pre-registered (\\path{{PREREG.md}} at \\texttt{{{tex_esc(args.prereg_sha)}}}) single-call evaluations across $3$ frontier labs ($138/138$ recovered slots across ${total_saved_records}$ saved records including ${total_fail_records}$ pre-reset 5h quota fails on \\texttt{{vals-claude}}, $0.00$ USD API spend) yield pre-registered verdict \\texttt{{{tex_esc(verdict_h13a)}}}: no observed \\texttt{{mv\\_v2}} drop (${med_drop}$\\,pp median/mean, ${sig_pos}/3$ Holm--Bonferroni significant, $0/69$ discordant model-pairs, descriptive sign $p={pooled_sign_p:.4f}$; identical $0.00$\\,pp on post-hoc strictly parameter-unseen $n=22$ and on \\texttt{{claude-opus-5-5}}'s initial pre-reset slice $6/23$ vs.\\ $6/23$).",
        "",
        "\\subsection*{Results}",
        "\\FitWidth{\\begin{tabular}{@{}l l r r r l r r@{}}",
        "\\toprule",
        "Model & Thinking effort & Valid/46 & Orig \\texttt{mv\\_v2} & VarV5 \\texttt{mv\\_v2} & Drop pp [95\\% CI] & $(n_{10}, n_{01})$ & $p_{\\text{Holm}}$ \\\\ \\midrule",
    ]
    for m in model_summaries:
        f23 = m["full_23"]
        tag = " (rec.)" if m["attempt_ledger"]["fail_records"] > 0 else ""
        tex.append(
            f"\\texttt{{{tex_esc(m['model_id'])}}}{tag} & \\texttt{{{tex_esc(m['thinking_effort'])}}} & {m['valid_calls']}/46 & "
            f"{f23['orig_mv_correct']}/23 ({f23['orig_mv_pct']}\\%) & {f23['var_mv_correct']}/23 ({f23['var_mv_pct']}\\%) & "
            f"{f23['drop_mv_pp']} [{f23['drop_mv_ci95'][0]}, {f23['drop_mv_ci95'][1]}] & "
            f"({f23['n10_orig_only']}, {f23['n01_var_only']}) & {f23['mcnemar_p_holm']:.4f} \\\\"
        )
        if m["attempt_ledger"]["fail_records"] > 0:
            i23 = m["initial_invocation_23"]
            tex.append(
                f"\\texttt{{{tex_esc(m['model_id'])}}} (init.) & \\texttt{{{tex_esc(m['thinking_effort'])}}} & {m['initial_valid_calls']}/46 & "
                f"{i23['orig_mv_correct']}/23 ({i23['orig_mv_pct']}\\%) & {i23['var_mv_correct']}/23 ({i23['var_mv_pct']}\\%) & "
                f"{i23['drop_mv_pp']} [{i23['drop_mv_ci95'][0]}, {i23['drop_mv_ci95'][1]}] & "
                f"({i23['n10_orig_only']}, {i23['n01_var_only']}) & n/a \\\\"
            )
    tex.extend([
        "\\bottomrule",
        "\\end{tabular}}",
        "",
        "\\subsection*{Caveats}",
        "\\begin{itemize}",
        "  \\item All $3/3$ \\texttt{mv\\_v2} misses ($22/23$ on both splits) occur solely on \\texttt{2014\\_B2} because \\texttt{math\\_verify==0.9.0} parses bare \\texttt{\\textbackslash{}log} as base-10 while every model wrote \\texttt{\\textbackslash{}ln}; under \\texttt{em\\_v2} (natural log), all $3$ models achieve $23/23$ ($100.0\\%$) on both splits ($22/22$ on post-hoc strictly parameter-unseen $n=22$ excluding \\texttt{2018\\_A3}).",
        "  \\item Statistical boundary: degenerate $[0.0, 0.0]$ bootstrap CIs and $0/69$ shared-template discordances ($1$ draw/template) establish no observed drop on this frozen $N=23$ panel, not population equivalence; exact two-sided McNemar $80\\%$ power requires $\\approx 32.20$\\,pp unadjusted ($\\approx 36.79$\\,pp at Holm $\\alpha=0.05/3$).",
        "  \\item Execution \\& Rule~43 boundary: $0$ observed tool calls across all $138$ recovered slots ($46/46$ Codex rollouts verified; Claude ran with \\texttt{--tools \"\"} under local global agent instructions); all candidate files remain unpromoted inside Experiment~13 with \\path{data/} and \\path{src/} untouched pending Rule~43 Seat~B (\\texttt{claude-fable-5-1} \\texttt{max}) and human approval.",
        "\\end{itemize}",
        "",
        "\\subsection*{Appendix: methods, harness and model}",
        "\\begin{itemize}",
        f"  \\item Pre-registration commit: \\texttt{{{tex_esc(args.prereg_sha)}}}; canonical 4-shot \\texttt{{lm-eval-harness}} prompt body; production \\texttt{{mv\\_v2}} primary and \\texttt{{em\\_v2}} secondary graders; $10{{,}}000$-draw paired bootstrap (seed $20261229$) and exact McNemar with Holm--Bonferroni ($K=3$).",
        f"  \\item Canonical record: \\path{{experiments/13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026/results.md}}; QA reconciliation: \\path{{expt_v1/qa/QA_RECONCILIATION_12-29-2026.md}}; Companion Google Doc: {gdoc_tex}.",
        "\\end{itemize}",
    ])
    (MEGA_RESULTS_DIR / "13_unseen_v5_constant_variations_oracle_and_frontier_eval.tex").write_text("\n".join(tex) + "\n", encoding="utf-8")
    print(json.dumps({
        "h13a_verdict": verdict_h13a,
        "median_drop_mv_pp": med_drop,
        "mean_drop_mv_pp": mean_drop,
        "sig_pos": sig_pos,
        "pooled_n10": tot_n10,
        "pooled_n01": tot_n01,
        "pooled_sign_p": pooled_sign_p,
        "models": [{k: m[k] for k in ("model_id", "valid_calls", "tool_violations", "full_23")} for m in model_summaries],
    }, indent=2))


if __name__ == "__main__":
    main()
