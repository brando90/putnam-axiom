#!/usr/bin/env python3
"""Independent read-only numerical, statistical, link, table, and governance audit for 12-28-2026 QA."""
from __future__ import annotations

import collections
import csv
import glob
import hashlib
import json
import os
import re
import statistics as st
import subprocess
from pathlib import Path

import numpy as np
from scipy.stats import beta, kendalltau, spearmanr

WT = Path("/Users/brandomiranda/.worktrees/putnam-axiom/exp12-rule43-1228")
EXP12 = WT / "experiments/12_rule43_cross_family_verification_of_exp11_draft_keys_start_28Dec2026"
EXP11 = WT / "experiments/11_old_vs_corrected_key_rescoring_of_archived_outputs_start_20Dec2026"


def git_out(*args: str) -> str:
    return subprocess.run(["git", "-C", str(WT), *args], check=True, capture_output=True, text=True).stdout


def cp95(k: int, n: int) -> list[float]:
    lo = 0.0 if k == 0 else float(beta.ppf(0.025, k, n - k + 1))
    hi = 1.0 if k == n else float(beta.ppf(0.975, k + 1, n - k))
    return [round(lo * 100, 2), round(hi * 100, 2)]


def slugify_github_heading(heading: str) -> str:
    # Strip markdown formatting links/backticks/bold
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", heading)
    s = s.replace("`", "").replace("*", "").replace("_", "_")
    s = s.strip().lower()
    # GitHub heading slug: remove punctuation except hyphen, underscore, space
    out = []
    for ch in s:
        if ch.isalnum() or ch in (" ", "-", "_"):
            out.append(ch)
    slug = "".join(out).replace(" ", "-")
    return slug


def check_links_in_markdown(md_path: Path) -> list[dict]:
    text = md_path.read_text(encoding="utf-8")
    # Build headings map for self-anchors
    headings_cache: dict[Path, set[str]] = {}

    def get_headings(p: Path) -> set[str]:
        if p not in headings_cache:
            slugs = set()
            counts: dict[str, int] = collections.defaultdict(int)
            for line in p.read_text(encoding="utf-8").splitlines():
                m = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
                if m:
                    base = slugify_github_heading(m.group(2))
                    c = counts[base]
                    counts[base] += 1
                    slugs.add(base if c == 0 else f"{base}-{c}")
            headings_cache[p] = slugs
        return headings_cache[p]

    issues = []
    # Strip fenced code blocks before link parsing
    lines = text.splitlines()
    in_fence = False
    for lineno, line in enumerate(lines, 1):
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for m in re.finditer(r"(?<!!)\[([^\]]+)\]\(([^)]+)\)", line):
            label, target = m.group(1), m.group(2).strip()
            if target.startswith(("http://", "https://", "mailto:", "conversation://")):
                continue
            if "#" in target:
                path_part, anchor = target.split("#", 1)
            else:
                path_part, anchor = target, ""
            target_file = md_path if not path_part else (md_path.parent / path_part).resolve()
            if not target_file.exists():
                issues.append({
                    "file": str(md_path.relative_to(WT)),
                    "line": lineno,
                    "label": label,
                    "target": target,
                    "error": f"Missing path on disk: {target_file}",
                })
            elif anchor and target_file.is_file() and target_file.suffix.lower() == ".md":
                slugs = get_headings(target_file)
                if anchor not in slugs:
                    issues.append({
                        "file": str(md_path.relative_to(WT)),
                        "line": lineno,
                        "label": label,
                        "target": target,
                        "error": f"Anchor #{anchor} not in headings {sorted(slugs)}",
                    })
    return issues


def main():
    report = {}

    # 1. Check data/ untouched
    data_diff_main = git_out("diff", "0c4e988", "--", "data/")
    data_status = git_out("status", "--porcelain", "--", "data/")
    report["data_untouched"] = {
        "diff_vs_0c4e988_bytes": len(data_diff_main),
        "status_porcelain": data_status.strip(),
    }

    # 2. Reconstruct 130 K1 + 5 K2 manifest directly from git refs 0c4e988 and 9ce5bf2
    def lastbox(s: str) -> str | None:
        i = s.rfind("\\boxed{")
        if i < 0:
            return None
        j, d = i + 7, 1
        while j < len(s) and d:
            d += {"{": 1, "}": -1}.get(s[j], 0)
            j += 1
        return s[i + 7 : j - 1]

    def norm(s: str) -> str:
        return re.sub(r"\s+", " ", s).strip()

    orig0 = {f"O:{r['id']}": r for r in json.loads(git_out("show", "0c4e988:data/Putnam_AXIOM_Original_v3.json"))}
    orig1 = {f"O:{r['id']}": r for r in json.loads(git_out("show", "9ce5bf2:data/Putnam_AXIOM_Original_v3.json"))}
    var0 = json.loads(git_out("show", "0c4e988:data/Putnam-AXIOM_Variations_v4/test.json"))
    var1 = json.loads(git_out("show", "9ce5bf2:data/Putnam-AXIOM_Variations_v4/test.json"))

    k1_orig_changed = [k for k in sorted(orig0) if lastbox(orig0[k]["solution"]) != lastbox(orig1[k]["solution"])]
    k1_var_changed = [f"V:{i:03d}" for i in range(500) if lastbox(var0[i]["solution"]) != lastbox(var1[i]["solution"])]
    orig_text_changed = [k for k in sorted(orig0) if norm(orig0[k]["problem"]) != norm(orig1[k]["problem"])]
    var_text_changed = [f"V:{i:03d}" for i in range(500) if norm(var0[i]["problem"]) != norm(var1[i]["problem"])]

    manifest = json.loads((EXP12 / "expt_v1/data/manifest_130_draft_key_edits.json").read_text(encoding="utf-8"))
    m_k1_orig = [x["task_key"] for x in manifest["items"] if x["key_set"] == "K1" and x["split"] == "orig"]
    m_k1_var = [x["task_key"] for x in manifest["items"] if x["key_set"] == "K1" and x["split"] == "var"]
    assert m_k1_orig == k1_orig_changed, "K1 orig mismatch!"
    assert m_k1_var == k1_var_changed, "K1 var mismatch!"

    report["dataset_diffs"] = {
        "k1_orig_key_changed": len(k1_orig_changed),
        "k1_var_key_changed": len(k1_var_changed),
        "orig_text_changed_total": len(orig_text_changed),
        "var_text_changed_total": len(var_text_changed),
        "orig_comparable_total": 522 - len(orig_text_changed),
        "var_comparable_total": 500 - len(var_text_changed),
    }

    # 3. Verify Seat A receipts & actual rollout logs + check if python/sympy tool calls actually ran in events
    raw_dir = EXP12 / "expt_v1/results/raw_reviews"
    pkt_names = ["orig_b1", "orig_b2", "orig_b3", "orig_b4", "var_b1", "var_b2", "var_b3", "var_b4"]
    packet_verif = {}
    for p in pkt_names:
        rc = json.loads((raw_dir / f"receipt_astra_ultra_{p}.json").read_text(encoding="utf-8"))
        ev_txt = (raw_dir / f"events_astra_ultra_{p}.jsonl").read_text(encoding="utf-8")
        cmd_count = ev_txt.count('"command_execution"')
        sympy_mentions = ev_txt.lower().count("sympy")
        roll_path = rc.get("rollout_path")
        roll_exists = bool(roll_path and os.path.exists(roll_path))
        roll_models, roll_efforts = set(), set()
        if roll_exists:
            with open(roll_path, encoding="utf-8") as f:
                for line in f:
                    try:
                        d = json.loads(line)
                    except Exception:
                        continue
                    if d.get("type") == "turn_context":
                        pl = d.get("payload", {})
                        roll_models.add(pl.get("model"))
                        roll_efforts.add(pl.get("effort"))
        packet_verif[p] = {
            "n_items": rc["n_items"],
            "elapsed_sec": rc["elapsed_sec"],
            "receipt_model": rc["verified_model"],
            "receipt_effort": rc["verified_effort"],
            "rollout_exists": roll_exists,
            "rollout_models": sorted(roll_models),
            "rollout_efforts": sorted(roll_efforts),
            "command_executions_in_events": cmd_count,
            "sympy_mentions_in_events": sympy_mentions,
            "paid_api_spend_usd": rc["paid_api_spend_usd"],
        }
    report["seat_a_rollout_verification"] = packet_verif

    # 4. Blindness deep check across all 8 packets (search for ANY accuracy, consensus, model name, slot_scores, etc.)
    leak_hits = []
    banned_patterns = [
        "fable", "astra", "gemini", "sonnet", "opus55", "qwen", "deepseek", "kimik3", "glm53", "gpt4o", "gpt55",
        "n_match", "consensus", "slot_scores", "paired_drop", "82.42", "94.85", "10.77",
    ]
    for p in pkt_names:
        ptxt = (EXP12 / f"expt_v1/data/packets/{p}.json").read_text(encoding="utf-8")
        # Note: producer_role mentions "Claude Opus 5.5" and "GPT-6 Astra high", so exclude producer fields
        pobj = json.loads(ptxt)
        for it in pobj["items"]:
            stripped = {k: v for k, v in it.items() if k not in ("producer_model_id", "producer_role")}
            s_low = json.dumps(stripped).lower()
            for pat in banned_patterns:
                if pat in s_low:
                    leak_hits.append((p, it["audit_id"], pat))
    report["blindness_leak_hits_excluding_producer_field"] = leak_hits

    # 5. Recompute all ledger slice counts, CP95 intervals, and inspect taxonomy cross-tab (k0_status vs verdict)
    ledger = list(csv.DictReader(open(EXP12 / "expt_v1/results/rule43_item_ledger.csv", encoding="utf-8")))
    summary = json.loads((EXP12 / "expt_v1/results/rule43_summary.json").read_text(encoding="utf-8"))
    assert len(ledger) == 135

    k1_ledger = [r for r in ledger if r["key_set"] == "K1"]
    k2_ledger = [r for r in ledger if r["key_set"] == "K2"]

    slice_defs = {
        "k1_all_130": k1_ledger,
        "k1_orig_all_37": [r for r in k1_ledger if r["split"] == "orig"],
        "k1_var_all_93": [r for r in k1_ledger if r["split"] == "var"],
        "k1_comparable_all_64": [r for r in k1_ledger if r["text_same"] == "1"],
        "k1_orig_comparable_19": [r for r in k1_ledger if r["split"] == "orig" and r["text_same"] == "1"],
        "k1_var_comparable_45": [r for r in k1_ledger if r["split"] == "var" and r["text_same"] == "1"],
        "k1_matched100_comparable_10": [r for r in k1_ledger if r["matched100"] == "1" and r["text_same"] == "1"],
        "k1_text_changed_66": [r for r in k1_ledger if r["text_same"] == "0"],
        "k2_overlay_5": k2_ledger,
    }
    slice_mismatches = []
    for sname, srows in slice_defs.items():
        n = len(srows)
        acc = sum(1 for r in srows if r["active_verdict"] == "ACCEPT")
        cav = sum(1 for r in srows if r["active_verdict"] == "ACCEPT_WITH_CONVENTION_CAVEAT")
        rk0 = sum(1 for r in srows if r["active_verdict"] == "REJECT_K0_ALREADY_CORRECT")
        rk1 = sum(1 for r in srows if r["active_verdict"] == "REJECT_K1_WRONG_OR_INCOMPLETE")
        got = summary["slices"][sname]
        if (got["n"], got["accept"], got["accept_with_caveat"], got["reject_k0_already_correct"], got["reject_k1_wrong_or_incomplete"]) != (n, acc, cav, rk0, rk1):
            slice_mismatches.append((sname, got, (n, acc, cav, rk0, rk1)))
        if got["accept_cp95"] != cp95(acc, n) or got["lenient_accept_cp95"] != cp95(acc + cav, n) or got["reject_cp95"] != cp95(rk0 + rk1, n):
            slice_mismatches.append((sname, "cp95_mismatch"))
    report["slice_mismatches"] = slice_mismatches

    # Check matched100 comparable split by orig vs var!
    m100_comp_orig = [r for r in k1_ledger if r["matched100"] == "1" and r["text_same"] == "1" and r["split"] == "orig"]
    m100_comp_var = [r for r in k1_ledger if r["matched100"] == "1" and r["text_same"] == "1" and r["split"] == "var"]
    report["matched100_comparable_breakdown"] = {
        "orig_n": len(m100_comp_orig),
        "orig_verdicts": [(r["audit_id"], r["active_verdict"]) for r in m100_comp_orig],
        "var_n": len(m100_comp_var),
        "var_accept": sum(1 for r in m100_comp_var if r["active_verdict"] == "ACCEPT"),
        "var_lenient": sum(1 for r in m100_comp_var if r["active_verdict"] in ("ACCEPT", "ACCEPT_WITH_CONVENTION_CAVEAT")),
        "var_verdicts": [(r["audit_id"], r["active_verdict"]) for r in m100_comp_var],
    }

    # Taxonomy cross-tab: k0_status vs active_verdict on K1 (130 items)
    crosstab = collections.Counter((r["seat_a_k0_status"], r["active_verdict"], int(r["text_same"])) for r in k1_ledger)
    report["k1_taxonomy_crosstab"] = [
        {"k0_status": k0s, "verdict": v, "text_same": ts, "count": cnt}
        for (k0s, v, ts), cnt in sorted(crosstab.items())
    ]

    # Also check target_math_correct vs verdict and text_rewrite_faithful vs verdict
    faithful_crosstab = collections.Counter(
        (r["seat_a_text_rewrite_faithful"], r["seat_a_target_math_correct"], r["active_verdict"]) for r in k1_ledger
    )
    report["k1_faithful_math_verdict_crosstab"] = [
        {"text_rewrite_faithful": f, "target_math_correct": int(m), "verdict": v, "count": cnt}
        for (f, m, v), cnt in sorted(faithful_crosstab.items())
    ]

    # 6. Independently verify re-scoring of all 10,154 slot rows, model summaries, rank correlations, and paired drops
    slot_rows = list(csv.DictReader(open(EXP11 / "expt_v1/results/slot_scores.csv", encoding="utf-8")))
    assert len(slot_rows) == 10154
    k1_by_key = {r["task_key"]: r for r in k1_ledger}
    k2_by_key = {r["task_key"]: r for r in k2_ledger}

    exp12_model_sum = list(csv.DictReader(open(EXP12 / "expt_v1/results/verified_rescore_model_summary.csv", encoding="utf-8")))
    point_mismatches = []
    by_pms = collections.defaultdict(list)
    for r in slot_rows:
        by_pms[(r["panel"], r["model"], r["split"])].append(r)

    for row in exp12_model_sum:
        key = (row["panel"], row["model"], row["split"])
        rs = by_pms[key]
        for pol in ("K1_strict", "K1_lenient", "K1_clean_excl", "K1_draft", "K2_strict", "K2_lenient"):
            old_s, new_s = [], []
            f2p, p2f = 0, 0
            for r in rs:
                k = r["key"]
                mv0, mv1, mv2 = int(r["mv_K0"]), int(r["mv_K1"]), int(r["mv_K2"])
                if pol.startswith("K1"):
                    if r["text_same_K1"] != "1":
                        continue
                    if pol == "K1_draft":
                        sc = mv1
                    elif r["key_changed_K1"] != "1":
                        sc = mv0
                    else:
                        info = k1_by_key[k]
                        v = info["active_verdict"]
                        if pol == "K1_strict":
                            sc = mv1 if v == "ACCEPT" else mv0
                        elif pol == "K1_lenient":
                            sc = mv1 if v in ("ACCEPT", "ACCEPT_WITH_CONVENTION_CAVEAT") else mv0
                        else:  # K1_clean_excl
                            if v in ("ACCEPT", "ACCEPT_WITH_CONVENTION_CAVEAT"):
                                sc = mv1
                            elif v == "REJECT_K0_ALREADY_CORRECT" or info["seat_a_k0_status"] == "K0_VALID":
                                sc = mv0
                            else:
                                continue
                else:  # K2
                    if r["text_same_K2"] != "1":
                        continue
                    if r["key_changed_K2"] != "1":
                        sc = mv0
                    elif k in k2_by_key:
                        v = k2_by_key[k]["active_verdict"]
                        sc = (mv2 if v == "ACCEPT" else mv0) if pol == "K2_strict" else (mv2 if v in ("ACCEPT", "ACCEPT_WITH_CONVENTION_CAVEAT") else mv0)
                    else:
                        v = k1_by_key[k]["active_verdict"]
                        sc = (mv1 if v == "ACCEPT" else mv0) if pol == "K2_strict" else (mv1 if v in ("ACCEPT", "ACCEPT_WITH_CONVENTION_CAVEAT") else mv0)
                old_s.append(mv0)
                new_s.append(sc)
                if sc > mv0:
                    f2p += 1
                elif sc < mv0:
                    p2f += 1
            n = len(old_s)
            acc_old = round(sum(old_s) / n * 100, 2)
            acc_new = round(sum(new_s) / n * 100, 2)
            delta = round((sum(new_s) - sum(old_s)) / n * 100, 2)
            if (int(row[f"{pol}_n"]), float(row[f"{pol}_acc_old_pct"]), float(row[f"{pol}_acc_new_pct"]), float(row[f"{pol}_delta_pp"]), int(row[f"{pol}_fail_to_pass"]), int(row[f"{pol}_pass_to_fail"])) != (n, acc_old, acc_new, delta, f2p, p2f):
                point_mismatches.append((key, pol, (n, acc_old, acc_new, delta, f2p, p2f)))
    report["rescore_point_mismatches"] = point_mismatches

    # Check paired drops independently
    paired_json = json.loads((EXP12 / "expt_v1/results/verified_paired_drop_matched100.json").read_text(encoding="utf-8"))
    matched_pairs = [(f"O:{var0[i * 5]['year']}_{var0[i * 5]['id']}", f"V:{i * 5:03d}") for i in range(100)]
    by_mk = {(r["model"], r["key"]): r for r in slot_rows if r["panel"] == "A_matched100"}
    m100_models = sorted({r["model"] for r in slot_rows if r["panel"] == "A_matched100"})
    paired_mismatches = []
    for pol in ("K1_strict", "K1_lenient", "K1_clean_excl", "K1_draft"):
        # check retained pairs
        kept_pairs = [
            (o, v)
            for (o, v) in matched_pairs
            if by_mk[(m100_models[0], o)]["text_same_K1"] == "1" and by_mk[(m100_models[0], v)]["text_same_K1"] == "1"
        ]
        if len(kept_pairs) != paired_json[pol]["n_pairs_retained"]:
            paired_mismatches.append((pol, "n_pairs", len(kept_pairs), paired_json[pol]["n_pairs_retained"]))
        drops_old, drops_new = [], []
        for pm in paired_json[pol]["per_model"]:
            m = pm["model"]
            d0, d1 = [], []
            for o, v in kept_pairs:
                ro, rv = by_mk[(m, o)], by_mk[(m, v)]
                d0.append(int(ro["mv_K0"]) - int(rv["mv_K0"]))
                # new scores
                def get_s(r):
                    if pol == "K1_draft":
                        return int(r["mv_K1"])
                    if r["key_changed_K1"] != "1":
                        return int(r["mv_K0"])
                    vv = k1_by_key[r["key"]]["active_verdict"]
                    if pol == "K1_strict":
                        return int(r["mv_K1"]) if vv == "ACCEPT" else int(r["mv_K0"])
                    return int(r["mv_K1"]) if vv in ("ACCEPT", "ACCEPT_WITH_CONVENTION_CAVEAT") else int(r["mv_K0"])
                d1.append(get_s(ro) - get_s(rv))
            m0 = round(sum(d0) / len(d0) * 100, 2)
            m1 = round(sum(d1) / len(d1) * 100, 2)
            drops_old.append(m0)
            drops_new.append(m1)
            if m0 != pm["drop_old_pp"] or m1 != pm["drop_new_pp"]:
                paired_mismatches.append((pol, m, (m0, m1), (pm["drop_old_pp"], pm["drop_new_pp"])))
        if round(st.median(drops_old), 2) != paired_json[pol]["median_drop_old_pp"]:
            paired_mismatches.append((pol, "median_old"))
        if round(st.median(drops_new), 2) != paired_json[pol]["median_drop_new_pp"]:
            paired_mismatches.append((pol, "median_new"))
        if round(st.mean(drops_old), 2) != paired_json[pol]["mean_drop_old_pp"]:
            paired_mismatches.append((pol, "mean_old"))
        if round(st.mean(drops_new), 2) != paired_json[pol]["mean_drop_new_pp"]:
            paired_mismatches.append((pol, "mean_new"))
    report["paired_drop_mismatches"] = paired_mismatches

    # 7. Check links across all target Markdown files
    md_targets = [
        WT / "README.md",
        WT / "docs/HONEST_VENUE_ERRATA_AND_AWARD_ASSESSMENT_12-28-2026.md",
        WT / "experiments/README.md",
        EXP12 / "README.md",
        EXP12 / "PROTOCOL.md",
        EXP12 / "results.md",
        EXP12 / "CKPT_exp12_rule43_draft_key_verification.md",
        EXP12 / "expt_v1/cc.md",
        EXP12 / "expt_v1/results/RESULTS_rule43_draft_key_verification.md",
        EXP11 / "PROTOCOL.md",
        EXP11 / "results.md",
        EXP11 / "expt_v1/qa/light_qa_12-20-2026/README.md",
        EXP11 / "expt_v1/qa/postfix_recheck_12-28-2026/README.md",
    ]
    all_link_issues = []
    for mp in md_targets:
        all_link_issues.extend(check_links_in_markdown(mp))
    report["link_issues"] = all_link_issues

    # 8. Check every Markdown table in target files for Thinking effort column/field
    table_audit = []
    for mp in md_targets:
        lines = mp.read_text(encoding="utf-8").splitlines()
        for idx, line in enumerate(lines):
            if line.strip().startswith("|") and idx + 1 < len(lines) and re.match(r"^\s*\|[\s:\-|]+\|\s*$", lines[idx + 1]):
                # Found table header
                if idx == 0 or not lines[idx - 1].strip().startswith("|"):
                    has_effort = "effort" in line.lower()
                    table_audit.append({
                        "file": str(mp.relative_to(WT)),
                        "line": idx + 1,
                        "header": line.strip(),
                        "has_thinking_effort_col": has_effort,
                    })
    report["markdown_tables"] = table_audit

    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
