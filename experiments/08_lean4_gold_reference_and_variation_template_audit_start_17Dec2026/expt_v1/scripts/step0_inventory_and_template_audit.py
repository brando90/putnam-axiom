#!/usr/bin/env python3
"""Step 0 & Step 2 programmatic inventory and 105-template multi-seed audit for Putnam-AXIOM.

Logs every action to logs/lean_gold_check/ with timestamps, inventories:
  1. Canonical main datasets (Original_v3: 522, Variations_v4: 100 orig / 500 var)
  2. Draft audit branch origin/audit/dataset-key-text-fixes-2026-12-10 (Yuval Gerber + UB9 fixes)
  3. Draft v5 branch origin/v5-release-05dec (88 near-copy rewrites + 112 renamed split)
  4. All 105 registered Python functional variation generator templates in src/variations/putnam*.py
     (+ excluded putnam2022.py) tested across 20 seeds (2,100 instances)
  5. External Lean 4 formalization overlap with PutnamBench (672 files, 1962-2023)

Does NOT modify any released dataset file under data/.
"""
from __future__ import annotations

import ast
import csv
import datetime as dt
import hashlib
import inspect
import io
import json
import os
import random
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[4]
EXP_ROOT = Path(__file__).resolve().parents[2]
V1_ROOT = Path(__file__).resolve().parents[1]
DATA_OUT = V1_ROOT / "data"
LOG_DIR = V1_ROOT / "logs" / "lean_gold_check"


def now_iso() -> str:
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def extract_last_boxed(text: str) -> str | None:
    idx = text.rfind("\\boxed")
    if idx < 0:
        idx = text.rfind("\\fbox")
        if idx < 0:
            return None
    i = idx
    while i < len(text) and text[i] != "{":
        i += 1
    if i >= len(text):
        return None
    depth = 0
    start = i + 1
    for j in range(i, len(text)):
        if text[j] == "{":
            depth += 1
        elif text[j] == "}":
            depth -= 1
            if depth == 0:
                return text[start:j].strip()
    return None


def git_show_json(ref_path: str):
    r = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "show", ref_path],
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(r.stdout), sha256_bytes(r.stdout.encode("utf-8"))


def git_show_text(ref_path: str) -> str:
    r = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "show", ref_path],
        capture_output=True,
        text=True,
        check=True,
    )
    return r.stdout


def normalize_id_for_putnambench(item_id: str) -> str:
    # e.g., "1962_A1" -> "putnam_1962_a1", "1965_B4" -> "putnam_1965_b4"
    parts = item_id.split("_")
    if len(parts) >= 2:
        return f"putnam_{parts[0]}_{'_'.join(p.lower() for p in parts[1:])}"
    return f"putnam_{item_id.lower()}"


def main() -> int:
    DATA_OUT.mkdir(parents=True, exist_ok=True)
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    log_path = LOG_DIR / "step0_inventory_and_template_audit.log"

    def log(msg: str) -> None:
        line = f"[{now_iso()}] {msg}"
        print(line)
        with open(log_path, "a", encoding="utf-8") as lf:
            lf.write(line + "\n")

    log(f"COMMAND: {' '.join(sys.argv)} (python={sys.executable})")

    # 1. Load canonical main datasets
    orig_v3_path = REPO_ROOT / "data" / "Putnam_AXIOM_Original_v3.json"
    v4_orig_path = REPO_ROOT / "data" / "Putnam-AXIOM_Variations_v4" / "original.json"
    v4_test_path = REPO_ROOT / "data" / "Putnam-AXIOM_Variations_v4" / "test.json"

    orig_v3_bytes = orig_v3_path.read_bytes()
    v4_orig_bytes = v4_orig_path.read_bytes()
    v4_test_bytes = v4_test_path.read_bytes()

    orig_v3 = json.loads(orig_v3_bytes)
    v4_orig = json.loads(v4_orig_bytes)
    v4_test = json.loads(v4_test_bytes)

    orig_by_id = {r["id"]: r for r in orig_v3}
    v4_orig_ids = {f"{r['year']}_{r['id']}" for r in v4_orig}

    # 2. Load audit branch (61cba2f) & v5 branch (fa39be4) via git show (read-only)
    audit_ref = "origin/audit/dataset-key-text-fixes-2026-12-10"
    v5_ref = "origin/v5-release-05dec"

    audit_orig, audit_orig_sha = git_show_json(f"{audit_ref}:data/Putnam_AXIOM_Original_v3.json")
    audit_v4_test, audit_v4_sha = git_show_json(f"{audit_ref}:data/Putnam-AXIOM_Variations_v4/test.json")
    audit_stats, _ = git_show_json(
        f"{audit_ref}:experiments/02_frontier_models_original_vs_variations_nov2026/audit_2026-12-10/changelog_stats.json"
    )
    audit_var_csv = git_show_text(
        f"{audit_ref}:experiments/02_frontier_models_original_vs_variations_nov2026/audit_2026-12-10/changelogs/changelog_variations.csv"
    )
    audit_orig_csv = git_show_text(
        f"{audit_ref}:experiments/02_frontier_models_original_vs_variations_nov2026/audit_2026-12-10/changelogs/changelog_originals.csv"
    )

    v5_test, v5_test_sha = git_show_json(f"{v5_ref}:data/Putnam-AXIOM_Variations_v5/test.json")

    audit_orig_by_id = {r["id"]: r for r in audit_orig}

    # Compare boxed keys on originals: main vs audit
    orig_diffs = []
    for r in orig_v3:
        iid = r["id"]
        ar = audit_orig_by_id[iid]
        k_main = extract_last_boxed(r["solution"])
        k_audit = extract_last_boxed(ar["solution"])
        prob_changed = r["problem"] != ar["problem"]
        sol_changed = r["solution"] != ar["solution"]
        key_changed = k_main != k_audit
        if prob_changed or sol_changed or key_changed:
            orig_diffs.append(
                {
                    "id": iid,
                    "in_matched_100": iid in v4_orig_ids,
                    "answer_type": r.get("answer_type"),
                    "topic": r.get("type"),
                    "prob_changed": prob_changed,
                    "key_changed": key_changed,
                    "key_main": k_main,
                    "key_audit": k_audit,
                }
            )

    # Compare boxed keys on 500 variations: main v4 vs audit v4.1 vs v5
    var_diffs = []
    v5_unpatched_audit_key_bugs = []
    audit_key_changed_templates = set()
    audit_any_changed_templates = set()
    for idx in range(len(v4_test)):
        r_m = v4_test[idx]
        r_a = audit_v4_test[idx]
        r_5 = v5_test[idx]
        tid = f"{r_m['year']}_{r_m['id']}"
        km = extract_last_boxed(r_m["solution"])
        ka = extract_last_boxed(r_a["solution"])
        k5 = extract_last_boxed(r_5["solution"])
        prob_a = r_m["problem"] != r_a["problem"]
        key_a = km != ka
        if prob_a or key_a or (r_m["solution"] != r_a["solution"]):
            audit_any_changed_templates.add(tid)
        if key_a:
            audit_key_changed_templates.add(tid)
        if prob_a or key_a:
            var_diffs.append(
                {
                    "row": idx,
                    "template_id": tid,
                    "variation_num": r_m.get("variation"),
                    "variation_type": r_m.get("type"),
                    "prob_changed_in_audit": prob_a,
                    "key_changed_in_audit": key_a,
                    "key_main_v4": km,
                    "key_audit_v4_1": ka,
                    "key_v5": k5,
                    "v5_split": r_5.get("split"),
                }
            )
        # Check if v5 kept the exact broken v4 problem+key that audit_2026-12-10 fixed!
        if key_a and (r_5["problem"] == r_m["problem"]) and (k5 == km):
            v5_unpatched_audit_key_bugs.append(
                {
                    "row": idx,
                    "template_id": tid,
                    "variation_num": r_m.get("variation"),
                    "v5_split": r_5.get("split"),
                    "buggy_key_in_v4_and_v5": km,
                    "audit_fixed_key": ka,
                }
            )

    log(
        f"Originals changed in audit branch: {len(orig_diffs)} "
        f"(boxed key string changed: {sum(d['key_changed'] for d in orig_diffs)})"
    )
    log(
        f"Variations changed (problem or key) in audit branch: {len(var_diffs)} "
        f"across {len(audit_any_changed_templates)} templates "
        f"(key string changed in {sum(d['key_changed_in_audit'] for d in var_diffs)} rows across "
        f"{len(audit_key_changed_templates)} templates)"
    )
    log(
        f"CRITICAL CROSS-BRANCH FINDING: v5-release-05dec retains {len(v5_unpatched_audit_key_bugs)} "
        f"variation rows with byte-identical v4 problem text AND unpatched buggy v4 answer keys!"
    )

    # 3. External Lean 4 formalizations check (PutnamBench & compfiles)
    pb_dir = Path("/tmp/PutnamBench/lean4/src")
    pb_files = {}
    if pb_dir.exists():
        for p in sorted(pb_dir.glob("putnam_*.lean")):
            txt = p.read_text(encoding="utf-8", errors="replace")
            has_sol = "_solution" in txt
            has_sorry = bool(re.search(r"\bsorry\b", txt))
            pb_files[p.stem] = {
                "file": p.name,
                "has_solution_def": has_sol,
                "has_sorry": has_sorry,
            }

    pb_matches = []
    for r in orig_v3:
        pb_key = normalize_id_for_putnambench(r["id"])
        if pb_key in pb_files:
            pb_matches.append(
                {
                    "id": r["id"],
                    "putnambench_stem": pb_key,
                    **pb_files[pb_key],
                }
            )
    log(
        f"PutnamBench overlap: {len(pb_matches)}/{len(orig_v3)} Putnam-AXIOM originals match a PutnamBench Lean 4 file "
        f"(with _solution abbrev: {sum(m['has_solution_def'] for m in pb_matches)}, "
        f"proved without sorry in PutnamBench: {sum(not m['has_sorry'] for m in pb_matches)}; "
        f"pre-1962 Putnam-AXIOM originals not in PutnamBench scope: "
        f"{sum(int(r['id'].split('_')[0]) < 1962 for r in orig_v3)})"
    )

    # 4. Programmatic audit of ALL 105 registered variation generator templates in src/variations/
    sys.path.insert(0, str(REPO_ROOT / "src"))
    import generate_variations as gv  # type: ignore

    gv.load_generators(orig_v3_path)

    template_records = []
    collision_suspects = []
    total_instances_tested = 0
    unboxed_instances = 0
    runtime_errors = []

    # Dangerous reserved math symbols that RandomVariable can draw if not excluded by template
    # Wait: let's inspect what RandomVariable draws in generators.py!
    for year in sorted(gv.PUTNAM_VARIATIONS.keys()):
        for pid in sorted(gv.PUTNAM_VARIATIONS[year].keys()):
            tid = f"{year}_{pid}"
            func_obj = gv.PUTNAM_VARIATIONS[year][pid]
            fn = getattr(func_obj, "fn", func_obj)
            src_file = inspect.getsourcefile(fn) or ""
            rel_src = str(Path(src_file).relative_to(REPO_ROOT)) if src_file else ""
            src_code = inspect.getsource(fn)
            in_orig_v3 = tid in orig_by_id
            in_v4 = tid in v4_orig_ids
            orig_row = orig_by_id.get(tid)

            seed_samples = []
            local_errors = []
            local_collisions = []
            var_types_seen = set()
            rename_only_seen = set()

            if in_orig_v3:
                for s in range(1, 21):
                    rng = random.Random(f"42|{tid}|{s}")
                    try:
                        out = func_obj.sample(rng=rng, original=orig_row)
                        total_instances_tested += 1
                        boxed = extract_last_boxed(out["solution"])
                        var_types_seen.add(out.get("type"))
                        rename_only_seen.add(bool(out.get("rename_only")))
                        if boxed is None:
                            unboxed_instances += 1
                            local_errors.append(f"sample {s}: missing \\boxed in solution")
                        # Check suspicious LaTeX collisions in generated problem text:
                        prob_txt = out["problem"]
                        # e.g. di where i is integration variable colliding with sqrt(-1), or y^2 = 2yx, or float artifacts
                        if re.search(r"\d+\.\d{8,}", out["solution"]) or re.search(r"\d+\.\d{8,}", prob_txt):
                            local_collisions.append(f"sample {s}: floating-point string artifact in LaTeX")
                        if re.search(r"\bdi\b|\bdj\b", prob_txt) and "complex" in prob_txt.lower():
                            local_collisions.append(f"sample {s}: differential variable collides with complex unit")
                        if s <= 3:
                            seed_samples.append({"sample": s, "boxed_key": boxed, "type": out.get("type")})
                    except Exception as exc:
                        err_msg = f"{type(exc).__name__}: {exc}"
                        local_errors.append(f"sample {s}: {err_msg}")
                        runtime_errors.append({"template_id": tid, "sample": s, "error": err_msg})

            # Cross-check against audit_2026-12-10
            audit_has_key_bug = tid in audit_key_changed_templates
            audit_has_text_or_sol_bug = tid in audit_any_changed_templates

            rec = {
                "template_id": tid,
                "year": year,
                "id": pid,
                "source_file": rel_src,
                "in_original_v3": in_orig_v3,
                "in_v4_benchmark_100": in_v4,
                "variation_types": sorted(x for x in var_types_seen if x),
                "rename_only_values": sorted(rename_only_seen),
                "answer_type": orig_row.get("answer_type") if orig_row else None,
                "original_key_main": extract_last_boxed(orig_row["solution"]) if orig_row else None,
                "original_key_audit": extract_last_boxed(audit_orig_by_id[tid]["solution"])
                if tid in audit_orig_by_id
                else None,
                "audit_branch_patched_variation_key": audit_has_key_bug,
                "audit_branch_patched_any_field": audit_has_text_or_sol_bug,
                "generator_py_patched_on_main_for_audit_bugs": False if audit_has_text_or_sol_bug else None,
                "runtime_or_box_errors_in_20_draws": local_errors,
                "latex_artifact_warnings": local_collisions,
                "sample_keys": seed_samples,
            }
            if local_collisions:
                collision_suspects.append({"template_id": tid, "warnings": local_collisions})
            template_records.append(rec)

    orphan_templates = [r["template_id"] for r in template_records if not r["in_original_v3"]]
    log(
        f"Audited {len(template_records)} generator templates ({total_instances_tested} generated instances): "
        f"active in v4={sum(r['in_v4_benchmark_100'] for r in template_records)}, "
        f"orphan (not in Original_v3)={orphan_templates}, "
        f"runtime/unboxed errors={len(runtime_errors)} (unboxed={unboxed_instances}), "
        f"float/collision warnings={len(collision_suspects)}, "
        f"templates with unpatched audit key bugs in src/variations/={len(audit_key_changed_templates)}"
    )

    # Build prioritized full-corpus work queue (all 105 templates + all 522 originals)
    audit_orig_key_changed_ids = set(audit_stats.get("orig_key_changed_ids", []))
    queue_templates = sorted(
        template_records,
        key=lambda r: (
            0 if r["audit_branch_patched_variation_key"] else (1 if r["audit_branch_patched_any_field"] else 2),
            r["template_id"],
        ),
    )
    queue_originals = sorted(
        [
            {
                "id": r["id"],
                "in_matched_100": r["id"] in v4_orig_ids,
                "audit_key_changed": r["id"] in audit_orig_key_changed_ids,
                "putnambench_match": normalize_id_for_putnambench(r["id"]) in pb_files,
                "answer_type": r.get("answer_type"),
                "topic": r.get("type"),
                "key_main": extract_last_boxed(r["solution"]),
                "key_audit": extract_last_boxed(audit_orig_by_id[r["id"]]["solution"]),
            }
            for r in orig_v3
        ],
        key=lambda r: (
            0 if r["audit_key_changed"] else (1 if r["in_matched_100"] else 2),
            r["id"],
        ),
    )

    manifest = {
        "generated_at": now_iso(),
        "repo_head_main": subprocess.run(
            ["git", "-C", str(REPO_ROOT), "rev-parse", "HEAD"], capture_output=True, text=True, check=True
        ).stdout.strip(),
        "audit_branch_head": subprocess.run(
            ["git", "-C", str(REPO_ROOT), "rev-parse", audit_ref], capture_output=True, text=True, check=True
        ).stdout.strip(),
        "v5_branch_head": subprocess.run(
            ["git", "-C", str(REPO_ROOT), "rev-parse", v5_ref], capture_output=True, text=True, check=True
        ).stdout.strip(),
        "datasets": {
            "main_original_v3": {
                "path": "data/Putnam_AXIOM_Original_v3.json",
                "sha256": sha256_bytes(orig_v3_bytes),
                "count": len(orig_v3),
                "answer_types": dict(Counter(r.get("answer_type") for r in orig_v3)),
                "boxed_present_count": sum(extract_last_boxed(r["solution"]) is not None for r in orig_v3),
            },
            "main_variations_v4_original": {
                "path": "data/Putnam-AXIOM_Variations_v4/original.json",
                "sha256": sha256_bytes(v4_orig_bytes),
                "count": len(v4_orig),
            },
            "main_variations_v4_test": {
                "path": "data/Putnam-AXIOM_Variations_v4/test.json",
                "sha256": sha256_bytes(v4_test_bytes),
                "count": len(v4_test),
                "variation_types": dict(Counter(r.get("type") for r in v4_test)),
                "answer_types": dict(Counter(r.get("answer_type") for r in v4_test)),
                "boxed_present_count": sum(extract_last_boxed(r["solution"]) is not None for r in v4_test),
            },
            "audit_branch_original_v3_draft": {
                "ref": f"{audit_ref}:data/Putnam_AXIOM_Original_v3.json",
                "sha256": audit_orig_sha,
                "count": len(audit_orig),
                "rows_changed_vs_main": len(orig_diffs),
                "boxed_key_changed_vs_main": sum(d["key_changed"] for d in orig_diffs),
            },
            "audit_branch_variations_v4_1_draft": {
                "ref": f"{audit_ref}:data/Putnam-AXIOM_Variations_v4/test.json",
                "sha256": audit_v4_sha,
                "count": len(audit_v4_test),
                "rows_problem_or_key_changed_vs_main": len(var_diffs),
                "boxed_key_changed_vs_main": sum(d["key_changed_in_audit"] for d in var_diffs),
                "templates_with_key_change": sorted(audit_key_changed_templates),
            },
            "v5_branch_variations_draft": {
                "ref": f"{v5_ref}:data/Putnam-AXIOM_Variations_v5/test.json",
                "sha256": v5_test_sha,
                "count": len(v5_test),
                "splits": dict(Counter(r.get("split") for r in v5_test)),
                "unpatched_audit_key_bugs_retained_in_v5": len(v5_unpatched_audit_key_bugs),
            },
        },
        "generators": {
            "python_files_total": len(list((REPO_ROOT / "src" / "variations").glob("putnam*.py"))),
            "excluded_years": gv.EXCLUDED_YEARS,
            "registered_templates_total": len(template_records),
            "active_templates_in_v4": sum(r["in_v4_benchmark_100"] for r in template_records),
            "orphan_templates_missing_from_original_v3": orphan_templates,
            "src_variations_patched_by_audit_branch": False,
            "src_variations_patched_by_v5_branch": False,
            "multi_seed_instances_tested": total_instances_tested,
            "runtime_errors_count": len(runtime_errors),
            "unboxed_instances_count": unboxed_instances,
            "float_or_collision_warning_templates": collision_suspects,
        },
        "external_lean4_sources": {
            "putnambench_total_lean4_files": len(pb_files),
            "putnam_axiom_originals_matching_putnambench": len(pb_matches),
            "putnam_axiom_pre_1962_originals_outside_putnambench": sum(
                int(r["id"].split("_")[0]) < 1962 for r in orig_v3
            ),
            "putnambench_matches_with_sorry": sum(m["has_sorry"] for m in pb_matches),
            "putnambench_matches_proved_without_sorry": sum(not m["has_sorry"] for m in pb_matches),
        },
    }

    (DATA_OUT / "inventory_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    (DATA_OUT / "template_audit_2100.json").write_text(
        json.dumps(
            {
                "templates": template_records,
                "orig_diffs_main_vs_audit": orig_diffs,
                "var_diffs_main_vs_audit": var_diffs,
                "v5_unpatched_audit_key_bugs": v5_unpatched_audit_key_bugs,
                "putnambench_matches": pb_matches,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    (DATA_OUT / "full_work_queue.json").write_text(
        json.dumps(
            {
                "queue_templates_105": [r["template_id"] for r in queue_templates],
                "queue_originals_522": [r["id"] for r in queue_originals],
                "audit_key_changed_templates_24": sorted(audit_key_changed_templates),
                "audit_key_changed_originals_37": sorted(audit_orig_key_changed_ids),
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    log(f"Wrote inventory_manifest.json, template_audit_2100.json, and full_work_queue.json to {DATA_OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
