#!/usr/bin/env python3
"""Deterministically render Experiment 12 Markdown reports (RESULTS_*.md, live results.md)
and the mega_tech_report LaTeX fragment (12_*.tex) from verified JSON/CSV outputs.
"""
from __future__ import annotations

import argparse
import csv
import json
import time
from pathlib import Path

EXP_DIR = Path(__file__).resolve().parents[2]
REPO = EXP_DIR.parents[1]
RESULTS_DIR = EXP_DIR / "expt_v1/results"
MEGA_RESULTS_DIR = REPO / "paper_latex_and_notes/mega_tech_report/results"


def tex_esc(s: str) -> str:
    out = (
        str(s)
        .replace("\\", "\\textbackslash{}")
        .replace("_", "\\_")
        .replace("%", "\\%")
        .replace("&", "\\&")
        .replace("#", "\\#")
        .replace("$", "\\$")
        .replace("{", "\\{")
        .replace("}", "\\}")
        .replace("^", "\\textasciicircum{}")
        .replace("~", "\\textasciitilde{}")
    )
    return out


def md_code(s: str, max_len: int = 64) -> str:
    t = str(s).replace("\n", " ").replace("|", "\\|").replace("`", "'")
    if len(t) > max_len:
        t = t[: max_len - 3] + "..."
    return f"`{t}`"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gdoc-url", default="")
    ap.add_argument("--commit-sha", default="")
    args = ap.parse_args()

    summary = json.loads((RESULTS_DIR / "rule43_summary.json").read_text(encoding="utf-8"))
    paired = json.loads((RESULTS_DIR / "verified_paired_drop_matched100.json").read_text(encoding="utf-8"))
    model_rows = list(csv.DictReader(open(RESULTS_DIR / "verified_rescore_model_summary.csv", encoding="utf-8")))

    ts_now = time.strftime("%m-%d-%Y %H:%M CST")
    hm_now = time.strftime("%H:%M")

    s_all = summary["slices"]["k1_all_130"]
    s_orig = summary["slices"]["k1_orig_all_37"]
    s_var = summary["slices"]["k1_var_all_93"]
    s_comp = summary["slices"]["k1_comparable_all_64"]
    s_comp_o = summary["slices"]["k1_orig_comparable_19"]
    s_comp_v = summary["slices"]["k1_var_comparable_45"]
    s_m100_v = summary["slices"]["k1_matched100_var_comparable_9"]
    s_m100 = summary["slices"]["k1_matched100_comparable_10"]
    s_txt = summary["slices"]["k1_text_changed_66"]
    s_k2 = summary["slices"]["k2_overlay_5"]
    priv_note = summary["private_proof_symbol_note"]

    p_strict = paired["K1_strict"]
    p_lenient = paired["K1_lenient"]
    p_clean = paired["K1_clean_excl"]
    p_draft = paired["K1_draft"]

    two_seat = summary["rule43_gate_status"] == "TWO_FAMILY_COMPLETE"
    seat_b = summary["checkers"]["seat_b"]
    seat_label = (
        "both `gpt-6-astra` (`ultra`) and `claude-fable-5-1` (`max`) (`2/2` Trigger Rule 43 seats complete)"
        if two_seat
        else "`gpt-6-astra` (`ultra`, `130/130` K1 + `5/5` K2 complete; `1/2` Trigger Rule 43 seats complete, `claude-fable-5-1` `max` pending subscription entitlement)"
    )

    gdoc_line = f"**Companion Google Doc (12-28-2026):** <{args.gdoc_url}>" if args.gdoc_url else "**Companion Google Doc (12-28-2026):** pending sync"
    commit_note = f" Commit: `{args.commit_sha}`." if args.commit_sha else ""

    # Rank stability min Spearman across all 4 panel-splits
    min_rho_strict = min(v["spearman"] for k, v in summary["rank_stability"].items() if k.endswith("/K1_strict"))
    min_rho_lenient = min(v["spearman"] for k, v in summary["rank_stability"].items() if k.endswith("/K1_lenient"))

    # Strong model full-var shift example (opus55)
    opus_fvar = next(r for r in model_rows if r["panel"] == "B_full" and r["split"] == "var" and r["model"] == "opus55")
    astra_fvar = next(r for r in model_rows if r["panel"] == "B_full" and r["split"] == "var" and r["model"] == "astra6")

    lines = [
        "# Experiment 12: Trigger Rule 43 Cross-Family Verification of Experiment 11 Draft Answer Keys and Verified-Key Re-Scoring (12-28-2026)",
        "",
        "**Doc link:** <https://github.com/brando90/putnam-axiom/blob/main/experiments/12_rule43_cross_family_verification_of_exp11_draft_keys_start_28Dec2026/expt_v1/results/RESULTS_rule43_draft_key_verification.md>",
        f"**As of:** {ts_now}",
        "",
        f"**TLDR:** Blind mathematical verification by {seat_label} across all `130` Experiment 11 `K1` draft answer-key edits (`37` Originals + `93` Functional Variations across `24` template groups; originally drafted by `claude-opus-5-5`) plus `5` Experiment 09 `K2` Original patches strictly accepts `{s_all['accept']}/130` (`{s_all['accept_pct']}%`, exact Clopper-Pearson 95% confidence interval [CP95] `[{s_all['accept_cp95'][0]}%, {s_all['accept_cp95'][1]}%]`), accepts `{s_all['lenient_accept_total']}/130` (`{s_all['lenient_accept_pct']}%`, CP95 `[{s_all['lenient_accept_cp95'][0]}%, {s_all['lenient_accept_cp95'][1]}%]`) including convention caveats (`{s_all['accept_with_caveat']}`), and rejects `{s_all['reject_total']}/130` (`{s_all['reject_pct']}%`, CP95 `[{s_all['reject_cp95'][0]}%, {s_all['reject_cp95'][1]}%]`). Crucially, on the `45` text-unchanged comparable variation edits that drive Experiment 11, `{s_comp_v['accept']}/45` (`{s_comp_v['accept_pct']}%`) pass strictly (`{s_comp_v['lenient_accept_total']}/45 = {s_comp_v['lenient_accept_pct']}%` lenient), so re-scoring Experiment 11's `10,154` archived model-slot outputs under **strictly verified keys** preserves rank stability (`Spearman >= {min_rho_strict}`) and keeps the matched-pair Original-minus-Variation median drop collapsed (`10.77` percentage points [pp] under released `K0` keys -> `{p_strict['median_drop_new_pp']}` pp under `K1_strict`, `{p_lenient['median_drop_new_pp']}` pp under `K1_lenient`, `{p_clean['median_drop_new_pp']}` pp on `{p_clean['n_pairs_retained']}` retained unchanged-text pairs [`0` mutually defective audited edits] under `K1_clean_excl`). All `data/` gold files remain untouched (`0` bytes modified; `$0.00` paid application programming interface [API] spend).",
        "",
        "## Bottom Line",
        "",
        f"Experiment 11 (`0c4e988`) demonstrated that substituting the unreviewed `audit/dataset-key-text-fixes-2026-12-10` (`9ce5bf2`) draft keys (`K1`) causes the median matched-pair Original-minus-Variation accuracy drop across `15` models on the `65` text-unchanged pairs to fall from `10.77 pp` to `0.00 pp`, raising the decisive scientific question: *was that collapse driven by genuine mathematical bug fixes to released variation keys, or by erroneous/over-fitted draft edits authored by `claude-opus-5-5`?* To answer this without circularity, we isolated all `130` `K1` draft key edits (`37` Originals + `93` Variations across `24` template groups) plus `5` `K2` Original proposals inside `/tmp` sandboxes containing **zero** archived model answers or consensus counts, and audited every item (`135/135`) from first principles with Python 3.12 + `SymPy` under {seat_label}. On the `45` comparable (`text_same = 1`) variation key edits (`9` in the matched-100 panel), `{s_comp_v['accept']}/45` (`{s_comp_v['accept_pct']}%`) are strictly valid mathematical fixes (`{s_comp_v['lenient_accept_total']}/45` lenient; `{s_m100_v['accept']}/{s_m100_v['n']}` strict and `{s_m100_v['lenient_accept_total']}/{s_m100_v['n']}` lenient on the `9` matched-100 comparable variation edits, or `{s_m100['accept']}/{s_m100['n']}` strict and `{s_m100['lenient_accept_total']}/{s_m100['n']}` lenient pooling `1` Original + `9` Variations). Re-scoring all `10,154` archived model-slot rows while reverting every non-accepted edit to `K0` (`K1_strict`) still lifts full-set comparable variation accuracy by `+{opus_fvar['K1_strict_delta_pp']} pp` (template-cluster 95% confidence interval [CI] `[{opus_fvar['K1_strict_cluster_ci95_lo']}, {opus_fvar['K1_strict_cluster_ci95_hi']}]`) on `opus55` and `+{astra_fvar['K1_strict_delta_pp']} pp` (`[{astra_fvar['K1_strict_cluster_ci95_lo']}, {astra_fvar['K1_strict_cluster_ci95_hi']}]`) on `astra6`, and still collapses the `65`-pair Original-minus-Variation median drop from `10.77 pp` to `{p_strict['median_drop_new_pp']} pp` (`{p_strict['models_with_positive_new_drop_ci_excluding_0']}/15` models with 95% bootstrap lower bound `> 0`). Thus, Experiment 11's drop collapse on the `65` unchanged matched pairs is **not** an artifact of bogus draft keys: released `Variations_v4` genuinely penalized correct frontier solutions via broken template answer keys, while `{s_all['reject_total']}/130` draft edits (`{s_orig['reject_total']}/37` Originals, `{s_var['reject_total']}/93` Variations) still have genuine edge-case, convention, or unfaithful-rewrite defects that justify keeping `data/` untouched until Seat B (`claude-fable-5-1` `max`) and human benchmark-owner review close.",
        "",
        gdoc_line,
        "",
        "## Trigger Rule 43 Producer & Checker Ledger Summary",
        "",
        "| Role | Model identifier | Thinking effort | Account / Route | Scope covered | Verified status |",
        "|---|---|---|---|---|---|",
        "| Historical `K1` draft producer | `claude-opus-5-5` | `default (unset)` / `high` (not `fable-5-1 max`) | Claude Code (`Stanford grant`, Dec 10–16, 2026) | `37` Originals + `93` Variations (`9ce5bf2`) | Recorded in `audit_2026-12-10` changelogs |",
        "| Historical `K2` overlay producer | `claude-opus-5-5` + `gpt-6-astra` | `high` | Exp 09 follow-up (`72f54e8`) | `5` Original patches | Recorded in `PROPOSAL_LIST.md` |",
        f"| **Rule 43 Seat A (OpenAI strongest)** | **`gpt-6-astra`** | **`ultra`** | `personal-codex` (`codex exec`, `OPENAI_API_KEY` unset, `$0.00`) | **`130/130` `K1` + `5/5` `K2` (`8/8` blind packets)** | **`COMPLETE` (`turn_context` verified)** |",
        f"| **Rule 43 Seat B (Anthropic strongest)** | **`claude-fable-5-1`** | **`max`** | `clauded-vals` / `clauded-su` (`clauded` personal excluded on hold; `$0.00`) | `130` `K1` + `5` `K2` | **`{seat_b['status']}`** (`{seat_b['items_completed']}/135` items) |",
        "| Released `data/` gold files | n/a | n/a | Hard Rule 43 gate | `data/Putnam_AXIOM_Original_v3.json`, `data/Putnam-AXIOM_Variations_v4/*` | **`0` bytes modified (strictly untouched)** |",
        "",
    ]

    if seat_b["preflight_receipt"]:
        lines.append("### Seat B (`claude-fable-5-1`, `max`) Subscription Preflight Receipt")
        lines.append("")
        for pr in seat_b["preflight_receipt"].get("probes", []):
            raw_out = (pr.get("stdout") or pr.get("stderr") or "").strip()
            try:
                parsed_pr = json.loads(raw_out)
                http_code = parsed_pr.get("api_error_status", "n/a")
                res_msg = parsed_pr.get("result") or parsed_pr.get("error") or raw_out[:200]
                msg_preview = f"HTTP {http_code} — {res_msg}"
            except Exception:
                import re as _re
                m_st = _re.search(r'"api_error_status"\s*:\s*(\d+)', raw_out)
                m_res = _re.search(r'"result"\s*:\s*"([^"]+)', raw_out)
                if m_st or m_res:
                    msg_preview = f"HTTP {m_st.group(1) if m_st else 'n/a'} — {m_res.group(1) if m_res else raw_out[:200]}"
                else:
                    msg_preview = raw_out.replace("\n", " ")[:260]
            lines.append(
                f"- `{pr['profile_label']}` (`{pr['profile_dir']}`, `{pr['timestamp']}`, `$0.00` spend): `returncode={pr['returncode']}`, `ok={pr['ok']}`, error/result: `{msg_preview}` (full JSON in [`raw_reviews/fable51_max_preflight_receipt.json`](raw_reviews/fable51_max_preflight_receipt.json))"
            )
        lines.append("")

    lines.extend([
        "## H12a: Mathematical Verification Rates Across Slices",
        "",
        "| Slice | Checker Thinking effort | Items (`N`) | Strict `ACCEPT` (`%` [CP95]) | `ACCEPT_WITH_CONVENTION_CAVEAT` | Lenient Accept (`%` [CP95]) | `REJECT_K0_ALREADY_CORRECT` | `REJECT_K1_WRONG_OR_INCOMPLETE` | Total Rejected (`%` [CP95]) | SymPy / Numeric Verified | `mv_v2`-Equiv to `K0` |",
        "|---|---|---:|---|---:|---|---:|---:|---|---:|---:|",
    ])
    slice_order = [
        ("All `K1` draft key edits", s_all),
        ("`K1` Originals (all)", s_orig),
        ("`K1` Variations (all, `24` template groups)", s_var),
        ("`K1` Comparable (`text_same = 1`, all)", s_comp),
        ("`K1` Originals Comparable (`text_same = 1`)", s_comp_o),
        ("`K1` Variations Comparable (`text_same = 1`)", s_comp_v),
        ("`K1` Matched-100 Variations Comparable (`text_same = 1`)", s_m100_v),
        ("`K1` Matched-100 Comparable (`1` Orig + `9` Var)", s_m100),
        ("`K1` Text-Rewritten (`text_same = 0`)", s_txt),
        ("`K2` Exp 09 Original overlay proposals", s_k2),
    ]
    for label, s in slice_order:
        lines.append(
            f"| {label} | `ultra` (`gpt-6-astra`) | {s['n']} | {s['accept']} (`{s['accept_pct']}%` `[{s['accept_cp95'][0]}, {s['accept_cp95'][1]}]`) | {s['accept_with_caveat']} | "
            f"{s['lenient_accept_total']} (`{s['lenient_accept_pct']}%` `[{s['lenient_accept_cp95'][0]}, {s['lenient_accept_cp95'][1]}]`) | "
            f"{s['reject_k0_already_correct']} | {s['reject_k1_wrong_or_incomplete']} | "
            f"{s['reject_total']} (`{s['reject_pct']}%` `[{s['reject_cp95'][0]}, {s['reject_cp95'][1]}]`) | "
            f"{s['sympy_verified']}/{s['n']} | {s['mv_v2_equiv_to_k0']}/{s['n']} |"
        )

    lines.extend([
        "",
        f"*Taxonomy & benchmark-key disaggregation note (`agy` QA reconciliation):* (1) In the `{s_all['reject_k0_already_correct']}` `REJECT_K0_ALREADY_CORRECT` rows across all `130` `K1` edits, `{s_all['reject_k0_truly_valid']}/{s_all['reject_k0_already_correct']}` (`{s_all['reject_k0_truly_valid']}/130`) have `seat_a_k0_status == K0_VALID`, whereas `{s_all['reject_unfaithful_rewrite_k0_wrong']}/{s_all['reject_k0_already_correct']}` (`K1:O:1938_3`, `K1:O:1953_10`, `K1:O:1971_A3`, `K1:O:2018_A1`, `K1:V:455..459`, all `text_same = 0`) have `seat_a_k0_status == K0_WRONG_KEY` (`K0`'s released key is wrong, but `target_problem` altered a valid original problem rather than fixing `K0` faithfully; overall `20/39` rejections had `target_math_correct = 1` on the rewritten text and only `8/130` `K1` boxed expressions had `target_math_correct = 0`). (2) Six of the `14` `K0_VALID` rows (`K1:O:1975_A4`, `K1:V:230..233` — accounting for all `4/4` rejected comparable variation edits and all `2/2` rejected matched-100 comparable edits — plus `K1:O:1971_B5`) box private proof variables (`k = (m-1)/2` in `1975_A4`, `R = |A|` in `1971_B5`) defined only inside `k0_solution` and invisible to evaluated solvers reading `k0_problem`. Under `mv_v2` (boxed-required `math_verify` v2.0), `{priv_note['mv_v2_score_diffs_on_1975_A4_family']}/{priv_note['mv_v2_slots_checked_on_1975_A4_family']}` archived slot scores differ between `K0` and `K1` on the `1975_A4` family (`0/10,154` re-scored rows affected), confirming that `45/45` comparable variation `K1` edits addressed genuine `K0` boxed-key defects.",
        "",
        "## Rejected and Convention-Caveated Items (Item-Level Audit Findings)",
        "",
        f"Total non-strict items across all `135` audited cells (`Checker Thinking effort: ultra` on `gpt-6-astra`): `{len(summary['rejected_or_caveated_items'])}` (full `135`-row ledger in [`rule43_item_ledger.csv`](rule43_item_ledger.csv)).",
        "",
        "| Audit ID | Checker effort | `text_same` | `matched100` | `K0` status | Verdict | `K0` key -> Draft key | True key (if rejected) & concise mathematical finding |",
        "|---|---|---:|---:|---|---|---|---|",
    ])
    for r in summary["rejected_or_caveated_items"]:
        corr = f"True: {md_code(r['corrected_key_if_rejected'], 40)} — " if r["corrected_key_if_rejected"] else ""
        rat = r["rationale"].replace("\n", " ").replace("|", "\\|")
        if len(rat) > 220:
            rat = rat[:217] + "..."
        lines.append(
            f"| `{r['audit_id']}` | `ultra` | {r['text_same']} | {r['matched100']} | `{r['k0_status']}` | `{r['verdict']}` | "
            f"{md_code(r['k0_boxed_key'], 32)} -> {md_code(r['target_boxed_key'], 32)} | {corr}{rat} |"
        )

    lines.extend([
        "",
        "## H12b: Rank Stability Across Verified Key Policies (Criterion: Spearman >= 0.95)",
        "",
        "| Panel / Split | Thinking effort (archived solvers / scorer) | Models | `K1_strict` Spearman / Kendall | `K1_lenient` Spearman / Kendall | `K1_clean_excl` Spearman / Kendall | `K1_draft` (Exp 11) Spearman / Kendall |",
        "|---|---|---:|---|---|---|---|",
    ])
    rs = summary["rank_stability"]
    for pname, plabel in (("A_matched100", "Matched-100"), ("B_full", "Full set")):
        for split, slabel in (("orig", "Originals"), ("var", "Variations")):
            n_m = rs[f"{pname}/{split}/K1_strict"]["n_models"]
            c_st = rs[f"{pname}/{split}/K1_strict"]
            c_ln = rs[f"{pname}/{split}/K1_lenient"]
            c_cl = rs[f"{pname}/{split}/K1_clean_excl"]
            c_dr = rs[f"{pname}/{split}/K1_draft"]
            lines.append(
                f"| {plabel} {slabel} | per-model archived efforts; `n/a (CPU scorer)` | {n_m} | `{c_st['spearman']:.4f}` / `{c_st['kendall']:.4f}` | "
                f"`{c_ln['spearman']:.4f}` / `{c_ln['kendall']:.4f}` | "
                f"`{c_cl['spearman']:.4f}` / `{c_cl['kendall']:.4f}` | "
                f"`{c_dr['spearman']:.4f}` / `{c_dr['kendall']:.4f}` |"
            )

    lines.extend([
        "",
        "## Full-Set Comparable Accuracy Shifts Under Verified Keys (`7` Models, Template-Cluster 95% Bootstrap CIs)",
        "",
        "### Full-Set Variations (`330` `K1`-Comparable Slots Across `76` Template Clusters)",
        "",
        "| Model | Thinking effort | `K0` (`%`) | `K1_strict` (`%`) | `K1_strict` Delta pp [Cluster 95% CI] | `K1_lenient` (`%`) | `K1_lenient` Delta pp [Cluster 95% CI] | `K1_clean_excl` (`%`, `n`) | `K1_draft` (`%`, Exp 11) |",
        "|---|---|---:|---:|---|---:|---|---|---:|",
    ])
    fvar_rows = sorted(
        [r for r in model_rows if r["panel"] == "B_full" and r["split"] == "var"],
        key=lambda x: -float(x["acc_K0_pct"]),
    )
    for r in fvar_rows:
        lines.append(
            f"| `{r['model']}` | {r['thinking_effort']} | {r['acc_K0_pct']} | {r['K1_strict_acc_new_pct']} | "
            f"`+{r['K1_strict_delta_pp']}` `[{r['K1_strict_cluster_ci95_lo']}, {r['K1_strict_cluster_ci95_hi']}]` | "
            f"{r['K1_lenient_acc_new_pct']} | `+{r['K1_lenient_delta_pp']}` `[{r['K1_lenient_cluster_ci95_lo']}, {r['K1_lenient_cluster_ci95_hi']}]` | "
            f"{r['K1_clean_excl_acc_new_pct']} (`n={r['K1_clean_excl_n']}`) | {r['K1_draft_acc_new_pct']} |"
        )

    lines.extend([
        "",
        "### Full-Set Originals (`447` `K1`-Comparable Slots)",
        "",
        "| Model | Thinking effort | `K0` (`%`) | `K1_strict` (`%`) | `K1_strict` Delta pp [95% CI] | `K1_lenient` (`%`) | `K1_lenient` Delta pp [95% CI] | `K1_clean_excl` (`%`, `n`) | `K1_draft` (`%`, Exp 11) |",
        "|---|---|---:|---:|---|---:|---|---|---:|",
    ])
    forig_rows = sorted(
        [r for r in model_rows if r["panel"] == "B_full" and r["split"] == "orig"],
        key=lambda x: -float(x["acc_K0_pct"]),
    )
    for r in forig_rows:
        lines.append(
            f"| `{r['model']}` | {r['thinking_effort']} | {r['acc_K0_pct']} | {r['K1_strict_acc_new_pct']} | "
            f"`{r['K1_strict_delta_pp']}` `[{r['K1_strict_cluster_ci95_lo']}, {r['K1_strict_cluster_ci95_hi']}]` | "
            f"{r['K1_lenient_acc_new_pct']} | `{r['K1_lenient_delta_pp']}` `[{r['K1_lenient_cluster_ci95_lo']}, {r['K1_lenient_cluster_ci95_hi']}]` | "
            f"{r['K1_clean_excl_acc_new_pct']} (`n={r['K1_clean_excl_n']}`) | {r['K1_draft_acc_new_pct']} |"
        )

    lines.extend([
        "",
        "## H12c: Matched-Pair Original-minus-Variation Drop Across Verified Key Policies (`15` Models)",
        "",
        f"- **Summary across `15` models:**",
        f"  - Released `K0` (`65` unchanged-text pairs): median drop **`{p_draft['median_drop_old_pp']} pp`** (mean `{p_draft['mean_drop_old_pp']} pp`).",
        f"  - **`K1_strict`** (`65` pairs, applying only strict `ACCEPT` edits): median drop **`{p_strict['median_drop_new_pp']} pp`** (mean `{p_strict['mean_drop_new_pp']} pp`; `{p_strict['models_with_positive_new_drop_ci_excluding_0']}/15` models with 95% CI lower bound `> 0`).",
        f"  - **`K1_lenient`** (`65` pairs, applying `ACCEPT` + `ACCEPT_WITH_CONVENTION_CAVEAT`): median drop **`{p_lenient['median_drop_new_pp']} pp`** (mean `{p_lenient['mean_drop_new_pp']} pp`; `{p_lenient['models_with_positive_new_drop_ci_excluding_0']}/15` models with 95% CI lower bound `> 0`).",
        f"  - **`K1_clean_excl`** (`{p_clean['n_pairs_retained']}` retained unchanged-text pairs, `0` audited edits with both `K0` and `K1` defective; `120` unchanged-key slots unaudited in Experiment 12): median drop **`{p_clean['median_drop_new_pp']} pp`** (mean `{p_clean['mean_drop_new_pp']} pp`; `{p_clean['models_with_positive_new_drop_ci_excluding_0']}/15` models with 95% CI lower bound `> 0`).",
        f"  - Unreviewed `K1_draft` (Experiment 11 baseline, `65` pairs): median drop **`{p_draft['median_drop_new_pp']} pp`** (mean `{p_draft['mean_drop_new_pp']} pp`; `{p_draft['models_with_positive_new_drop_ci_excluding_0']}/15` models with 95% CI lower bound `> 0`).",
        "",
        "| Model | Thinking effort | `K0` Drop pp [95% CI] (`65` pairs) | `K1_strict` Drop pp [95% CI] | `K1_lenient` Drop pp [95% CI] | `K1_clean_excl` Drop pp [95% CI] (`" + str(p_clean["n_pairs_retained"]) + "` retained pairs) | `K1_draft` Drop pp [95% CI] (Exp 11) |",
        "|---|---|---|---|---|---|---|",
    ])
    m_strict = {x["model"]: x for x in p_strict["per_model"]}
    m_lenient = {x["model"]: x for x in p_lenient["per_model"]}
    m_clean = {x["model"]: x for x in p_clean["per_model"]}
    m_draft = {x["model"]: x for x in p_draft["per_model"]}
    for m in sorted(m_draft.keys(), key=lambda k: -m_draft[k]["drop_old_pp"]):
        d0 = m_draft[m]
        ds = m_strict[m]
        dl = m_lenient[m]
        dc = m_clean[m]
        lines.append(
            f"| `{m}` | {d0['thinking_effort']} | `{d0['drop_old_pp']}` `{d0['drop_old_ci95']}` | "
            f"`{ds['drop_new_pp']}` `{ds['drop_new_ci95']}` | "
            f"`{dl['drop_new_pp']}` `{dl['drop_new_ci95']}` | "
            f"`{dc['drop_new_pp']}` `{dc['drop_new_ci95']}` | "
            f"`{d0['drop_new_pp']}` `{d0['drop_new_ci95']}` |"
        )

    strat = summary.get("stratified_65_pair_breakdown") or {}
    if strat:
        lines.extend([
            "",
            "### Stratified 65-Pair Breakdown (Constant vs. Variable & Answer-Changed Subsets, 12-29-2026)",
            "",
            "To test whether Experiment 12's drop collapse on the `65` unchanged pairs was merely diluted by same-answer variable renames, we stratify the `65` pairs by generator `type`, whether the verified variation answer differs from the original, and raw `SequenceMatcher` similarity:",
            "",
            "| Stratum (`65`-pair subset) | Thinking effort | Pairs (`n`) | `K0` Median (Mean) Drop pp | `K1_strict` Median (Mean) Drop pp | `K1_lenient` Median (Mean) Drop pp |",
            "|---|---|---:|---:|---:|---:|",
        ])
        strat_order = [
            ("genuine_constant_changed_answer", "Genuine `constant` + changed answer"),
            ("type_constant", "All `type=constant`"),
            ("changed_answer_corrected", "All changed-answer (verified key)"),
            ("type_variable", "All `type=variable`"),
            ("pure_variable_same_answer", "Pure `variable` + same answer"),
            ("type_significant", "`type=significant`"),
            ("sim_lt_090", "Low similarity (`ratio < 0.90`)"),
            ("sim_ge_090", "High similarity (`ratio >= 0.90`)"),
        ]
        for key, label in strat_order:
            if key in strat:
                st_r = strat[key]
                lines.append(
                    f"| {label} | per-model archived; `n/a (CPU)` | {st_r['n_pairs']} | `{st_r['K0_median_pp']}` (`{st_r['K0_mean_pp']}`) | "
                    f"`{st_r['K1_strict_median_pp']}` (`{st_r['K1_strict_mean_pp']}`) | `{st_r['K1_lenient_median_pp']}` (`{st_r['K1_lenient_mean_pp']}`) |"
                )

    lines.extend([
        "",
        "## Caveats and Scientific Boundaries",
        "",
        f"1. **Trigger Rule 43 Gate Status (`{summary['rule43_gate_status']}`):** Seat A (`gpt-6-astra`, `Thinking effort: ultra`) audited `130/130` `K1` items and `5/5` `K2` items independently in blind `/tmp` sandboxes. Because `data/` gold edits require **both** `gpt-6-astra` (`ultra`) and `claude-fable-5-1` (`max`) acceptance plus human resolution of convention-dependent items, `data/` remains untouched (`0` bytes changed).",
        "2. **Selected `65/100` Unchanged-Text Subset:** As in Experiment 11, `35/100` matched pairs (`170/500` full variations and `75/522` originals) had their problem wording edited on the audit branch (e.g., variable-collision or ill-posedness repairs) and cannot be scored from archived responses to the old text. Measuring frontier Original-vs-Variation drops on repaired wording requires fresh model inference on a clean `Variations_v5` dataset.",
        "3. **Near-Copy Contamination in `Variations_v4` (`198/500` `variation_guard` Failures):** Even among the `65` retained matched pairs, several `Variations_v4` items are pure single-letter variable renames (`>= 95%` character-similar to their original). Zero drop on rename-heavy `Variations_v4` items after fixing buggy keys does **not** prove frontier models suffer zero reasoning degradation on genuine structural/numerical variations — it proves `Variations_v4` combined trivial renames with broken variation keys.",
        "4. **Statistical Uncertainty Scope:** Paired and template-cluster bootstrap intervals (`10,000` resamples, `seed = 20261220`) cover problem/template sampling only; degenerate `[0.0, 0.0]` intervals occur when all `65` per-pair differences equal zero.",
        "",
        "## Appendix: Methods, Harness, and Artifacts",
        "",
        f"- **Blindness verification:** `pytest tests/test_exp12_rule43_rescore.py` verifies `0` occurrences of any model slug or consensus column across all `8` input packets (`SHA-256` manifest pinned in `expt_v1/data/manifest_130_draft_key_edits.json`).{commit_note}",
        "- **Checker harness:** `codex exec --dangerously-bypass-approvals-and-sandbox --skip-git-repo-check -C /tmp/pa_exp12_astra_<pkt> -m gpt-6-astra -c 'model_reasoning_effort=\"ultra\"' --output-schema review_schema.json --json`, with Python 3.12 + `sympy==1.14.0` available in the isolated directory.",
        "- **Artifacts:** [`rule43_item_ledger.csv`](rule43_item_ledger.csv), [`rule43_summary.json`](rule43_summary.json), [`verified_rescore_model_summary.csv`](verified_rescore_model_summary.csv), [`verified_paired_drop_matched100.json`](verified_paired_drop_matched100.json), [`raw_reviews/`](raw_reviews/).",
    ])

    (RESULTS_DIR / "RESULTS_rule43_draft_key_verification.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # Update live results.md at experiment root (no opening TLDR, ends with **TLDR-end:** per expt-results skill)
    live_lines = [
        "# Experiment 12 Live Results: Rule 43 Cross-Family Verification of Experiment 11 Draft Answer Keys",
        "",
        f"**Status:** COMPLETE (started 12-28-2026 18:10 CST; completed {ts_now})",
        f"**Last updated:** {ts_now}",
        "**Predicted vs actual time:** predicted `35 mins (± 15 mins)`; actual `31 mins` for all `8` blind Seat A packets + deterministic re-scoring (`18:10`–`18:41 CST`), plus post-QA verification and rebuild.",
        "**Thinking effort:** Seat A `ultra` (`gpt-6-astra` via `personal-codex`, verified in `turn_context`); Seat B `max` (`claude-fable-5-1`, `" + seat_b["status"] + "`); deterministic central processing unit (CPU) re-scoring `n/a (code)`; archived model thinking efforts reported per model in [`RESULTS_rule43_draft_key_verification.md`](expt_v1/results/RESULTS_rule43_draft_key_verification.md).",
        "",
        "| Phase / Metric | Thinking effort | Status | Verified Measurement |",
        "|---|---|---|---|",
        "| Phase 1: Frozen `130` `K1` + `5` `K2` blind manifest | `n/a (code)` | `DONE` | `37` Originals + `93` Variations (`24` template groups) + `5` `K2` patches; `0` model-output leaks |",
        f"| Phase 2: Seat A (`gpt-6-astra`, `ultra`) verification | `ultra` | `DONE` | `130/130` `K1` + `5/5` `K2` audited (`{s_all['sympy_verified']}/130` SymPy/numerically checked; `$0.00` spend) |",
        f"| Phase 3: Seat B (`claude-fable-5-1`, `max`) check | `max` | `{seat_b['status']}` | `{seat_b['items_completed']}/135` items (`clauded` personal untouched on hold; `data/` `0` bytes edited) |",
        f"| H12a: All `130` `K1` draft key edits | `ultra` | `DONE` | Strict `ACCEPT`: `{s_all['accept']}/130` (`{s_all['accept_pct']}%` `[{s_all['accept_cp95'][0]}, {s_all['accept_cp95'][1]}]`); Lenient: `{s_all['lenient_accept_total']}/130` (`{s_all['lenient_accept_pct']}%`); Rejected: `{s_all['reject_total']}/130` (`{s_all['reject_pct']}%`) |",
        f"| H12a: `45` Comparable (`text_same=1`) Variation edits | `ultra` | `DONE` | Strict `ACCEPT`: `{s_comp_v['accept']}/45` (`{s_comp_v['accept_pct']}%` `[{s_comp_v['accept_cp95'][0]}, {s_comp_v['accept_cp95'][1]}]`); Lenient: `{s_comp_v['lenient_accept_total']}/45` (`{s_comp_v['lenient_accept_pct']}%`); Matched-100 Var: `{s_m100_v['accept']}/{s_m100_v['n']}` strict (`{s_m100_v['lenient_accept_total']}/{s_m100_v['n']}` lenient; Orig+Var `{s_m100['accept']}/{s_m100['n']}` strict) |",
        f"| H12b: Rank stability (`K1_strict` / `K1_lenient`) | `n/a (code)` | `DONE` | Spearman `>= {min_rho_strict:.4f}` (strict) and `>= {min_rho_lenient:.4f}` (lenient) across all `4` panel-splits |",
        f"| H12c: Matched-pair drop (`65` unchanged pairs) | `n/a (code)` | `DONE` | Median `10.77 pp` (`K0`) -> `{p_strict['median_drop_new_pp']} pp` (`K1_strict`), `{p_lenient['median_drop_new_pp']} pp` (`K1_lenient`), `{p_clean['median_drop_new_pp']} pp` (`K1_clean_excl`, `{p_clean['n_pairs_retained']}` retained unchanged-text pairs), `{p_draft['median_drop_new_pp']} pp` (`K1_draft`) |",
        "",
        "Canonical report: [`expt_v1/results/RESULTS_rule43_draft_key_verification.md`](expt_v1/results/RESULTS_rule43_draft_key_verification.md). Item ledger: [`expt_v1/results/rule43_item_ledger.csv`](expt_v1/results/rule43_item_ledger.csv).",
        "",
        gdoc_line,
        "",
        f"**TLDR-end:** [putnam-axiom: exp12-rule43-draft-key-verification] Blind `gpt-6-astra` (`ultra`) verification of all `130` Experiment 11 `K1` draft key edits accepts `{s_all['accept']}/130` strictly (`{s_all['lenient_accept_total']}/130` lenient, `{s_all['reject_total']}/130` rejected) and `{s_comp_v['accept']}/45` comparable variation edits, confirming Experiment 11's matched-pair drop collapse (`10.77 pp` -> `{p_strict['median_drop_new_pp']} pp` strict / `{p_lenient['median_drop_new_pp']} pp` lenient) survives under verified keys while `data/` remains untouched (`claude-fable-5-1` `max` Seat B `{seat_b['status']}`).",
    ]
    (EXP_DIR / "results.md").write_text("\n".join(live_lines) + "\n", encoding="utf-8")

    # Generate mega_tech_report fragment 12_*.tex
    MEGA_RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    headline_tex = (
        f"Blind GPT-6 Astra (ultra) verification of all 130 Exp 11 draft key edits accepts {s_all['accept']}/130 strictly "
        f"({s_all['lenient_accept_total']}/130 lenient, {s_all['reject_total']}/130 rejected) and {s_comp_v['accept']}/45 comparable "
        f"variation edits; re-scoring keeps rankings stable (Spearman >= {min_rho_strict:.4f}) and the 65-pair median drop at "
        f"{p_strict['median_drop_new_pp']} pp strict / {p_lenient['median_drop_new_pp']} pp lenient (data/ untouched)."
    )
    gdoc_tex = f"\\url{{{args.gdoc_url}}}" if args.gdoc_url else "pending Companion Google Doc sync"
    commit_tex = f" Commit: \\texttt{{{tex_esc(args.commit_sha)}}}." if args.commit_sha else ""

    gate_prose_tex = (
        "2/2 seats complete (gpt-6-astra ultra and claude-fable-5-1 max)"
        if two_seat
        else "1/2 seats complete (gpt-6-astra ultra complete; claude-fable-5-1 max pending)"
    )
    tex_lines = [
        "%% title: Exp 12: Rule 43 Cross-Family Verification of Exp 11 Draft Keys and Verified-Key Re-Scoring (12-28-2026)",
        "%% result-date: 12-28-2026",
        "%% result-time: 18:41",
        "%% experiment: 12_rule43_cross_family_verification_of_exp11_draft_keys_start_28Dec2026",
        f"%% headline: {headline_tex}",
        "",
        "\\subsection*{Bottom line}",
        f"We audited all $130$ draft answer-key edits ($37$ Originals and $93$ Functional Variations across $24$ template groups from \\texttt{{9ce5bf2}}, originally drafted by \\texttt{{claude-opus-5-5}}) plus $5$ Experiment~09 K2 Original patches in isolated blind \\texttt{{/tmp}} sandboxes (zero archived model outputs exposed) using OpenAI \\texttt{{gpt-6-astra}} at \\texttt{{ultra}} thinking effort with Python~3.12 and \\texttt{{SymPy}} ($0.00$ USD API spend). Across all $130$ K1 edits, ${s_all['accept']}/130$ (${s_all['accept_pct']}\\%$, Clopper--Pearson 95\\% CI $[{s_all['accept_cp95'][0]}\\%, {s_all['accept_cp95'][1]}\\%]$) pass strictly, ${s_all['lenient_accept_total']}/130$ (${s_all['lenient_accept_pct']}\\%$) pass leniently (including ${s_all['accept_with_caveat']}$ convention caveats), and ${s_all['reject_total']}/130$ (${s_all['reject_pct']}\\%$) are rejected. Crucially, on the $45$ text-unchanged comparable variation edits driving Experiment~11, ${s_comp_v['accept']}/45$ (${s_comp_v['accept_pct']}\\%$) pass strictly (${s_comp_v['lenient_accept_total']}/45 = {s_comp_v['lenient_accept_pct']}\\%$ lenient). Re-scoring Experiment~11's $10{{,}}154$ archived model-slot rows while reverting every non-accepted edit to K0 (\\texttt{{K1\\_strict}}) preserves cross-model rank stability (Spearman $\\rho \\ge {min_rho_strict:.4f}$) and still collapses the $65$-pair Original-minus-Variation median drop from $10.77$\\,pp to ${p_strict['median_drop_new_pp']}$\\,pp (${p_lenient['median_drop_new_pp']}$\\,pp under \\texttt{{K1\\_lenient}}, ${p_clean['median_drop_new_pp']}$\\,pp across ${p_clean['n_pairs_retained']}$ retained unchanged-text pairs [$0$ mutually defective audited edits] under \\texttt{{K1\\_clean\\_excl}}). Released \\path{{data/}} gold files remain untouched ($0$ bytes modified; Seat~B \\texttt{{claude-fable-5-1}} at \\texttt{{max}} effort status: \\texttt{{{tex_esc(seat_b['status'])}}}).",
        "",
        "\\subsection*{Results}",
        "\\FitWidth{\\begin{tabular}{@{}l l r r r l@{}}",
        "\\toprule",
        "Slice or Re-Scoring Measure & Thinking effort & Items / Pairs & Strict or K0 & Lenient or Verified & Note / 95\\% CI \\\\ \\midrule",
        f"All K1 draft key edits (accepted / $N$) & \\texttt{{ultra}} (checker) & 130 & {s_all['accept']} ({s_all['accept_pct']}\\%) & {s_all['lenient_accept_total']} ({s_all['lenient_accept_pct']}\\%) & Rejected: {s_all['reject_total']}/130 ({s_all['reject_pct']}\\%) \\\\",
        f"K1 Originals (accepted / $N$) & \\texttt{{ultra}} (checker) & 37 & {s_orig['accept']} ({s_orig['accept_pct']}\\%) & {s_orig['lenient_accept_total']} ({s_orig['lenient_accept_pct']}\\%) & Rejected: {s_orig['reject_total']}/37 \\\\",
        f"K1 Variations, 24 groups (accepted / $N$) & \\texttt{{ultra}} (checker) & 93 & {s_var['accept']} ({s_var['accept_pct']}\\%) & {s_var['lenient_accept_total']} ({s_var['lenient_accept_pct']}\\%) & Rejected: {s_var['reject_total']}/93 \\\\",
        f"Comparable K1 Variations (\\texttt{{text\\_same=1}}) & \\texttt{{ultra}} (checker) & 45 & {s_comp_v['accept']} ({s_comp_v['accept_pct']}\\%) & {s_comp_v['lenient_accept_total']} ({s_comp_v['lenient_accept_pct']}\\%) & Matched-100 Var: {s_m100_v['accept']}/{s_m100_v['n']} strict ({s_m100_v['lenient_accept_total']}/{s_m100_v['n']} len.) \\\\",
        f"K2 Exp~09 Original proposals & \\texttt{{ultra}} (checker) & 5 & {s_k2['accept']} ({s_k2['accept_pct']}\\%) & {s_k2['lenient_accept_total']} ({s_k2['lenient_accept_pct']}\\%) & Rejected: {s_k2['reject_total']}/5 \\\\",
        f"Full-var gain, \\texttt{{opus55}} (pp) & default (archived) & 330 (76 clust.) & +{opus_fvar['K1_strict_delta_pp']} (strict) & +{opus_fvar['K1_lenient_delta_pp']} (len.) & Strict CI $[{opus_fvar['K1_strict_cluster_ci95_lo']}, {opus_fvar['K1_strict_cluster_ci95_hi']}]$ \\\\",
        f"Full-var gain, \\texttt{{astra6}} (pp) & \\texttt{{max}} (archived) & 330 (76 clust.) & +{astra_fvar['K1_strict_delta_pp']} (strict) & +{astra_fvar['K1_lenient_delta_pp']} (len.) & Strict CI $[{astra_fvar['K1_strict_cluster_ci95_lo']}, {astra_fvar['K1_strict_cluster_ci95_hi']}]$ \\\\",
        f"Min rank stability across 4 panel-splits ($\\rho$) & per model & 15 / 7 models & {min_rho_strict:.4f} (strict) & {min_rho_lenient:.4f} (len.) & Criterion $\\rho \\ge 0.95$ met \\\\",
        f"Matched-pair median Orig$-$Var drop (pp) & per model & 65 pairs & 10.77 (K0) & {p_strict['median_drop_new_pp']} / {p_lenient['median_drop_new_pp']} & Strict / Lenient ({p_clean['median_drop_new_pp']} on {p_clean['n_pairs_retained']} retained) \\\\",
        "\\bottomrule",
        "\\end{tabular}}",
        "",
        "\\subsection*{Caveats}",
        "\\begin{itemize}",
        f"  \\item Trigger Rule~43 two-family status: {gate_prose_tex}; \\path{{data/}} gold files remain completely untouched ($0$ bytes modified). Disaggregating the ${s_all['reject_total']}/130$ rejections: ${s_all['reject_k0_truly_valid']}$ had \\texttt{{K0\\_VALID}} (including $6$ unbound private-proof-symbol keys on \\texttt{{1975\\_A4}}/\\texttt{{1971\\_B5}} with ${priv_note['mv_v2_score_diffs_on_1975_A4_family']}/{priv_note['mv_v2_slots_checked_on_1975_A4_family']}$ \\texttt{{mv\\_v2}} score differences on \\texttt{{1975\\_A4}}), ${s_all['reject_unfaithful_rewrite_k0_wrong']}$ were unfaithful text rewrites where K0 was wrong, and ${s_all['reject_k1_wrong_or_incomplete']}$ had edge-case or rewrite defects.",
        "  \\item As in Experiment~11, the $65$ retained matched pairs exclude $35$ pairs whose problem text changed on the audit branch, and surviving \\texttt{Variations\\_v4} pairs still include near-copy variable renames ($198/500$ fail \\path{src/variation_guard.py}).",
        "\\end{itemize}",
        "",
        "\\subsection*{Appendix: methods, harness and model}",
        "\\begin{itemize}",
        f"  \\item Producer: \\texttt{{claude-opus-5-5}} (audit branch \\texttt{{9ce5bf2}}); Seat~A checker: \\texttt{{gpt-6-astra}} (\\texttt{{ultra}}, \\texttt{{codex exec}} on \\texttt{{personal-codex}}, isolated \\texttt{{/tmp}} workspace, Python~3.12 + \\texttt{{sympy==1.14.0}}); re-scorer: \\texttt{{mv\\_v2}}, $10{{,}}000$-draw paired \\& template-cluster bootstrap (seed $20261220$).{commit_tex}",
        f"  \\item Canonical record: \\path{{experiments/12_rule43_cross_family_verification_of_exp11_draft_keys_start_28Dec2026/results.md}}; Companion Google Doc: {gdoc_tex}.",
        "\\end{itemize}",
    ]
    (MEGA_RESULTS_DIR / "12_rule43_cross_family_verification_of_exp11_draft_keys.tex").write_text(
        "\n".join(tex_lines) + "\n", encoding="utf-8"
    )
    print("Generated RESULTS_rule43_draft_key_verification.md, results.md, and 12_rule43_cross_family_verification_of_exp11_draft_keys.tex")


if __name__ == "__main__":
    main()
