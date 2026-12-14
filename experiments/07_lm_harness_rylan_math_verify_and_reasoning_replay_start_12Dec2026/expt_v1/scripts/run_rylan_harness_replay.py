"""Experiment 07: Pure-CPU replay of Rylan Schaeffer & Brando Miranda's lm-evaluation-harness fixes.

Measures on the canonical released Putnam-AXIOM datasets (main branch, no unmerged gold-key edits):
1. Gold self-check on Putnam_AXIOM_Original_v3.json (N=522) and Putnam-AXIOM_Variations_v4/test.json (N=500):
   pre-fix unboxed math_verify (#3210 bug) vs post-fix boxed math_verify (#3210/#3259) vs exact_match v1/v2.
2. 256-token truncation & unboxed bare-number false-positive audit across 15 models x 200 matched slots (3,000 slots).
3. Full 15-model archived replay (3,000 slots) comparing:
   - em_v1_minerva (historical pre-fix exact_match)
   - em_v2_upstream (v2.0 exact_match with #4034, #4037, #4039, <think>, \fbox)
   - mv_v2_boxed (Rylan & Brando boxed-required math_verify per #3210, #3259, db75c5f2)
   - mv_unboxed_ablation (unguarded math_verify with require_boxed=False)
   with 10,000-draw paired bootstrap 95% CIs and Spearman/Kendall/Pearson rank correlations.
"""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import importlib.metadata
import importlib.util
import json
import os
import platform
import sys
import tempfile
from pathlib import Path
from typing import Any

import numpy as np
from scipy.stats import binomtest, kendalltau, pearsonr, spearmanr

REPO_ROOT = Path(__file__).resolve().parents[4]
EXPT_ROOT = Path(__file__).resolve().parents[2]
RESULTS_DIR = Path(__file__).resolve().parents[1] / "results"

FRONTIER = REPO_ROOT / "experiments/02_frontier_models_original_vs_variations_nov2026"
EXTENDED = REPO_ROOT / "experiments/03_stair_open_and_gemini4_models_original_vs_variations_start_24Nov2026/expt_v1"
ORIG_PATH = REPO_ROOT / "data/Putnam_AXIOM_Original_v3.json"
VAR_DIR = REPO_ROOT / "data/Putnam-AXIOM_Variations_v4"
UTILS_PATH = REPO_ROOT / "src/lm_evaluation_harness/tasks/putnam_axiom/utils.py"
GUARD_PATH = REPO_ROOT / "src/variation_guard.py"

BOOTSTRAP_DRAWS = 10_000
BOOTSTRAP_SEED = 20261214


def _load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def _sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _read_jsonl_gz(path: Path) -> list[dict[str, Any]]:
    with gzip.open(path, "rt", encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def _iter_models():
    meta = json.loads((FRONTIER / "data/models.json").read_text(encoding="utf-8"))
    for row in meta:
        yield row["id"], FRONTIER, row["harness"]
    for name in [
        "gemini4_neon_xhigh",
        "gemini4_argon_high",
        "gemini4_carbon_high",
        "glm53",
        "kimik3",
        "deepseekv41flash",
    ]:
        yield name, EXTENDED, "agy 1.5.15" if name.startswith("gemini") else "STAIR chat"


def _load_model_logs(name: str, base: Path):
    raw = _read_jsonl_gz(base / f"data/raw_outputs/{name}.jsonl.gz")
    sub = "data/scored" if base == FRONTIER else "results"
    scored = json.loads(gzip.decompress((base / f"{sub}/scored_{name}.json.gz").read_bytes()))
    historic = {r["key"]: int(r["strict"]) for r in scored["rows"]}
    logs: dict[str, dict[str, Any]] = {}
    for record in raw:
        key = record["key"]
        if key in logs and logs[key]["ok"]:
            assert not record["ok"], f"duplicate successful record for {name} {key}"
            continue
        logs[key] = record
    assert set(logs) == set(historic)
    return logs, historic, len(raw)


def _format_thinking_effort(name: str, raw_effort: Any) -> str:
    if raw_effort is None:
        return "n/a (non-reasoning)" if name in ("qwen2math7b", "gpt4o") else "default (unset)"
    s = str(raw_effort).strip()
    if not s or s.lower() == "none":
        return "n/a (non-reasoning)" if name in ("qwen2math7b", "gpt4o") else "default (unset)"
    return s


def _bootstrap_ci_diff(orig_arr: np.ndarray, var_arr: np.ndarray, boot_idx: np.ndarray) -> tuple[float, float, float]:
    diff = orig_arr - var_arr
    obs = float(np.mean(diff)) * 100.0
    boot = np.mean(diff[boot_idx], axis=1) * 100.0
    lo, hi = np.percentile(boot, [2.5, 97.5])
    return obs, float(lo), float(hi)


def _mcnemar_exact_p(orig_arr: np.ndarray, var_arr: np.ndarray) -> float:
    b = int(np.sum((orig_arr == 1) & (var_arr == 0)))
    c = int(np.sum((orig_arr == 0) & (var_arr == 1)))
    if b + c == 0:
        return 1.0
    return float(binomtest(b, b + c, 0.5, alternative="two-sided").pvalue)


def run_gold_self_check(utils_mod) -> dict[str, Any]:
    from math_verify import parse as mv_parse, verify as mv_verify

    orig_rows = json.loads(ORIG_PATH.read_text(encoding="utf-8"))
    var_rows = json.loads((VAR_DIR / "test.json").read_text(encoding="utf-8"))

    out: dict[str, Any] = {}
    for split_name, rows in [
        ("original_v3_522", orig_rows),
        ("variations_v4_500", var_rows),
    ]:
        n = len(rows)
        pre_unboxed_mv_ok = 0
        post_boxed_mv_ok = 0
        em_v1_ok = 0
        em_v2_ok = 0
        unboxed_parse_empty = 0

        for r in rows:
            sol = r["solution"]
            boxed = utils_mod.last_boxed_only_string(sol)
            raw_inner = utils_mod.remove_boxed(boxed) if boxed else ""

            # Pre-fix #3210 bug: stripping \boxed{...} before math_verify.parse
            try:
                pg_unboxed = mv_parse(raw_inner)
                if not pg_unboxed:
                    unboxed_parse_empty += 1
                else:
                    if mv_verify(pg_unboxed, pg_unboxed):
                        pre_unboxed_mv_ok += 1
            except Exception:
                unboxed_parse_empty += 1

            # Post-fix #3210 / #3259: preserving \boxed{...}
            post_boxed_mv_ok += utils_mod.score_math_verify(sol, sol, require_boxed=True)

            # EM v1 (Minerva) vs EM v2 (upstream #4034/#4037/#4039)
            norm_v1 = utils_mod.normalize_final_answer_minerva(raw_inner)
            norm_v2 = utils_mod.normalize_final_answer(raw_inner)
            em_v1_ok += int(utils_mod.is_equiv_minerva(norm_v1, norm_v1))
            em_v2_ok += int(utils_mod.is_equiv(norm_v2, norm_v2))

        out[split_name] = {
            "n": n,
            "pre_fix_unboxed_math_verify": pre_unboxed_mv_ok,
            "pre_fix_unboxed_math_verify_pct": round(100.0 * pre_unboxed_mv_ok / n, 2),
            "pre_fix_unboxed_parse_empty": unboxed_parse_empty,
            "post_fix_boxed_math_verify": post_boxed_mv_ok,
            "post_fix_boxed_math_verify_pct": round(100.0 * post_boxed_mv_ok / n, 2),
            "exact_match_v1_minerva": em_v1_ok,
            "exact_match_v1_minerva_pct": round(100.0 * em_v1_ok / n, 2),
            "exact_match_v2_upstream": em_v2_ok,
            "exact_match_v2_upstream_pct": round(100.0 * em_v2_ok / n, 2),
        }
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--historical-replay",
        action="store_true",
        help="Log explicit variation_guard override for archived v4 replay.",
    )
    parser.add_argument("--output", type=Path, default=RESULTS_DIR)
    args = parser.parse_args()
    out_dir = args.output
    out_dir.mkdir(parents=True, exist_ok=True)

    utils_mod = _load_module(UTILS_PATH, "putnam_axiom_utils_v2")
    guard_mod = _load_module(GUARD_PATH, "variation_guard")

    # 1. Explicit logged variation_guard check on archived v4 set (validate into temp file first so refused runs never delete prior receipt)
    receipt_path = out_dir / "guard.txt"
    with tempfile.TemporaryDirectory() as tmp_guard:
        tmp_receipt = Path(tmp_guard) / "guard.txt"
        os.environ["VARIATION_GUARD_LOG"] = str(tmp_receipt)
        bad_rows = guard_mod.require_clean(
            VAR_DIR / "test.json",
            VAR_DIR / "original.json",
            override=args.historical_replay,
        )
        if tmp_receipt.exists():
            receipt_path.write_text(
                tmp_receipt.read_text(encoding="utf-8").replace(str(REPO_ROOT) + "/", ""),
                encoding="utf-8",
            )

    # 2. Gold self-check
    print("Running gold self-check on 522 originals + 500 v4 variations...", flush=True)
    gold_check = run_gold_self_check(utils_mod)
    (out_dir / "gold_self_check.json").write_text(
        json.dumps(gold_check, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print("Gold self-check:", json.dumps(gold_check), flush=True)

    # 3. Load canonical matched-100 tasks (same 200 keys as Experiment 05)
    tasks = {t["key"]: t for t in _read_jsonl_gz(FRONTIER / "data/tasks.jsonl.gz")}
    var_rows = json.loads((VAR_DIR / "test.json").read_text(encoding="utf-8"))
    matched_orig_keys = [k for k, t in tasks.items() if t["set"] == "orig" and t["matched100"]]
    assert len(matched_orig_keys) == 100
    assert matched_orig_keys == [f"O:{r['year']}_{r['id']}" for r in var_rows[::5]]
    matched_var_keys = [f"V:{i * 5:03d}" for i in range(100)]
    assert len(matched_var_keys) == 100
    selected_keys = set(matched_orig_keys) | set(matched_var_keys)

    # Precompute gold normalized answers for all 200 matched tasks
    gold_v1 = {}
    gold_v2 = {}
    gold_sol = {}
    for k in selected_keys:
        sol = tasks[k]["solution"]
        gold_sol[k] = sol
        boxed = utils_mod.last_boxed_only_string(sol)
        raw_inner = utils_mod.remove_boxed(boxed) if boxed else ""
        gold_v1[k] = utils_mod.normalize_final_answer_minerva(raw_inner)
        gold_v2[k] = utils_mod.normalize_final_answer(raw_inner)

    # 4. Replay all 15 models across 3,000 matched slots using common random bootstrap draws
    boot_idx = np.random.default_rng(BOOTSTRAP_SEED).integers(0, 100, size=(BOOTSTRAP_DRAWS, 100))
    panel_rows = []
    audit_totals = {
        "total_slots": 0,
        "eligible_slots": 0,
        "exceeds_256_whitespace_words": 0,
        "exceeds_1024_chars": 0,
        "contains_think_tag": 0,
        "contains_fbox": 0,
        "unboxed_eligible_slots": 0,
        "unboxed_mv_false_positives_unguarded": 0,
        "unboxed_mv_false_positives_guarded": 0,
        "em_v1_archived_disagreements": 0,
        "per_model_audit": [],
    }

    for slug, base, harness in _iter_models():
        logs, historic, raw_call_count = _load_model_logs(slug, base)
        assert selected_keys.issubset(set(logs)), f"Missing matched keys for {slug}"

        models_seen = {(r["model"], r.get("effort")) for r in logs.values()}
        assert len(models_seen) == 1
        model_id, raw_effort = models_seen.pop()
        thinking_effort = _format_thinking_effort(slug, raw_effort)

        scores_by_key = {}
        m_audit = {
            "slug": slug,
            "model": model_id,
            "thinking_effort": thinking_effort,
            "slots": 200,
            "eligible": 0,
            "exceeds_256_words": 0,
            "exceeds_1024_chars": 0,
            "contains_think_tag": 0,
            "contains_fbox": 0,
            "unboxed_eligible": 0,
            "unboxed_mv_fp_unguarded": 0,
            "unboxed_mv_fp_guarded": 0,
            "em_v1_archived_disagreements": 0,
        }

        for k in sorted(selected_keys):
            row = logs[k]
            eligible = bool(row["ok"] and not row.get("tool_violation") and (row.get("output") or "").strip())
            text = row.get("output") or ""
            idx = text.find("Problem:")
            if idx >= 0 and "\\boxed" in text[:idx]:
                text = text[:idx]

            audit_totals["total_slots"] += 1
            if eligible:
                audit_totals["eligible_slots"] += 1
                m_audit["eligible"] += 1
                if len(text.split()) > 256:
                    audit_totals["exceeds_256_whitespace_words"] += 1
                    m_audit["exceeds_256_words"] += 1
                if len(text) > 1024:
                    audit_totals["exceeds_1024_chars"] += 1
                    m_audit["exceeds_1024_chars"] += 1
                if "<think>" in text or "</think>" in text:
                    audit_totals["contains_think_tag"] += 1
                    m_audit["contains_think_tag"] += 1
                if "\\fbox{" in text:
                    audit_totals["contains_fbox"] += 1
                    m_audit["contains_fbox"] += 1

            if not eligible:
                em1 = em2 = mv_box = mv_unbox = 0
            else:
                # Historical EM v1 (Minerva)
                try:
                    ans1 = utils_mod.normalize_final_answer_minerva(
                        utils_mod.remove_boxed(utils_mod.last_boxed_only_string(text))
                    )
                except Exception:
                    ans1 = utils_mod.normalize_final_answer_minerva(
                        utils_mod.get_unnormalized_answer(text)
                    )
                em1 = int(utils_mod.is_equiv_minerva(ans1, gold_v1[k]))

                # Updated EM v2 (upstream #4034/#4037/#4039 + <think> + \fbox)
                cleaned = utils_mod.strip_thinking_trace(text)
                try:
                    ans2 = utils_mod.ground_truth_boxed_answer(cleaned)
                except Exception:
                    ans2 = utils_mod.get_generated_answer(cleaned)
                em2 = int(utils_mod.is_equiv(ans2, gold_v2[k]))

                # Rylan & Brando math_verify (boxed-required vs unboxed ablation)
                mv_box = utils_mod.score_math_verify(text, gold_sol[k], require_boxed=True)
                mv_unbox = utils_mod.score_math_verify(text, gold_sol[k], require_boxed=False)

                # Check if response was unboxed (no \boxed/\fbox and no explicit Final Answer template)
                has_box_or_template = (
                    utils_mod.last_boxed_only_string(cleaned) is not None
                    or utils_mod.get_unnormalized_answer(cleaned) != "[invalidanswer]"
                )
                if not has_box_or_template:
                    audit_totals["unboxed_eligible_slots"] += 1
                    m_audit["unboxed_eligible"] += 1
                    if mv_unbox == 1:
                        audit_totals["unboxed_mv_false_positives_unguarded"] += 1
                        m_audit["unboxed_mv_fp_unguarded"] += 1
                    if mv_box == 1:
                        audit_totals["unboxed_mv_false_positives_guarded"] += 1
                        m_audit["unboxed_mv_fp_guarded"] += 1

            if em1 != historic[k]:
                audit_totals["em_v1_archived_disagreements"] += 1
                m_audit["em_v1_archived_disagreements"] += 1

            scores_by_key[k] = (em1, em2, mv_box, mv_unbox)

        audit_totals["per_model_audit"].append(m_audit)

        # Compute paired Orig vs Var metrics for all 4 graders
        row_out: dict[str, Any] = {
            "slug": slug,
            "model": model_id,
            "harness": harness,
            "thinking_effort": thinking_effort,
            "n_orig": 100,
            "n_var": 100,
            "eligible_slots": m_audit["eligible"],
            "em_v1_archived_disagreements": m_audit["em_v1_archived_disagreements"],
        }
        for idx_g, gname in enumerate(["em_v1", "em_v2", "mv_v2", "mv_unboxed"]):
            o_arr = np.array([scores_by_key[k][idx_g] for k in matched_orig_keys], dtype=int)
            v_arr = np.array([scores_by_key[k][idx_g] for k in matched_var_keys], dtype=int)
            drop, ci_lo, ci_hi = _bootstrap_ci_diff(o_arr, v_arr, boot_idx)
            pval = _mcnemar_exact_p(o_arr, v_arr)
            row_out[f"{gname}_orig_pct"] = round(float(np.mean(o_arr)) * 100.0, 2)
            row_out[f"{gname}_var_pct"] = round(float(np.mean(v_arr)) * 100.0, 2)
            row_out[f"{gname}_drop_pp"] = round(drop, 2)
            row_out[f"{gname}_drop_ci95_lo"] = round(ci_lo, 2)
            row_out[f"{gname}_drop_ci95_hi"] = round(ci_hi, 2)
            row_out[f"{gname}_mcnemar_p"] = round(pval, 6)

        row_out["delta_mv_v2_minus_em_v1_orig_pp"] = round(row_out["mv_v2_orig_pct"] - row_out["em_v1_orig_pct"], 2)
        row_out["delta_mv_v2_minus_em_v1_var_pp"] = round(row_out["mv_v2_var_pct"] - row_out["em_v1_var_pct"], 2)
        row_out["delta_em_v2_minus_em_v1_orig_pp"] = round(row_out["em_v2_orig_pct"] - row_out["em_v1_orig_pct"], 2)
        row_out["delta_em_v2_minus_em_v1_var_pp"] = round(row_out["em_v2_var_pct"] - row_out["em_v1_var_pct"], 2)
        panel_rows.append(row_out)
        print(
            f"{slug:20s} | effort={thinking_effort:18s} | EMv1={row_out['em_v1_orig_pct']:5.1f}/{row_out['em_v1_var_pct']:5.1f} "
            f"| EMv2={row_out['em_v2_orig_pct']:5.1f}/{row_out['em_v2_var_pct']:5.1f} "
            f"| MVv2={row_out['mv_v2_orig_pct']:5.1f}/{row_out['mv_v2_var_pct']:5.1f} "
            f"| dis={m_audit['em_v1_archived_disagreements']}",
            flush=True,
        )

    # Sort panel by mv_v2_orig_pct descending
    panel_rows.sort(key=lambda r: (-r["mv_v2_orig_pct"], -r["em_v1_orig_pct"], r["slug"]))

    # Write model_panel_replay.csv
    csv_path = out_dir / "model_panel_replay.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(panel_rows[0].keys()), lineterminator="\n")
        writer.writeheader()
        writer.writerows(panel_rows)

    # Compute cross-model rank stability (Perlitz et al., arXiv:2404.02112)
    rank_stability = {}
    for pair_label, g_a, g_b in [
        ("em_v1_vs_em_v2", "em_v1", "em_v2"),
        ("em_v1_vs_mv_v2", "em_v1", "mv_v2"),
        ("em_v2_vs_mv_v2", "em_v2", "mv_v2"),
        ("mv_v2_vs_mv_unboxed", "mv_v2", "mv_unboxed"),
    ]:
        rank_stability[pair_label] = {}
        for metric_suffix in ["orig_pct", "var_pct", "drop_pp"]:
            x = np.array([r[f"{g_a}_{metric_suffix}"] for r in panel_rows], dtype=float)
            y = np.array([r[f"{g_b}_{metric_suffix}"] for r in panel_rows], dtype=float)
            sp_r, sp_p = spearmanr(x, y)
            kt_r, kt_p = kendalltau(x, y)
            pe_r, pe_p = pearsonr(x, y)
            rank_stability[pair_label][metric_suffix] = {
                "spearman_rho": round(float(sp_r), 4),
                "spearman_p": float(f"{sp_p:.3e}"),
                "kendall_tau": round(float(kt_r), 4),
                "kendall_p": float(f"{kt_p:.3e}"),
                "pearson_r": round(float(pe_r), 4),
                "pearson_p": float(f"{pe_p:.3e}"),
                "mean_abs_shift_pp": round(float(np.mean(np.abs(y - x))), 2),
                "mean_signed_shift_pp": round(float(np.mean(y - x)), 2),
                "max_abs_shift_pp": round(float(np.max(np.abs(y - x))), 2),
            }

    # Save audit & summary JSONs
    (out_dir / "reasoning_truncation_and_fp_audit.json").write_text(
        json.dumps(audit_totals, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )

    summary = {
        "python_version": platform.python_version(),
        "packages": {
            pkg: importlib.metadata.version(pkg)
            for pkg in ["math-verify", "sympy", "antlr4-python3-runtime", "numpy", "scipy"]
        },
        "inputs_sha256": {
            "data/Putnam_AXIOM_Original_v3.json": _sha256_file(ORIG_PATH),
            "data/Putnam-AXIOM_Variations_v4/test.json": _sha256_file(VAR_DIR / "test.json"),
            "src/lm_evaluation_harness/tasks/putnam_axiom/utils.py": _sha256_file(UTILS_PATH),
        },
        "variation_guard_flagged_rows": len(bad_rows),
        "bootstrap_draws": BOOTSTRAP_DRAWS,
        "bootstrap_seed": BOOTSTRAP_SEED,
        "n_models": len(panel_rows),
        "n_slots_per_model": 200,
        "total_slots": audit_totals["total_slots"],
        "gold_self_check": gold_check,
        "rank_stability": rank_stability,
        "panel": panel_rows,
    }
    (out_dir / "model_panel_summary.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print("DONE. Wrote all Experiment 07 JSON and CSV artifacts to", out_dir, flush=True)


if __name__ == "__main__":
    main()
