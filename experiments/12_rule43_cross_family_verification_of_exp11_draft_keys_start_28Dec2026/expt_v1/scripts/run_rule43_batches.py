#!/usr/bin/env python3
"""Dispatch blind Trigger Rule 43 verification packets in isolated /tmp sandboxes.

Seats:
  - astra_ultra: personal-codex (`codex exec`), model `gpt-6-astra`, effort `ultra` ($0.00 API spend; OPENAI_API_KEY unset).
  - fable51_max: clauded-vals (`~/.claude-vals`) or clauded-su (`~/.claude-su`), model `claude-fable-5-1`, effort `max`
                 ($0.00 API spend; ANTHROPIC_API_KEY unset; NEVER `~/.claude` personal on hold).
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import glob
import json
import os
import shutil
import subprocess
import time
from pathlib import Path

EXP_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = EXP_DIR / "expt_v1/data"
PACKETS_DIR = DATA_DIR / "packets"
SCHEMA_PATH = DATA_DIR / "review_schema.json"
RAW_OUT = EXP_DIR / "expt_v1/results/raw_reviews"

ALL_PACKETS = ["orig_b1", "orig_b2", "orig_b3", "orig_b4", "var_b1", "var_b2", "var_b3", "var_b4"]

SOLVER_COMPLETION_REMINDER = """Solve the entire assigned task, including every required file, question and subtask. Produce the complete required deliverable in the specified output location or response format; an outline, partial draft, progress report or claim of completion is not a substitute. Write/save the output, inspect the actual saved artifact or final response, and run the allowed checks, tests or compilation required by the task. Within the declared time, token, call and tool limits, continue working and fixing errors until the requirements are met or a declared terminal condition is reached. Follow the fixed continuation procedure without resetting budgets. If anything remains unresolved, preserve the best current deliverable and report the exact remaining failures and checks that did not pass; never claim success or invent verification."""


def build_prompt(packet_id: str, n_items: int, audit_ids: list[str]) -> str:
    return f"""You are an independent mathematical benchmark-reference verifier executing Trigger Rule 43 review on Putnam-AXIOM draft answer-key edits.

{SOLVER_COMPLETION_REMINDER}

## Your Isolated Workspace & Inputs
Your current directory contains ONLY:
- `packet.json` ({n_items} items: {', '.join(audit_ids)})
- `review_schema.json` (the exact JSON schema your final response must satisfy)

STRICT BLINDNESS RULE: Do NOT inspect `/Users/brandomiranda/putnam-axiom` or any external repository or model outputs. Judge every item purely by mathematics, statement faithfulness, and computational verification from `packet.json` alone!

## Verification Procedure for Every Item ({n_items}/{n_items} Required)
Each item in `packet.json` has:
- `audit_id`, `task_key`, `split` (`orig` or `var`), `text_same` (`true` if `target_problem` has identical normalized text to `k0_problem`, `false` if the draft also edited the problem wording),
- `k0_problem`, `k0_boxed_key`, `k0_solution` (released benchmark `K0`),
- `target_problem`, `target_boxed_key`, `target_solution`, `changelog_reason` (draft benchmark `K1` or `K2`).

For EVERY item (`{n_items}` total; if multiple variation rows belong to the same `template_group`, derive the general parameterized solution once and verify EVERY row's specific parameters and text/key individually):
1. **Solve `target_problem` (and `k0_problem` when `text_same` is false) from first principles.** Use Python + SymPy in this directory (`~/.local/bin/uv run --python ~/.local/bin/python3.12 --with sympy==1.14.0 --with numpy --with scipy python check.py`) to verify integrals, recurrences, polynomials, small-$n$ cases, boundary/sign conditions, and algebraic simplifications whenever computationally checkable!
2. **Check edge cases and quantifier faithfulness** (e.g., $f \\equiv 0$ in functional equations, $n=1$ or $c=0$ or $m \\ge 1$ boundary cases, extraneous roots, strict vs. non-strict bounds, variable-name collisions in variation text, whether a rewrite changed a proof problem or changed the mathematical question).
3. **Classify `k0_status`**:
   - `K0_VALID`: `k0_boxed_key` is already mathematically accurate and complete for `k0_problem`.
   - `K0_WRONG_KEY`: `k0_boxed_key` is mathematically wrong (wrong value, wrong formula, stale un-substituted template variable/constant, or intermediate proof quantity instead of the requested answer).
   - `K0_INCOMPLETE_OR_EDGE_CASE`: `k0_boxed_key` gives the generic branch/formula but misses an in-scope edge case, branch, or secondary part requested by `k0_problem`.
   - `K0_TYPO_OR_MALFORMED_LATEX`: `k0_boxed_key` has broken LaTeX/delimiters (e.g. missing parenthesis or backslash) or decimal approximation where exact form is intended, though the underlying value is recognizable.
   - `K0_AMBIGUOUS_OR_ILL_POSED`: `k0_problem` itself is ill-posed, vacuous, has a variable collision, or underdetermines the answer without a text repair.
4. **Classify `verdict` on the draft edit (`target_problem`, `target_boxed_key`)**:
   - `ACCEPT`: `target_boxed_key` is mathematically exact, complete across all in-scope cases of `target_problem`, fixes a genuine `K0` defect/typo (or validly reformats an unparseable `K0` box), and (when `text_same` is false) `target_problem` is a faithful repair of a typo/collision/ill-posedness.
   - `ACCEPT_WITH_CONVENTION_CAVEAT`: `target_boxed_key` is mathematically right under standard contest/Putnam-AXIOM conventions (e.g. multi-part tuple packaging, projective tangency or standard domain convention, or piecewise/set notation that is mathematically accurate even if a purely algebraic SymPy grader cannot parse set-builder prose), with a genuine convention or automatic-grader caveat noted in `rationale`.
   - `REJECT_K0_ALREADY_CORRECT`: `K0` was already valid/complete (or equivalent without defect) and the draft edit is unnecessary or worse, OR `target_problem` gratuitously alters a valid original problem into a different question.
   - `REJECT_K1_WRONG_OR_INCOMPLETE`: `target_boxed_key` (or `target_problem`) is mathematically wrong, still omits a valid solution/edge case (such as $f \\equiv 0$ when allowed by `target_problem`, or negative distance when $m > 1$), or introduces a new defect. Put the true mathematical answer in `corrected_key_if_rejected`.

Return ONLY valid JSON matching `review_schema.json` with `packet_id: "{packet_id}"` and all `{n_items}` reviews in the exact `audit_ids` order.
"""


def extract_codex_rollout_meta(thread_id: str) -> dict:
    matches = glob.glob(os.path.expanduser(f"~/.codex/sessions/2026/12/*/*{thread_id}*.jsonl"))
    meta = {"thread_id": thread_id, "rollout_path": matches[0] if matches else None, "model": None, "effort": None}
    if matches:
        with open(matches[0], encoding="utf-8") as f:
            for line in f:
                try:
                    d = json.loads(line)
                except Exception:
                    continue
                if d.get("type") == "turn_context":
                    p = d.get("payload", {})
                    meta["model"] = p.get("model")
                    meta["effort"] = p.get("effort")
    return meta


def validate_review_output(out_path: Path, expected_packet_id: str, expected_ids: list[str]) -> tuple[bool, str]:
    if not out_path.exists():
        return False, "output file missing"
    try:
        data = json.loads(out_path.read_text(encoding="utf-8"))
    except Exception as e:
        return False, f"invalid JSON: {e}"
    if data.get("packet_id") != expected_packet_id:
        return False, f"packet_id mismatch: {data.get('packet_id')} != {expected_packet_id}"
    revs = data.get("reviews", [])
    got_ids = [r.get("audit_id") for r in revs]
    if set(got_ids) != set(expected_ids) or len(got_ids) != len(expected_ids):
        missing = sorted(set(expected_ids) - set(got_ids))
        extra = sorted(set(got_ids) - set(expected_ids))
        return False, f"id mismatch: missing={missing}, extra={extra}, len={len(got_ids)}/{len(expected_ids)}"
    valid_k0 = {
        "K0_VALID",
        "K0_WRONG_KEY",
        "K0_INCOMPLETE_OR_EDGE_CASE",
        "K0_TYPO_OR_MALFORMED_LATEX",
        "K0_AMBIGUOUS_OR_ILL_POSED",
    }
    valid_v = {
        "ACCEPT",
        "ACCEPT_WITH_CONVENTION_CAVEAT",
        "REJECT_K0_ALREADY_CORRECT",
        "REJECT_K1_WRONG_OR_INCOMPLETE",
    }
    for r in revs:
        if r.get("k0_status") not in valid_k0:
            return False, f"bad k0_status on {r.get('audit_id')}: {r.get('k0_status')}"
        if r.get("verdict") not in valid_v:
            return False, f"bad verdict on {r.get('audit_id')}: {r.get('verdict')}"
    return True, "ok"


def run_astra_packet(packet_id: str, timeout_s: int = 1200) -> dict:
    RAW_OUT.mkdir(parents=True, exist_ok=True)
    pkt_path = PACKETS_DIR / f"{packet_id}.json"
    pkt = json.loads(pkt_path.read_text(encoding="utf-8"))
    expected_ids = pkt["audit_ids"]
    out_json = RAW_OUT / f"astra_ultra_{packet_id}.json"
    receipt_json = RAW_OUT / f"receipt_astra_ultra_{packet_id}.json"
    events_jsonl = RAW_OUT / f"events_astra_ultra_{packet_id}.jsonl"

    ok_existing, _ = validate_review_output(out_json, packet_id, expected_ids)
    if ok_existing and receipt_json.exists():
        rec = json.loads(receipt_json.read_text(encoding="utf-8"))
        if rec.get("verified_model") == "gpt-6-astra" and rec.get("verified_effort") == "ultra":
            print(f"[astra_ultra] {packet_id}: already complete & verified, skipping", flush=True)
            return rec

    sandbox = Path(f"/tmp/pa_exp12_astra_{packet_id}")
    if sandbox.exists():
        shutil.rmtree(sandbox)
    sandbox.mkdir(parents=True, exist_ok=True)
    shutil.copy2(pkt_path, sandbox / "packet.json")
    shutil.copy2(SCHEMA_PATH, sandbox / "review_schema.json")

    prompt = build_prompt(packet_id, pkt["n_items"], expected_ids)
    env = {k: v for k, v in os.environ.items() if k not in ("OPENAI_API_KEY", "OPENAI_BASE_URL", "CODEX_API_KEY")}

    cmd = [
        "codex",
        "exec",
        "--dangerously-bypass-approvals-and-sandbox",
        "--skip-git-repo-check",
        "-C",
        str(sandbox),
        "-m",
        "gpt-6-astra",
        "-c",
        'model_reasoning_effort="ultra"',
        "--output-schema",
        str(sandbox / "review_schema.json"),
        "--json",
        "-o",
        str(out_json),
        "-",
    ]
    t0 = time.time()
    print(f"[astra_ultra] starting {packet_id} ({pkt['n_items']} items)...", flush=True)
    proc = subprocess.run(cmd, input=prompt, text=True, capture_output=True, env=env, timeout=timeout_s)
    elapsed = round(time.time() - t0, 2)
    events_jsonl.write_text(proc.stdout, encoding="utf-8")

    thread_id = None
    usage = None
    for line in proc.stdout.splitlines():
        if not line.startswith("{"):
            continue
        try:
            ev = json.loads(line)
        except Exception:
            continue
        if ev.get("type") == "thread.started":
            thread_id = ev.get("thread_id")
        elif ev.get("type") == "turn.completed":
            usage = ev.get("usage")

    roll = extract_codex_rollout_meta(thread_id) if thread_id else {}
    ok, msg = validate_review_output(out_json, packet_id, expected_ids)
    receipt = {
        "seat": "astra_ultra",
        "account_profile": "personal-codex (~/.codex)",
        "packet_id": packet_id,
        "n_items": pkt["n_items"],
        "returncode": proc.returncode,
        "elapsed_sec": elapsed,
        "thread_id": thread_id,
        "verified_model": roll.get("model"),
        "verified_effort": roll.get("effort"),
        "rollout_path": roll.get("rollout_path"),
        "usage": usage,
        "schema_valid": ok,
        "validation_msg": msg,
        "paid_api_spend_usd": 0.0,
        "stderr_tail": (proc.stderr or "")[-600:],
    }
    receipt_json.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    shutil.rmtree(sandbox, ignore_errors=True)
    print(
        f"[astra_ultra] finished {packet_id} in {elapsed}s: ok={ok} ({msg}), model={roll.get('model')}, effort={roll.get('effort')}",
        flush=True,
    )
    return receipt


def probe_fable51_profile(profile_dir: str, profile_label: str) -> dict:
    env = {k: v for k, v in os.environ.items() if k not in ("ANTHROPIC_API_KEY", "ANTHROPIC_BASE_URL")}
    env["CLAUDE_CONFIG_DIR"] = os.path.expanduser(profile_dir)
    cmd = [
        "claude",
        "--dangerously-skip-permissions",
        "-p",
        "--model",
        "claude-fable-5-1",
        "--effort",
        "max",
        "--tools",
        "",
        "--no-session-persistence",
        "--output-format",
        "json",
        "Reply with the exact string OK_FABLE51_MAX and nothing else.",
    ]
    t0 = time.time()
    try:
        proc = subprocess.run(cmd, text=True, capture_output=True, env=env, timeout=90)
        elapsed = round(time.time() - t0, 2)
        out = (proc.stdout or "").strip()
        err = (proc.stderr or "").strip()
        parsed = None
        try:
            parsed = json.loads(out)
        except Exception:
            pass
        return {
            "profile_label": profile_label,
            "profile_dir": profile_dir,
            "model": "claude-fable-5-1",
            "effort": "max",
            "returncode": proc.returncode,
            "elapsed_sec": elapsed,
            "ok": proc.returncode == 0 and "OK_FABLE51_MAX" in out and not (parsed and parsed.get("is_error")),
            "api_error_status": parsed.get("api_error_status") if isinstance(parsed, dict) else None,
            "result": parsed.get("result") if isinstance(parsed, dict) else None,
            "stdout": out,
            "stderr": err,
            "paid_api_spend_usd": 0.0,
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        }
    except subprocess.TimeoutExpired:
        return {
            "profile_label": profile_label,
            "profile_dir": profile_dir,
            "returncode": -1,
            "elapsed_sec": round(time.time() - t0, 2),
            "ok": False,
            "stdout": "",
            "stderr": "TimeoutExpired (90s)",
            "paid_api_spend_usd": 0.0,
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        }


def run_fable51_packet(packet_id: str, profile_dir: str, profile_label: str, timeout_s: int = 1200) -> dict:
    RAW_OUT.mkdir(parents=True, exist_ok=True)
    pkt_path = PACKETS_DIR / f"{packet_id}.json"
    pkt = json.loads(pkt_path.read_text(encoding="utf-8"))
    expected_ids = pkt["audit_ids"]
    out_json = RAW_OUT / f"fable51_max_{packet_id}.json"
    receipt_json = RAW_OUT / f"receipt_fable51_max_{packet_id}.json"
    raw_envelope_json = RAW_OUT / f"envelope_fable51_max_{packet_id}.json"

    ok_existing, _ = validate_review_output(out_json, packet_id, expected_ids)
    if ok_existing and receipt_json.exists():
        return json.loads(receipt_json.read_text(encoding="utf-8"))

    sandbox = Path(f"/tmp/pa_exp12_fable_{packet_id}")
    if sandbox.exists():
        shutil.rmtree(sandbox)
    sandbox.mkdir(parents=True, exist_ok=True)
    shutil.copy2(pkt_path, sandbox / "packet.json")
    shutil.copy2(SCHEMA_PATH, sandbox / "review_schema.json")

    schema_str = SCHEMA_PATH.read_text(encoding="utf-8")
    prompt = build_prompt(packet_id, pkt["n_items"], expected_ids)
    env = {k: v for k, v in os.environ.items() if k not in ("ANTHROPIC_API_KEY", "ANTHROPIC_BASE_URL")}
    env["CLAUDE_CONFIG_DIR"] = os.path.expanduser(profile_dir)

    cmd = [
        "claude",
        "--dangerously-skip-permissions",
        "-p",
        "--model",
        "claude-fable-5-1",
        "--effort",
        "max",
        "--json-schema",
        schema_str,
        "--output-format",
        "json",
        prompt,
    ]
    t0 = time.time()
    print(f"[fable51_max:{profile_label}] starting {packet_id} ({pkt['n_items']} items)...", flush=True)
    proc = subprocess.run(cmd, cwd=str(sandbox), text=True, capture_output=True, env=env, timeout=timeout_s)
    elapsed = round(time.time() - t0, 2)
    raw_envelope_json.write_text(proc.stdout or "", encoding="utf-8")

    verified_models = []
    structured = None
    try:
        env_obj = json.loads(proc.stdout)
        verified_models = list((env_obj.get("modelUsage") or {}).keys())
        structured = env_obj.get("structured_output")
        if structured is None and isinstance(env_obj.get("result"), str):
            structured = json.loads(env_obj["result"])
    except Exception:
        pass
    if structured is not None:
        out_json.write_text(json.dumps(structured, indent=2) + "\n", encoding="utf-8")

    ok, msg = validate_review_output(out_json, packet_id, expected_ids)
    receipt = {
        "seat": "fable51_max",
        "account_profile": f"{profile_label} ({profile_dir})",
        "packet_id": packet_id,
        "n_items": pkt["n_items"],
        "returncode": proc.returncode,
        "elapsed_sec": elapsed,
        "verified_models": verified_models,
        "requested_effort": "max",
        "schema_valid": ok,
        "validation_msg": msg,
        "paid_api_spend_usd": 0.0,
        "stderr_tail": (proc.stderr or "")[-600:],
    }
    receipt_json.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    shutil.rmtree(sandbox, ignore_errors=True)
    print(f"[fable51_max:{profile_label}] finished {packet_id} in {elapsed}s: ok={ok} ({msg}), models={verified_models}", flush=True)
    return receipt


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seat", choices=["astra_ultra", "fable51_max"], required=True)
    ap.add_argument("--packets", default="all")
    ap.add_argument("--concurrency", type=int, default=4)
    ap.add_argument("--preflight-only", action="store_true")
    ap.add_argument("--claude-profile", choices=["vals", "su", "auto"], default="auto")
    args = ap.parse_args()

    RAW_OUT.mkdir(parents=True, exist_ok=True)
    packets = ALL_PACKETS if args.packets == "all" else [x.strip() for x in args.packets.split(",") if x.strip()]

    if args.seat == "astra_ultra":
        results = []
        with cf.ThreadPoolExecutor(max_workers=args.concurrency) as ex:
            futs = {ex.submit(run_astra_packet, p): p for p in packets}
            for fut in cf.as_completed(futs):
                results.append(fut.result())
        summary = {"seat": "astra_ultra", "completed": sum(1 for r in results if r.get("schema_valid")), "total": len(packets), "receipts": results}
        print(json.dumps(summary, indent=2))
        if summary["completed"] != len(packets):
            raise SystemExit(1)
    else:
        probes = []
        chosen = None
        candidates = []
        if args.claude_profile in ("vals", "auto"):
            candidates.append(("~/.claude-vals", "vals-claude"))
        if args.claude_profile in ("su", "auto"):
            candidates.append(("~/.claude-su", "stanford-claude"))
        for pdir, plabel in candidates:
            pr = probe_fable51_profile(pdir, plabel)
            probes.append(pr)
            if pr["ok"] and chosen is None:
                chosen = (pdir, plabel)
        probe_out = RAW_OUT / "fable51_max_preflight_receipt.json"
        probe_out.write_text(json.dumps({"probes": probes, "chosen": chosen}, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({"probes": probes, "chosen": chosen}, indent=2))
        if args.preflight_only or chosen is None:
            return
        results = []
        with cf.ThreadPoolExecutor(max_workers=args.concurrency) as ex:
            futs = {ex.submit(run_fable51_packet, p, chosen[0], chosen[1]): p for p in packets}
            for fut in cf.as_completed(futs):
                results.append(fut.result())
        print(json.dumps({"seat": "fable51_max", "completed": sum(1 for r in results if r.get("schema_valid")), "total": len(packets)}, indent=2))


if __name__ == "__main__":
    main()
