#!/usr/bin/env python3
"""Aggregate Trigger Rule 43 verification verdicts on the 130 K1 + 5 K2 draft key edits
and deterministically re-score Experiment 11's 10,154 archived model-slot rows across verified key policies.
"""
from __future__ import annotations

import collections
import csv
import json
import statistics as st
import subprocess
from pathlib import Path

import numpy as np
from scipy.stats import beta, kendalltau, spearmanr

EXP_DIR = Path(__file__).resolve().parents[2]
REPO = EXP_DIR.parents[1]
DATA_DIR = EXP_DIR / "expt_v1/data"
RESULTS_DIR = EXP_DIR / "expt_v1/results"
RAW_DIR = RESULTS_DIR / "raw_reviews"
EXP11_RESULTS = REPO / "experiments/11_old_vs_corrected_key_rescoring_of_archived_outputs_start_20Dec2026/expt_v1/results"
BOOT, SEED = 10_000, 20261220
ALL_PACKETS = ["orig_b1", "orig_b2", "orig_b3", "orig_b4", "var_b1", "var_b2", "var_b3", "var_b4"]


def cp95(k: int, n: int) -> list[float]:
    if n == 0:
        return [0.0, 0.0]
    lo = 0.0 if k == 0 else float(beta.ppf(0.025, k, n - k + 1))
    hi = 1.0 if k == n else float(beta.ppf(0.975, k + 1, n - k))
    return [round(lo * 100, 2), round(hi * 100, 2)]


def paired_boot_ci(diff: np.ndarray, rng: np.random.Generator) -> tuple[float, float, float]:
    if len(diff) == 0:
        return (float("nan"), float("nan"), float("nan"))
    idx = rng.integers(0, len(diff), size=(BOOT, len(diff)))
    means = diff[idx].mean(axis=1) * 100.0
    return (
        round(float(diff.mean() * 100.0), 2),
        round(float(np.percentile(means, 2.5)), 2),
        round(float(np.percentile(means, 97.5)), 2),
    )


def cluster_boot_ci(cluster_diffs: list[np.ndarray], rng: np.random.Generator) -> tuple[float, float, float]:
    if not cluster_diffs:
        return (float("nan"), float("nan"), float("nan"))
    g = len(cluster_diffs)
    sums = np.array([c.sum() for c in cluster_diffs], dtype=float)
    counts = np.array([len(c) for c in cluster_diffs], dtype=float)
    pt = float(sums.sum() / counts.sum() * 100.0)
    idx = rng.integers(0, g, size=(BOOT, g))
    boot_means = (sums[idx].sum(axis=1) / counts[idx].sum(axis=1)) * 100.0
    return (
        round(pt, 2),
        round(float(np.percentile(boot_means, 2.5)), 2),
        round(float(np.percentile(boot_means, 97.5)), 2),
    )


def load_seat_reviews(seat_prefix: str) -> tuple[dict[str, dict], list[dict]]:
    reviews = {}
    receipts = []
    for p in ALL_PACKETS:
        rf = RAW_DIR / f"{seat_prefix}_{p}.json"
        rcf = RAW_DIR / f"receipt_{seat_prefix}_{p}.json"
        if not rf.exists() or not rcf.exists():
            continue
        rc = json.loads(rcf.read_text(encoding="utf-8"))
        if not rc.get("schema_valid"):
            continue
        receipts.append(rc)
        obj = json.loads(rf.read_text(encoding="utf-8"))
        for r in obj["reviews"]:
            reviews[r["audit_id"]] = {**r, "packet_id": p}
    return reviews, receipts


def main():
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    manifest = json.loads((DATA_DIR / "manifest_130_draft_key_edits.json").read_text(encoding="utf-8"))
    items = manifest["items"]

    astra_revs, astra_receipts = load_seat_reviews("astra_ultra")
    fable_revs, fable_receipts = load_seat_reviews("fable51_max")
    fable_preflight = None
    if (RAW_DIR / "fable51_max_preflight_receipt.json").exists():
        fable_preflight = json.loads((RAW_DIR / "fable51_max_preflight_receipt.json").read_text(encoding="utf-8"))

    assert len(astra_revs) == len(items), f"Seat A incomplete: {len(astra_revs)}/{len(items)}"
    for rc in astra_receipts:
        assert rc["verified_model"] == "gpt-6-astra", f"Bad Seat A model: {rc}"
        assert rc["verified_effort"] == "ultra", f"Bad Seat A effort: {rc}"

    two_seat_complete = len(fable_revs) == len(items)

    # Build item ledger
    ledger_rows = []
    k1_verdict_by_key = {}
    k2_verdict_by_key = {}
    for it in items:
        aid = it["audit_id"]
        ar = astra_revs[aid]
        fr = fable_revs.get(aid)
        if two_seat_complete and fr is not None:
            # Conjunctive Rule 43 gate: ACCEPT iff both ACCEPT; LENIENT iff both in {ACCEPT, ACCEPT_WITH_CONVENTION_CAVEAT}
            if ar["verdict"] == "ACCEPT" and fr["verdict"] == "ACCEPT":
                comb = "ACCEPT"
            elif ar["verdict"] in ("ACCEPT", "ACCEPT_WITH_CONVENTION_CAVEAT") and fr["verdict"] in ("ACCEPT", "ACCEPT_WITH_CONVENTION_CAVEAT"):
                comb = "ACCEPT_WITH_CONVENTION_CAVEAT"
            elif "REJECT_K1_WRONG_OR_INCOMPLETE" in (ar["verdict"], fr["verdict"]):
                comb = "REJECT_K1_WRONG_OR_INCOMPLETE"
            else:
                comb = "REJECT_K0_ALREADY_CORRECT"
            rule43_status = "TWO_FAMILY_COMPLETE"
        else:
            comb = ar["verdict"]
            rule43_status = "PENDING_CLAUDE_FABLE_5_1_MAX"

        row = {
            "audit_id": aid,
            "key_set": it["key_set"],
            "task_key": it["task_key"],
            "split": it["split"],
            "template_group": it["template_group"],
            "matched100": int(it["matched100"]),
            "text_same": int(it["text_same"]),
            "mv_v2_equiv_to_k0": it["deterministic_checks"]["k0_vs_target_mv_v2_equiv"],
            "target_mv_v2_self_parse": it["deterministic_checks"]["target_mv_v2_self_parse"],
            "producer_model_id": it["producer_model_id"],
            "producer_role": it["producer_role"],
            "seat_a_checker_model_id": "gpt-6-astra",
            "seat_a_effort": "ultra",
            "seat_a_k0_status": ar["k0_status"],
            "seat_a_verdict": ar["verdict"],
            "seat_a_target_math_correct": int(ar["target_key_mathematically_correct"]),
            "seat_a_text_rewrite_faithful": ar["text_rewrite_faithful"],
            "seat_a_sympy_verified": int(ar["sympy_or_numeric_verified"]),
            "seat_a_corrected_key_if_rejected": ar["corrected_key_if_rejected"],
            "seat_a_rationale": ar["rationale"],
            "seat_b_checker_model_id": "claude-fable-5-1" if fr else "PENDING (claude-fable-5-1)",
            "seat_b_effort": "max" if fr else "max (pending)",
            "seat_b_verdict": fr["verdict"] if fr else "PENDING",
            "seat_b_rationale": fr["rationale"] if fr else "",
            "active_verdict": comb,
            "rule43_gate_status": rule43_status,
            "k0_boxed_key": it["k0_boxed_key"],
            "target_boxed_key": it["target_boxed_key"],
        }
        ledger_rows.append(row)
        if it["key_set"] == "K1":
            k1_verdict_by_key[it["task_key"]] = row
        else:
            k2_verdict_by_key[it["task_key"]] = row

    with open(RESULTS_DIR / "rule43_item_ledger.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(ledger_rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(ledger_rows)

    def summarize_slice(rows_slice: list[dict]) -> dict:
        n = len(rows_slice)
        c_acc = sum(1 for r in rows_slice if r["active_verdict"] == "ACCEPT")
        c_cav = sum(1 for r in rows_slice if r["active_verdict"] == "ACCEPT_WITH_CONVENTION_CAVEAT")
        c_rej_k0 = sum(1 for r in rows_slice if r["active_verdict"] == "REJECT_K0_ALREADY_CORRECT")
        c_rej_k0_true_valid = sum(
            1 for r in rows_slice if r["active_verdict"] == "REJECT_K0_ALREADY_CORRECT" and r["seat_a_k0_status"] == "K0_VALID"
        )
        c_rej_unfaithful_k0_wrong = c_rej_k0 - c_rej_k0_true_valid
        c_rej_k1 = sum(1 for r in rows_slice if r["active_verdict"] == "REJECT_K1_WRONG_OR_INCOMPLETE")
        c_lenient = c_acc + c_cav
        c_rej_tot = c_rej_k0 + c_rej_k1
        return {
            "n": n,
            "accept": c_acc,
            "accept_pct": round(c_acc / n * 100, 2) if n else 0.0,
            "accept_cp95": cp95(c_acc, n),
            "accept_with_caveat": c_cav,
            "lenient_accept_total": c_lenient,
            "lenient_accept_pct": round(c_lenient / n * 100, 2) if n else 0.0,
            "lenient_accept_cp95": cp95(c_lenient, n),
            "reject_k0_already_correct": c_rej_k0,
            "reject_k0_truly_valid": c_rej_k0_true_valid,
            "reject_unfaithful_rewrite_k0_wrong": c_rej_unfaithful_k0_wrong,
            "reject_k1_wrong_or_incomplete": c_rej_k1,
            "reject_total": c_rej_tot,
            "reject_pct": round(c_rej_tot / n * 100, 2) if n else 0.0,
            "reject_cp95": cp95(c_rej_tot, n),
            "sympy_verified": sum(r["seat_a_sympy_verified"] for r in rows_slice),
            "mv_v2_equiv_to_k0": sum(r["mv_v2_equiv_to_k0"] for r in rows_slice),
        }

    k1_rows = [r for r in ledger_rows if r["key_set"] == "K1"]
    k2_rows = [r for r in ledger_rows if r["key_set"] == "K2"]

    # Load Experiment 11 slot_scores.csv (10,154 rows) and verify K1_draft reproduces Experiment 11 bit-for-bit
    slot_rows = list(csv.DictReader(open(EXP11_RESULTS / "slot_scores.csv", encoding="utf-8")))
    exp11_summary = {
        (r["panel"], r["model"], r["split"]): r
        for r in csv.DictReader(open(EXP11_RESULTS / "model_summary.csv", encoding="utf-8"))
    }
    exp11_paired = json.loads((EXP11_RESULTS / "paired_drop_matched100.json").read_text(encoding="utf-8"))

    # Map variation key V:idx -> template id (year_id) for template-cluster bootstrap
    var_test = json.loads(
        subprocess.run(
            ["git", "-C", str(REPO), "show", "0c4e988:data/Putnam-AXIOM_Variations_v4/test.json"],
            check=True,
            capture_output=True,
            text=True,
        ).stdout
    )
    var_cluster_map = {f"V:{idx:03d}": f"{r['year']}_{r['id']}" for idx, r in enumerate(var_test)}
    matched_pairs = [(f"O:{var_test[i * 5]['year']}_{var_test[i * 5]['id']}", f"V:{i * 5:03d}") for i in range(100)]

    def slot_score_under_policy(r: dict, policy: str) -> tuple[int, bool]:
        """Return (mv_score, included_in_comparable_denominator)."""
        k = r["key"]
        mv0 = int(r["mv_K0"])
        mv1 = int(r["mv_K1"])
        mv2 = int(r["mv_K2"])
        if policy in ("K0_on_K1comp", "K1_draft", "K1_strict", "K1_lenient", "K1_clean_excl"):
            if r["text_same_K1"] != "1":
                return 0, False
            if policy == "K0_on_K1comp":
                return mv0, True
            if policy == "K1_draft":
                return mv1, True
            if r["key_changed_K1"] != "1":
                return mv0, True
            info = k1_verdict_by_key[k]
            v = info["active_verdict"]
            if policy == "K1_strict":
                return (mv1 if v == "ACCEPT" else mv0), True
            if policy == "K1_lenient":
                return (mv1 if v in ("ACCEPT", "ACCEPT_WITH_CONVENTION_CAVEAT") else mv0), True
            if policy == "K1_clean_excl":
                if v in ("ACCEPT", "ACCEPT_WITH_CONVENTION_CAVEAT"):
                    return mv1, True
                if v == "REJECT_K0_ALREADY_CORRECT" or info["seat_a_k0_status"] == "K0_VALID":
                    return mv0, True
                # Both K0 and K1 are defective on unchanged text -> exclude from clean comparable set
                return 0, False
        elif policy in ("K2_strict", "K2_lenient"):
            if r["text_same_K2"] != "1":
                return 0, False
            if r["key_changed_K2"] != "1":
                return mv0, True
            if k in k2_verdict_by_key:
                v = k2_verdict_by_key[k]["active_verdict"]
                if policy == "K2_strict":
                    return (mv2 if v == "ACCEPT" else mv0), True
                return (mv2 if v in ("ACCEPT", "ACCEPT_WITH_CONVENTION_CAVEAT") else mv0), True
            info = k1_verdict_by_key[k]
            v = info["active_verdict"]
            if policy == "K2_strict":
                return (mv1 if v == "ACCEPT" else mv0), True
            return (mv1 if v in ("ACCEPT", "ACCEPT_WITH_CONVENTION_CAVEAT") else mv0), True
        raise ValueError(policy)

    by_pms = collections.defaultdict(list)
    for r in slot_rows:
        by_pms[(r["panel"], r["model"], r["split"])].append(r)

    POLICIES = ["K1_strict", "K1_lenient", "K1_clean_excl", "K1_draft", "K2_strict", "K2_lenient"]
    # Per-policy deterministic RNG streams so identical score vectors across policies receive identical bootstrap intervals
    rng_row_by_pol = {pol: np.random.default_rng(SEED) for pol in POLICIES}
    rng_clust_by_pol = {pol: np.random.default_rng(SEED + 1) for pol in POLICIES}
    model_summary_out = []

    for (pname, model, split), rows in sorted(by_pms.items()):
        effort = rows[0]["thinking_effort"]
        base_comp = [r for r in rows if r["text_same_K1"] == "1"]
        k0_comp_acc = round(float(np.mean([int(r["mv_K0"]) for r in base_comp]) * 100.0), 2)

        # Assert exact reproduction of Exp 11 K0 & K1_draft percentages
        exp11_row = exp11_summary[(pname, model, split)]
        assert abs(k0_comp_acc - float(exp11_row["K1_acc_old_on_comparable_pct"])) < 1e-6

        entry = {
            "panel": pname,
            "model": model,
            "thinking_effort": effort,
            "split": split,
            "n_comparable_K1": len(base_comp),
            "acc_K0_pct": k0_comp_acc,
        }
        for pol in POLICIES:
            kept = []
            diffs_by_cluster = collections.defaultdict(list)
            diffs_flat = []
            old_vals = []
            new_vals = []
            for r in rows:
                sc_pol, inc = slot_score_under_policy(r, pol)
                if not inc:
                    continue
                sc_old = int(r["mv_K0"])
                kept.append(r)
                old_vals.append(sc_old)
                new_vals.append(sc_pol)
                d = float(sc_pol - sc_old)
                diffs_flat.append(d)
                cid = var_cluster_map[r["key"]] if split == "var" else r["key"]
                diffs_by_cluster[cid].append(d)

            acc_old = round(float(np.mean(old_vals) * 100.0), 2)
            acc_new = round(float(np.mean(new_vals) * 100.0), 2)
            d_arr = np.array(diffs_flat, dtype=float)
            rm, rlo, rhi = paired_boot_ci(d_arr, rng_row_by_pol[pol])
            cm, clo, chi = cluster_boot_ci([np.array(v, dtype=float) for v in diffs_by_cluster.values()], rng_clust_by_pol[pol])

            if pol == "K1_draft":
                assert abs(acc_new - float(exp11_row["K1_acc_new_on_comparable_pct"])) < 1e-6

            entry.update({
                f"{pol}_n": len(kept),
                f"{pol}_acc_old_pct": acc_old,
                f"{pol}_acc_new_pct": acc_new,
                f"{pol}_delta_pp": rm,
                f"{pol}_row_ci95_lo": rlo,
                f"{pol}_row_ci95_hi": rhi,
                f"{pol}_cluster_ci95_lo": clo,
                f"{pol}_cluster_ci95_hi": chi,
                f"{pol}_n_clusters": len(diffs_by_cluster),
                f"{pol}_fail_to_pass": int((d_arr > 0).sum()),
                f"{pol}_pass_to_fail": int((d_arr < 0).sum()),
            })
        model_summary_out.append(entry)

    with open(RESULTS_DIR / "verified_rescore_model_summary.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(model_summary_out[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(model_summary_out)

    # Rank stability across all 4 panel-splits for every policy
    rank_out = {}
    for pname in ("A_matched100", "B_full"):
        for split in ("orig", "var"):
            sub = [r for r in model_summary_out if r["panel"] == pname and r["split"] == split]
            for pol in POLICIES:
                old_v = [r[f"{pol}_acc_old_pct"] for r in sub]
                new_v = [r[f"{pol}_acc_new_pct"] for r in sub]
                rho = spearmanr(old_v, new_v)
                tau = kendalltau(old_v, new_v)
                rank_out[f"{pname}/{split}/{pol}"] = {
                    "n_models": len(sub),
                    "spearman": round(float(rho.statistic), 4),
                    "kendall": round(float(tau.statistic), 4),
                    "max_abs_delta_pp": round(max(abs(r[f"{pol}_delta_pp"]) for r in sub), 2),
                }

    # Paired drop on matched-100 across policies
    by_mk = {(r["model"], r["key"]): r for r in slot_rows if r["panel"] == "A_matched100"}
    m100_models = sorted({r["model"] for r in slot_rows if r["panel"] == "A_matched100"})
    paired_out = {}
    for pol in ("K1_strict", "K1_lenient", "K1_clean_excl", "K1_draft"):
        rng_p = np.random.default_rng(SEED)
        valid_pairs = []
        for o_key, v_key in matched_pairs:
            _, inc_o = slot_score_under_policy(by_mk[(m100_models[0], o_key)], pol)
            _, inc_v = slot_score_under_policy(by_mk[(m100_models[0], v_key)], pol)
            if inc_o and inc_v:
                valid_pairs.append((o_key, v_key))
        per_model = []
        for m in m100_models:
            so_old = np.array([int(by_mk[(m, o)]["mv_K0"]) for o, v in valid_pairs], dtype=float)
            sv_old = np.array([int(by_mk[(m, v)]["mv_K0"]) for o, v in valid_pairs], dtype=float)
            so_new = np.array([slot_score_under_policy(by_mk[(m, o)], pol)[0] for o, v in valid_pairs], dtype=float)
            sv_new = np.array([slot_score_under_policy(by_mk[(m, v)], pol)[0] for o, v in valid_pairs], dtype=float)
            d_old = so_old - sv_old
            d_new = so_new - sv_new
            idx = rng_p.integers(0, len(valid_pairs), size=(BOOT, len(valid_pairs)))
            b_old = d_old[idx].mean(axis=1) * 100.0
            b_new = d_new[idx].mean(axis=1) * 100.0
            per_model.append({
                "model": m,
                "thinking_effort": by_mk[(m, valid_pairs[0][0])]["thinking_effort"],
                "n_pairs": len(valid_pairs),
                "drop_old_pp": round(float(d_old.mean() * 100.0), 2),
                "drop_old_ci95": [round(float(np.percentile(b_old, 2.5)), 2), round(float(np.percentile(b_old, 97.5)), 2)],
                "drop_new_pp": round(float(d_new.mean() * 100.0), 2),
                "drop_new_ci95": [round(float(np.percentile(b_new, 2.5)), 2), round(float(np.percentile(b_new, 97.5)), 2)],
            })
        if pol == "K1_draft":
            assert len(valid_pairs) == exp11_paired["K1_pairs_both_comparable"] == 65
            assert round(st.median(p["drop_new_pp"] for p in per_model), 2) == exp11_paired["K1_median_drop_new_pp"]
        paired_out[pol] = {
            "n_pairs_retained": len(valid_pairs),
            "median_drop_old_pp": round(st.median(p["drop_old_pp"] for p in per_model), 2),
            "median_drop_new_pp": round(st.median(p["drop_new_pp"] for p in per_model), 2),
            "mean_drop_old_pp": round(st.mean(p["drop_old_pp"] for p in per_model), 2),
            "mean_drop_new_pp": round(st.mean(p["drop_new_pp"] for p in per_model), 2),
            "models_with_positive_new_drop_ci_excluding_0": sum(1 for p in per_model if p["drop_new_ci95"][0] > 0),
            "per_model": per_model,
        }

    # Stratified matched-pair drop breakdown on the 65 comparable matched-100 pairs
    import difflib as _difflib
    orig_v4_list = json.loads(
        subprocess.run(
            ["git", "-C", str(REPO), "show", "0c4e988:data/Putnam-AXIOM_Variations_v4/original.json"],
            check=True,
            capture_output=True,
            text=True,
        ).stdout
    )
    orig_v4_by_id = {f"{o['year']}_{o['id']}": o for o in orig_v4_list}

    def _last_box(sol: str) -> str:
        idx = sol.rfind("\\boxed{")
        if idx < 0:
            return ""
        depth, out = 0, []
        for ch in sol[idx + 7:]:
            if ch == "{":
                depth += 1
            elif ch == "}":
                if depth == 0:
                    break
                depth -= 1
            out.append(ch)
        return "".join(out).strip().replace(" ", "")

    strata_pairs = collections.defaultdict(list)
    for i in range(100):
        v_obj = var_test[i * 5]
        oid = f"{v_obj['year']}_{v_obj['id']}"
        o_obj = orig_v4_by_id[oid]
        okey, vkey = f"O:{oid}", f"V:{i * 5:03d}"
        ro, rv = by_mk[(m100_models[0], okey)], by_mk[(m100_models[0], vkey)]
        if ro["text_same_K1"] != "1" or rv["text_same_K1"] != "1":
            continue
        sim = _difflib.SequenceMatcher(None, o_obj["problem"], v_obj["problem"]).ratio()
        o_ans = _last_box(o_obj["solution"])
        v_ans = _last_box(v_obj["solution"])
        if vkey in k1_verdict_by_key and k1_verdict_by_key[vkey]["active_verdict"] in ("ACCEPT", "ACCEPT_WITH_CONVENTION_CAVEAT"):
            v_ans_corr = k1_verdict_by_key[vkey]["target_boxed_key"].replace(" ", "")
        else:
            v_ans_corr = v_ans
        same_ans_corr = (o_ans == v_ans_corr)
        vtype = v_obj.get("type", "unknown")
        strata_pairs[f"type_{vtype}"].append((okey, vkey))
        strata_pairs["same_answer_corrected" if same_ans_corr else "changed_answer_corrected"].append((okey, vkey))
        strata_pairs["sim_ge_090" if sim >= 0.90 else "sim_lt_090"].append((okey, vkey))
        if vtype == "constant" and not same_ans_corr:
            strata_pairs["genuine_constant_changed_answer"].append((okey, vkey))
        if vtype == "variable" and same_ans_corr:
            strata_pairs["pure_variable_same_answer"].append((okey, vkey))

    stratified_paired_out = {}
    for sname, spairs in sorted(strata_pairs.items()):
        srec = {"n_pairs": len(spairs)}
        for pol in ("K0", "K1_strict", "K1_lenient"):
            drops = []
            for m in m100_models:
                if pol == "K0":
                    vals = [int(by_mk[(m, o)]["mv_K0"]) - int(by_mk[(m, v)]["mv_K0"]) for o, v in spairs]
                else:
                    vals = [
                        slot_score_under_policy(by_mk[(m, o)], pol)[0] - slot_score_under_policy(by_mk[(m, v)], pol)[0]
                        for o, v in spairs
                    ]
                drops.append(float(np.mean(vals) * 100.0))
            srec[f"{pol}_median_pp"] = round(st.median(drops), 2)
            srec[f"{pol}_mean_pp"] = round(st.mean(drops), 2)
        stratified_paired_out[sname] = srec

    (RESULTS_DIR / "verified_paired_drop_matched100.json").write_text(json.dumps(paired_out, indent=2) + "\n", encoding="utf-8")

    # Summary JSON
    summary = {
        "rule43_gate_status": "TWO_FAMILY_COMPLETE" if two_seat_complete else "ONE_OF_TWO_SEATS_COMPLETE_CLAUDE_FABLE_5_1_MAX_PENDING",
        "data_gold_files_modified": 0,
        "paid_api_spend_usd": 0.0,
        "producer": {
            "k1_model_id": "claude-opus-5-5",
            "k1_source": "origin/audit/dataset-key-text-fixes-2026-12-10 @ 9ce5bf2 (Claude Code, Stanford grant)",
            "k2_source": "Experiment 09 follow-up proposals (claude-opus-5-5 + gpt-6-astra high)",
        },
        "checkers": {
            "seat_a": {
                "model_id": "gpt-6-astra",
                "thinking_effort": "ultra",
                "account": "personal-codex (~/.codex)",
                "items_completed": len(astra_revs),
                "packets_verified": len(astra_receipts),
            },
            "seat_b": {
                "model_id": "claude-fable-5-1",
                "thinking_effort": "max",
                "status": "COMPLETE" if two_seat_complete else "PENDING",
                "items_completed": len(fable_revs),
                "preflight_receipt": fable_preflight,
            },
        },
        "slices": {
            "k1_all_130": summarize_slice(k1_rows),
            "k1_orig_all_37": summarize_slice([r for r in k1_rows if r["split"] == "orig"]),
            "k1_var_all_93": summarize_slice([r for r in k1_rows if r["split"] == "var"]),
            "k1_comparable_all_64": summarize_slice([r for r in k1_rows if r["text_same"] == 1]),
            "k1_orig_comparable_19": summarize_slice([r for r in k1_rows if r["split"] == "orig" and r["text_same"] == 1]),
            "k1_var_comparable_45": summarize_slice([r for r in k1_rows if r["split"] == "var" and r["text_same"] == 1]),
            "k1_matched100_var_comparable_9": summarize_slice(
                [r for r in k1_rows if r["split"] == "var" and r["matched100"] == 1 and r["text_same"] == 1]
            ),
            "k1_matched100_comparable_10": summarize_slice([r for r in k1_rows if r["matched100"] == 1 and r["text_same"] == 1]),
            "k1_text_changed_66": summarize_slice([r for r in k1_rows if r["text_same"] == 0]),
            "k2_overlay_5": summarize_slice(k2_rows),
        },
        "private_proof_symbol_note": {
            "items": ["K1:O:1975_A4", "K1:V:230", "K1:V:231", "K1:V:232", "K1:V:233", "K1:O:1971_B5"],
            "mv_v2_score_diffs_on_1975_A4_family": sum(
                1
                for r in slot_rows
                if r["key"] in {"O:1975_A4", "V:230", "V:231", "V:232", "V:233"} and r["mv_K0"] != r["mv_K1"]
            ),
            "mv_v2_slots_checked_on_1975_A4_family": sum(
                1 for r in slot_rows if r["key"] in {"O:1975_A4", "V:230", "V:231", "V:232", "V:233"}
            ),
        },
        "rejected_or_caveated_items": [
            {
                "audit_id": r["audit_id"],
                "task_key": r["task_key"],
                "split": r["split"],
                "text_same": r["text_same"],
                "matched100": r["matched100"],
                "k0_status": r["seat_a_k0_status"],
                "verdict": r["active_verdict"],
                "k0_boxed_key": r["k0_boxed_key"],
                "target_boxed_key": r["target_boxed_key"],
                "corrected_key_if_rejected": r["seat_a_corrected_key_if_rejected"],
                "rationale": r["seat_a_rationale"],
            }
            for r in ledger_rows
            if r["active_verdict"] != "ACCEPT"
        ],
        "rank_stability": rank_out,
        "paired_drop_headlines": {k: {kk: vv for kk, vv in v.items() if kk != "per_model"} for k, v in paired_out.items()},
        "stratified_65_pair_breakdown": stratified_paired_out,
    }
    (RESULTS_DIR / "rule43_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({
        "rule43_gate_status": summary["rule43_gate_status"],
        "slices": summary["slices"],
        "paired_drop_headlines": summary["paired_drop_headlines"],
    }, indent=2))


if __name__ == "__main__":
    main()
