#!/usr/bin/env python3
"""Build the frozen 130 K1 + 5 K2 draft-key audit manifest, strict JSON schema, and 8 blind verification packets.

Zero archived model responses or model-consensus counts are read or included in any packet.
"""
from __future__ import annotations

import csv
import gzip
import hashlib
import importlib.util
import io
import json
import re
import subprocess
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

EXP_DIR = Path(__file__).resolve().parents[2]
REPO = EXP_DIR.parents[1]
FRONTIER = REPO / "experiments/02_frontier_models_original_vs_variations_nov2026"
UTILS_PATH = REPO / "src/lm_evaluation_harness/tasks/putnam_axiom/utils.py"
MAIN_REF = "0c4e988"
AUDIT_REF = "9ce5bf2"
PROPOSALS_DIR = "experiments/09_lean4_statement_and_key_verification_522_originals_100_templates_start_17Dec2026/expt_v1/proposals"
AUDIT_CHANGELOG_DIR = "experiments/02_frontier_models_original_vs_variations_nov2026/audit_2026-12-10/changelogs"
DATA_OUT = EXP_DIR / "expt_v1/data"
PACKETS_OUT = DATA_OUT / "packets"


def git_show(ref: str, path: str) -> str:
    return subprocess.run(
        ["git", "-C", str(REPO), "show", f"{ref}:{path}"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout


def load_utils():
    spec = importlib.util.spec_from_file_location("pa_utils_v2", UTILS_PATH)
    m = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(m)
    return m


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def lastbox(s: str) -> str | None:
    i = s.rfind("\\boxed{")
    if i < 0:
        return None
    j, d = i + 7, 1
    while j < len(s) and d:
        d += {"{": 1, "}": -1}.get(s[j], 0)
        j += 1
    return s[i + 7 : j - 1]


def read_gz_jsonl(p: Path) -> list[dict]:
    with gzip.open(p, "rt", encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def load_changelogs():
    orig_notes = defaultdict(list)
    orig_producers = set()
    raw_orig = git_show(AUDIT_REF, f"{AUDIT_CHANGELOG_DIR}/changelog_originals.csv")
    for r in csv.DictReader(io.StringIO(raw_orig)):
        oid = r.get("id") or f"{r.get('year')}_{r.get('problem_id')}"
        reason = (r.get("reason") or r.get("note") or "").strip()
        prod = (r.get("author") or r.get("adjudicator") or r.get("source") or "").strip()
        if reason and reason not in orig_notes[oid]:
            orig_notes[oid].append(reason)
        if prod:
            orig_producers.add(prod)

    var_notes = defaultdict(list)
    var_producers = set()
    raw_var = git_show(AUDIT_REF, f"{AUDIT_CHANGELOG_DIR}/changelog_variations.csv")
    for r in csv.DictReader(io.StringIO(raw_var)):
        idx_str = r.get("row") or r.get("index") or r.get("idx") or ""
        if idx_str.isdigit():
            idx = int(idx_str)
            reason = (r.get("reason") or r.get("note") or "").strip()
            prod = (r.get("author") or r.get("adjudicator") or r.get("source") or "").strip()
            if reason and reason not in var_notes[idx]:
                var_notes[idx].append(reason)
            if prod:
                var_producers.add(prod)
    return orig_notes, var_notes, sorted(orig_producers | var_producers)


def main():
    DATA_OUT.mkdir(parents=True, exist_ok=True)
    PACKETS_OUT.mkdir(parents=True, exist_ok=True)
    u = load_utils()

    tasks = {t["key"]: t for t in read_gz_jsonl(FRONTIER / "data/tasks.jsonl.gz")}
    matched_o = {k for k, t in tasks.items() if t["set"] == "orig" and t["matched100"]}
    matched_v = {f"V:{i * 5:03d}" for i in range(100)}

    orig_k0 = {f"O:{r['id']}": r for r in json.loads(git_show(MAIN_REF, "data/Putnam_AXIOM_Original_v3.json"))}
    orig_k1 = {f"O:{r['id']}": r for r in json.loads(git_show(AUDIT_REF, "data/Putnam_AXIOM_Original_v3.json"))}
    var_k0 = json.loads(git_show(MAIN_REF, "data/Putnam-AXIOM_Variations_v4/test.json"))
    var_k1 = json.loads(git_show(AUDIT_REF, "data/Putnam-AXIOM_Variations_v4/test.json"))

    with tempfile.TemporaryDirectory() as td_s:
        td = Path(td_s)
        for fname in ("apply_proposals_dryrun.py", "patches.json"):
            (td / fname).write_text(git_show(AUDIT_REF, f"{PROPOSALS_DIR}/{fname}"))
        (td / "orig_audit.json").write_text(git_show(AUDIT_REF, "data/Putnam_AXIOM_Original_v3.json"))
        subprocess.run(
            [sys.executable, str(td / "apply_proposals_dryrun.py"), "--data", str(td / "orig_audit.json"), "--out", str(td / "patched.json")],
            check=True,
            capture_output=True,
            text=True,
        )
        orig_k2 = {f"O:{r['id']}": r for r in json.loads((td / "patched.json").read_text())}
        k2_patches_meta = json.loads((td / "patches.json").read_text())

    orig_notes, var_notes, recorded_producers = load_changelogs()
    default_k1_producer = recorded_producers[0] if recorded_producers else "Claude Opus 5.5 (Claude Code, Stanford grant) adjudicator"

    items = []
    # 1. All 37 K1 Original key edits
    for k in sorted(orig_k0.keys()):
        r0, r1 = orig_k0[k], orig_k1[k]
        b0, b1 = lastbox(r0["solution"]), lastbox(r1["solution"])
        if b0 != b1:
            oid = r0["id"]
            tsame = norm(r0["problem"]) == norm(r1["problem"])
            k0_self = int(u.score_math_verify(f"\\boxed{{{b0}}}", r0["solution"], require_boxed=True)) if b0 is not None else 0
            k1_self = int(u.score_math_verify(f"\\boxed{{{b1}}}", r1["solution"], require_boxed=True)) if b1 is not None else 0
            equiv = int(u.score_math_verify(f"\\boxed{{{b1}}}", r0["solution"], require_boxed=True)) if (b0 is not None and b1 is not None) else 0
            items.append({
                "audit_id": f"K1:{k}",
                "key_set": "K1",
                "task_key": k,
                "split": "orig",
                "template_group": oid,
                "matched100": k in matched_o,
                "text_same": tsame,
                "producer_model_id": "claude-opus-5-5",
                "producer_role": f"Draft patch writer & adjudicator ({default_k1_producer}, audit_2026-12-10 @ 61cba2f)",
                "changelog_reason": " | ".join(orig_notes.get(oid, [])) or "Draft key edit in audit_2026-12-10",
                "k0_problem": r0["problem"],
                "k0_boxed_key": b0,
                "k0_solution": r0["solution"],
                "target_problem": r1["problem"],
                "target_boxed_key": b1,
                "target_solution": r1["solution"],
                "deterministic_checks": {
                    "k0_mv_v2_self_parse": k0_self,
                    "target_mv_v2_self_parse": k1_self,
                    "k0_vs_target_mv_v2_equiv": equiv,
                },
            })

    # 2. All 93 K1 Variation key edits
    for idx, (r0, r1) in enumerate(zip(var_k0, var_k1)):
        k = f"V:{idx:03d}"
        b0, b1 = lastbox(r0["solution"]), lastbox(r1["solution"])
        if b0 != b1:
            gid = f"{r0['year']}_{r0['id']}"
            tsame = norm(r0["problem"]) == norm(r1["problem"])
            k0_self = int(u.score_math_verify(f"\\boxed{{{b0}}}", r0["solution"], require_boxed=True)) if b0 is not None else 0
            k1_self = int(u.score_math_verify(f"\\boxed{{{b1}}}", r1["solution"], require_boxed=True)) if b1 is not None else 0
            equiv = int(u.score_math_verify(f"\\boxed{{{b1}}}", r0["solution"], require_boxed=True)) if (b0 is not None and b1 is not None) else 0
            items.append({
                "audit_id": f"K1:{k}",
                "key_set": "K1",
                "task_key": k,
                "split": "var",
                "variation_row_index": idx,
                "variation_snapshot": (idx % 5) + 1,
                "template_group": gid,
                "matched100": k in matched_v,
                "text_same": tsame,
                "producer_model_id": "claude-opus-5-5",
                "producer_role": f"Draft patch writer & adjudicator ({default_k1_producer}, audit_2026-12-10 @ 61cba2f)",
                "changelog_reason": " | ".join(var_notes.get(idx, [])) or "Draft variation key edit in audit_2026-12-10",
                "k0_problem": r0["problem"],
                "k0_boxed_key": b0,
                "k0_solution": r0["solution"],
                "target_problem": r1["problem"],
                "target_boxed_key": b1,
                "target_solution": r1["solution"],
                "deterministic_checks": {
                    "k0_mv_v2_self_parse": k0_self,
                    "target_mv_v2_self_parse": k1_self,
                    "k0_vs_target_mv_v2_equiv": equiv,
                },
            })

    # 3. All 5 K2 Experiment 09 Original overlay proposals (exact diff between orig_k2 and orig_k1)
    k2_keys = [
        k
        for k in sorted(orig_k0.keys())
        if (orig_k2[k]["problem"], orig_k2[k]["solution"]) != (orig_k1[k]["problem"], orig_k1[k]["solution"])
    ]
    for k in k2_keys:
        oid = orig_k0[k]["id"]
        r0, r1, r2 = orig_k0[k], orig_k1[k], orig_k2[k]
        b0, b1, b2 = lastbox(r0["solution"]), lastbox(r1["solution"]), lastbox(r2["solution"])
        tsame_vs_k0 = norm(r0["problem"]) == norm(r2["problem"])
        k0_self = int(u.score_math_verify(f"\\boxed{{{b0}}}", r0["solution"], require_boxed=True)) if b0 is not None else 0
        k2_self = int(u.score_math_verify(f"\\boxed{{{b2}}}", r2["solution"], require_boxed=True)) if b2 is not None else 0
        equiv = int(u.score_math_verify(f"\\boxed{{{b2}}}", r0["solution"], require_boxed=True)) if (b0 is not None and b2 is not None) else 0
        items.append({
            "audit_id": f"K2:{k}",
            "key_set": "K2",
            "task_key": k,
            "split": "orig",
            "template_group": oid,
            "matched100": k in matched_o,
            "text_same": tsame_vs_k0,
            "producer_model_id": "claude-opus-5-5 + gpt-6-astra (high)",
            "producer_role": "Experiment 09 follow-up proposal (72f54e8 on audit branch; drafted/signed by Claude Opus 5.5 + GPT-6 Astra high)",
            "changelog_reason": f"Experiment 09 K2 overlay proposal on {oid} (K1 boxed key was: {b1})",
            "k0_problem": r0["problem"],
            "k0_boxed_key": b0,
            "k0_solution": r0["solution"],
            "k1_intermediate_boxed_key": b1,
            "target_problem": r2["problem"],
            "target_boxed_key": b2,
            "target_solution": r2["solution"],
            "deterministic_checks": {
                "k0_mv_v2_self_parse": k0_self,
                "target_mv_v2_self_parse": k2_self,
                "k0_vs_target_mv_v2_equiv": equiv,
            },
        })

    k1_orig = [x for x in items if x["key_set"] == "K1" and x["split"] == "orig"]
    k1_var = [x for x in items if x["key_set"] == "K1" and x["split"] == "var"]
    k2_orig = [x for x in items if x["key_set"] == "K2"]

    assert len(k1_orig) == 37, f"Expected 37 K1 orig, got {len(k1_orig)}"
    assert sum(x["text_same"] for x in k1_orig) == 19, "Expected 19 text_same K1 orig"
    assert len(k1_var) == 93, f"Expected 93 K1 var, got {len(k1_var)}"
    assert sum(x["text_same"] for x in k1_var) == 45, "Expected 45 text_same K1 var"
    var_groups = sorted({x["template_group"] for x in k1_var})
    assert len(var_groups) == 24, f"Expected 24 K1 var groups, got {len(var_groups)}"
    assert len(k2_orig) == 5, f"Expected 5 K2 orig, got {len(k2_orig)}"

    # Partition into 8 balanced packets:
    # orig_b1 (10), orig_b2 (9), orig_b3 (9), orig_b4 (9 K1 + 5 K2 = 14)
    # var_b1..var_b4 (6 complete template groups each)
    packets = {
        "orig_b1": k1_orig[0:10],
        "orig_b2": k1_orig[10:19],
        "orig_b3": k1_orig[19:28],
        "orig_b4": k1_orig[28:37] + k2_orig,
    }
    by_group = defaultdict(list)
    for x in k1_var:
        by_group[x["template_group"]].append(x)
    # Greedy balance 24 groups into 4 packets by row count while keeping each template group intact
    bins: list[list[dict]] = [[], [], [], []]
    for gid in sorted(by_group.keys(), key=lambda g: (-len(by_group[g]), g)):
        smallest = min(range(4), key=lambda i: len(bins[i]))
        bins[smallest].extend(sorted(by_group[gid], key=lambda r: r["task_key"]))
    for i in range(4):
        packets[f"var_b{i + 1}"] = bins[i]

    assert sum(len(v) for v in packets.values()) == 135

    packet_hashes = {}
    for pname, pitems in packets.items():
        pfile = PACKETS_OUT / f"{pname}.json"
        payload = {
            "packet_id": pname,
            "n_items": len(pitems),
            "audit_ids": [x["audit_id"] for x in pitems],
            "items": pitems,
        }
        txt = json.dumps(payload, indent=2, ensure_ascii=False) + "\n"
        pfile.write_text(txt, encoding="utf-8")
        packet_hashes[pname] = {
            "n_items": len(pitems),
            "sha256": hashlib.sha256(txt.encode("utf-8")).hexdigest(),
            "audit_ids": [x["audit_id"] for x in pitems],
        }

    schema = {
        "$schema": "http://json-schema.org/draft-07/schema#",
        "type": "object",
        "additionalProperties": False,
        "required": ["packet_id", "reviews"],
        "properties": {
            "packet_id": {"type": "string"},
            "reviews": {
                "type": "array",
                "items": {
                    "type": "object",
                    "additionalProperties": False,
                    "required": [
                        "audit_id",
                        "k0_status",
                        "verdict",
                        "target_key_mathematically_correct",
                        "text_rewrite_faithful",
                        "sympy_or_numeric_verified",
                        "corrected_key_if_rejected",
                        "rationale",
                    ],
                    "properties": {
                        "audit_id": {"type": "string"},
                        "k0_status": {
                            "type": "string",
                            "enum": [
                                "K0_VALID",
                                "K0_WRONG_KEY",
                                "K0_INCOMPLETE_OR_EDGE_CASE",
                                "K0_TYPO_OR_MALFORMED_LATEX",
                                "K0_AMBIGUOUS_OR_ILL_POSED",
                            ],
                        },
                        "verdict": {
                            "type": "string",
                            "enum": [
                                "ACCEPT",
                                "ACCEPT_WITH_CONVENTION_CAVEAT",
                                "REJECT_K0_ALREADY_CORRECT",
                                "REJECT_K1_WRONG_OR_INCOMPLETE",
                            ],
                        },
                        "target_key_mathematically_correct": {"type": "boolean"},
                        "text_rewrite_faithful": {
                            "type": "string",
                            "enum": ["NOT_APPLICABLE_TEXT_SAME", "FAITHFUL_FIX", "UNFAITHFUL_OR_ALTERS_PROBLEM"],
                        },
                        "sympy_or_numeric_verified": {"type": "boolean"},
                        "corrected_key_if_rejected": {"type": "string"},
                        "rationale": {"type": "string"},
                    },
                },
            },
        },
    }
    (DATA_OUT / "review_schema.json").write_text(json.dumps(schema, indent=2) + "\n", encoding="utf-8")

    manifest = {
        "main_ref": MAIN_REF,
        "audit_ref": AUDIT_REF,
        "total_audit_items": len(items),
        "k1_originals_total": len(k1_orig),
        "k1_originals_text_same": sum(x["text_same"] for x in k1_orig),
        "k1_originals_matched100": sum(x["matched100"] for x in k1_orig),
        "k1_originals_matched100_text_same": sum(x["matched100"] and x["text_same"] for x in k1_orig),
        "k1_variations_total": len(k1_var),
        "k1_variations_template_groups": len(var_groups),
        "k1_variations_text_same": sum(x["text_same"] for x in k1_var),
        "k1_variations_matched100": sum(x["matched100"] for x in k1_var),
        "k1_variations_matched100_text_same": sum(x["matched100"] and x["text_same"] for x in k1_var),
        "k1_mv_v2_equiv_to_k0_orig": sum(x["deterministic_checks"]["k0_vs_target_mv_v2_equiv"] for x in k1_orig),
        "k1_mv_v2_equiv_to_k0_var": sum(x["deterministic_checks"]["k0_vs_target_mv_v2_equiv"] for x in k1_var),
        "k2_overlay_originals_total": len(k2_orig),
        "recorded_k1_producers": recorded_producers,
        "packets": packet_hashes,
        "items": items,
    }
    mtxt = json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"
    (DATA_OUT / "manifest_130_draft_key_edits.json").write_text(mtxt, encoding="utf-8")
    msha = hashlib.sha256(mtxt.encode("utf-8")).hexdigest()
    print(json.dumps({
        "manifest_sha256": msha,
        "total_audit_items": len(items),
        "k1_orig": len(k1_orig),
        "k1_var": len(k1_var),
        "k1_var_groups": len(var_groups),
        "k2_orig": len(k2_orig),
        "k1_mv_equiv_orig": manifest["k1_mv_v2_equiv_to_k0_orig"],
        "k1_mv_equiv_var": manifest["k1_mv_v2_equiv_to_k0_var"],
        "packet_sizes": {k: v["n_items"] for k, v in packet_hashes.items()},
    }, indent=2))


if __name__ == "__main__":
    main()
