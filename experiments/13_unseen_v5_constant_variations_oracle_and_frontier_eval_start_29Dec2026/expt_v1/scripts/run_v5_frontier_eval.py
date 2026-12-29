#!/usr/bin/env python3
"""Single-call, no-tool frontier evaluation runner for Experiment 13
(23 clean-Original vs. 23 unseen oracle-verified Variations_v5 pairs = 46 tasks/model).

Models & Routes ($0.00 paid API spend; all paid API keys stripped from env):
  - claude_opus55_high  : claude-opus-5-5 (effort=high) via vals-claude (~/.claude-vals, --tools "")
  - gpt6_astra_high     : gpt-6-astra (effort=high) via personal-codex (~/.codex, empty /tmp dir, turn_context verified)
  - gemini4_carbon_high : gemini-4-carbon-high (effort=high) via agy (empty read-only /tmp dir, num_turns==1 verified)

Resumable JSONL output per model under expt_v1/results/raw_outputs/<model>.jsonl.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import glob
import json
import os
import stat
import subprocess
import tempfile
import threading
import time
from pathlib import Path

EXP_DIR = Path(__file__).resolve().parents[2]
REPO = EXP_DIR.parents[1]
DATA_DIR = EXP_DIR / "expt_v1/data"
OUT_DIR = EXP_DIR / "expt_v1/results/raw_outputs"
FEWSHOT_PATH = REPO / "experiments/02_frontier_models_original_vs_variations_nov2026/data/fewshot.json"
TASKS_PATH = DATA_DIR / "tasks_46_v5_candidate.jsonl"

DESC = (
    "Given a mathematics question, compose a detailed solution. Simplify your answer as much as possible. "
    "Always give the final answer inside a \\boxed{answer}. Give your answer in the format: \n"
    "Final Answer: The final answer is $\\boxed{answer}$. I hope it is correct. Here are some examples:"
)
NO_TOOL_PREFIX = "Answer directly in a single response with no tool calls, file reads, or shell commands.\n\n"

STRIP_KEYS = ("ANTHROPIC_API_KEY", "ANTHROPIC_BASE_URL", "OPENAI_API_KEY", "OPENAI_BASE_URL", "CODEX_API_KEY", "GEMINI_API_KEY")


def clean_env(extra: dict[str, str] | None = None) -> dict[str, str]:
    env = {k: v for k, v in os.environ.items() if k not in STRIP_KEYS}
    if extra:
        env.update(extra)
    return env


def build_prompt(problem: str, fs_text: str, add_no_tool_prefix: bool = False) -> str:
    base = DESC + "\n\n" + fs_text + "\n\nProblem:\n" + problem + "\n\nSolution:"
    return (NO_TOOL_PREFIX + base) if add_no_tool_prefix else base


def load_fewshot_text() -> str:
    fs = json.loads(FEWSHOT_PATH.read_text(encoding="utf-8"))
    return "\n\n".join("Problem:\n" + e["problem"] + "\n\nSolution: " + e["solution"] for e in fs)


def extract_codex_rollout(thread_id: str | None) -> dict:
    meta = {"thread_id": thread_id, "verified_model": None, "verified_effort": None}
    if not thread_id:
        return meta
    matches = glob.glob(os.path.expanduser(f"~/.codex/sessions/*/*/*/*{thread_id}*.jsonl"))
    if matches:
        with open(matches[0], encoding="utf-8") as f:
            for line in f:
                try:
                    d = json.loads(line)
                except Exception:
                    continue
                if d.get("type") == "turn_context":
                    p = d.get("payload", {})
                    meta["verified_model"] = p.get("model")
                    meta["verified_effort"] = p.get("effort")
    return meta


def call_claude_opus55_high(prompt: str, timeout_s: int = 420) -> dict:
    env = clean_env({"CLAUDE_CONFIG_DIR": os.path.expanduser("~/.claude-vals")})
    cmd = [
        "claude",
        "--dangerously-skip-permissions",
        "-p",
        "--model",
        "claude-opus-5-5",
        "--effort",
        "high",
        "--tools",
        "",
        "--no-session-persistence",
        "--output-format",
        "json",
        "--system-prompt",
        "You are a helpful mathematics assistant.",
    ]
    t0 = time.time()
    p = subprocess.run(cmd, input=prompt, text=True, capture_output=True, env=env, timeout=timeout_s, cwd="/tmp")
    elapsed = round(time.time() - t0, 2)
    out = p.stdout or ""
    j = json.loads(out[out.find("{"):]) if "{" in out else {}
    ok = (p.returncode == 0) and bool(j) and not j.get("is_error") and bool(j.get("result"))
    u = j.get("usage") or {}
    return {
        "ok": ok,
        "text": j.get("result", "") if ok else "",
        "elapsed_sec": elapsed,
        "verified_models": sorted((j.get("modelUsage") or {}).keys()),
        "verified_effort": "high",
        "account": "vals-claude (~/.claude-vals)",
        "num_turns": j.get("num_turns"),
        "tool_calls": 0,
        "usage": {
            "input": (u.get("input_tokens") or 0) + (u.get("cache_creation_input_tokens") or 0) + (u.get("cache_read_input_tokens") or 0),
            "output": u.get("output_tokens"),
            "thinking": (u.get("output_tokens_details") or {}).get("thinking_tokens"),
        },
        "error": None if ok else (str(j.get("result") or p.stderr or out)[:300]),
        "paid_api_spend_usd": 0.0,
    }


def call_gpt6_astra_high(prompt: str, empty_dir: Path, timeout_s: int = 600) -> dict:
    env = clean_env()
    with tempfile.NamedTemporaryFile(prefix="pa_e13_codex_", suffix=".txt", delete=False) as tf:
        out_path = Path(tf.name)
    cmd = [
        "codex",
        "exec",
        "--dangerously-bypass-approvals-and-sandbox",
        "--skip-git-repo-check",
        "-C",
        str(empty_dir),
        "-m",
        "gpt-6-astra",
        "-c",
        'model_reasoning_effort="high"',
        "--json",
        "-o",
        str(out_path),
        "-",
    ]
    t0 = time.time()
    try:
        p = subprocess.run(cmd, input=prompt, text=True, capture_output=True, env=env, timeout=timeout_s)
        elapsed = round(time.time() - t0, 2)
        text = out_path.read_text(encoding="utf-8") if out_path.exists() else ""
    finally:
        out_path.unlink(missing_ok=True)

    thread_id = None
    usage = None
    tool_events = 0
    for line in (p.stdout or "").splitlines():
        if not line.startswith("{"):
            continue
        try:
            ev = json.loads(line)
        except Exception:
            continue
        et = ev.get("type", "")
        if et == "thread.started":
            thread_id = ev.get("thread_id")
        elif et == "turn.completed":
            usage = ev.get("usage")
        elif et == "item.completed":
            item_t = (ev.get("item") or {}).get("type", "")
            if item_t in ("command_execution", "mcp_tool_call", "web_search", "file_change"):
                tool_events += 1

    roll = extract_codex_rollout(thread_id)
    ok = (p.returncode == 0) and bool(text.strip()) and (tool_events == 0)
    return {
        "ok": ok,
        "text": text if ok else "",
        "elapsed_sec": elapsed,
        "verified_models": [roll["verified_model"]] if roll["verified_model"] else [],
        "verified_effort": roll["verified_effort"],
        "account": "personal-codex (~/.codex)",
        "thread_id": thread_id,
        "num_turns": 1 if ok else None,
        "tool_calls": tool_events,
        "usage": usage,
        "error": None if ok else (f"tool_events={tool_events} " if tool_events else "") + ((p.stderr or p.stdout or "")[-300:]),
        "paid_api_spend_usd": 0.0,
    }


def call_gemini4_carbon_high(prompt: str, empty_ro_dir: Path, timeout_s: int = 600) -> dict:
    env = clean_env()
    cmd = [
        "agy",
        "--disable-slash-commands",
        "--model",
        "gemini-4-carbon-high",
        "--effort",
        "high",
        "--output-format",
        "json",
        "--print-timeout",
        f"{timeout_s}s",
        "-p",
        prompt,
    ]
    t0 = time.time()
    p = subprocess.run(cmd, stdin=subprocess.DEVNULL, text=True, capture_output=True, env=env, timeout=timeout_s + 30, cwd=str(empty_ro_dir))
    elapsed = round(time.time() - t0, 2)
    out = (p.stdout or "").strip()
    j = {}
    if "{" in out:
        try:
            j = json.loads(out[out.find("{"):])
        except Exception:
            pass
    text = j.get("result") or j.get("response") or j.get("text") or (out if not j else "")
    num_turns = j.get("num_turns")
    is_err = bool(j.get("is_error"))
    # Fail closed on missing num_turns or missing model identity (Codex QA M5)
    turn_ok = (num_turns == 1)
    reported_model = j.get("model")
    ok = (p.returncode == 0) and (not is_err) and bool(str(text).strip()) and turn_ok and bool(reported_model)
    return {
        "ok": ok,
        "text": str(text) if ok else "",
        "elapsed_sec": elapsed,
        "verified_models": [reported_model] if reported_model else [],
        "verified_effort": "high",
        "account": "personal-google-agy (agy)",
        "num_turns": num_turns,
        "tool_calls": 0 if turn_ok else max(1, (num_turns or 2) - 1),
        "usage": j.get("usage"),
        "error": None if ok else (f"num_turns={num_turns} " if not turn_ok else "") + ((p.stderr or out)[-300:]),
        "paid_api_spend_usd": 0.0,
    }


def run_model(model_slug: str, tasks: list[dict], fs_text: str, concurrency: int) -> dict:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out_jsonl = OUT_DIR / f"{model_slug}.jsonl"
    done_keys = set()
    if out_jsonl.exists():
        for line in out_jsonl.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            try:
                r = json.loads(line)
                if r.get("ok"):
                    done_keys.add(r["key"])
            except Exception:
                continue

    todo = [t for t in tasks if t["key"] not in done_keys]
    print(f"[{model_slug}] total={len(tasks)}, done={len(done_keys)}, todo={len(todo)}", flush=True)
    if not todo:
        return {"model_slug": model_slug, "done": len(done_keys), "total": len(tasks), "newly_ok": 0, "newly_fail": 0}

    empty_codex = Path("/tmp/pa_exp13_empty_codex")
    empty_agy = Path("/tmp/pa_exp13_empty_agy")
    empty_codex.mkdir(parents=True, exist_ok=True)
    if empty_agy.exists():
        os.chmod(empty_agy, 0o755)
    empty_agy.mkdir(parents=True, exist_ok=True)
    os.chmod(empty_agy, stat.S_IRUSR | stat.S_IXUSR | stat.S_IRGRP | stat.S_IXGRP | stat.S_IROTH | stat.S_IXOTH)

    lock = threading.Lock()
    counts = {"ok": 0, "fail": 0}

    def _run_one(task: dict):
        add_prefix = model_slug in ("gpt6_astra_high", "gemini4_carbon_high")
        prompt = build_prompt(task["problem"], fs_text, add_no_tool_prefix=add_prefix)
        res = None
        for attempt in range(2):
            try:
                if model_slug == "claude_opus55_high":
                    res = call_claude_opus55_high(prompt)
                elif model_slug == "gpt6_astra_high":
                    res = call_gpt6_astra_high(prompt, empty_codex)
                elif model_slug == "gemini4_carbon_high":
                    res = call_gemini4_carbon_high(prompt, empty_agy)
                else:
                    raise ValueError(model_slug)
            except Exception as e:
                res = {"ok": False, "text": "", "elapsed_sec": 0.0, "error": str(e)[:300], "paid_api_spend_usd": 0.0}
            if res["ok"]:
                break
            time.sleep(3)

        rec = {
            "model_slug": model_slug,
            "key": task["key"],
            "pair_id": task["pair_id"],
            "set": task["set"],
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            **res,
        }
        with lock:
            with open(out_jsonl, "a", encoding="utf-8") as fh:
                fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
                fh.flush()
            if rec["ok"]:
                counts["ok"] += 1
            else:
                counts["fail"] += 1
            print(
                f"[{model_slug}] {counts['ok'] + counts['fail']}/{len(todo)} {task['key']} ok={rec['ok']} ({rec['elapsed_sec']}s)",
                flush=True,
            )

    with cf.ThreadPoolExecutor(max_workers=concurrency) as ex:
        list(ex.map(_run_one, todo))

    return {"model_slug": model_slug, "done": len(done_keys) + counts["ok"], "total": len(tasks), "newly_ok": counts["ok"], "newly_fail": counts["fail"]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", default="all", help="comma-separated list or 'all'")
    ap.add_argument("--concurrency", type=int, default=4)
    ap.add_argument("--parallel-models", action="store_true", help="run all selected models concurrently")
    args = ap.parse_args()

    all_models = ["claude_opus55_high", "gpt6_astra_high", "gemini4_carbon_high"]
    models = all_models if args.models == "all" else [m.strip() for m in args.models.split(",") if m.strip()]
    tasks = [json.loads(l) for l in TASKS_PATH.read_text(encoding="utf-8").splitlines() if l.strip()]
    fs_text = load_fewshot_text()

    if args.parallel_models and len(models) > 1:
        with cf.ThreadPoolExecutor(max_workers=len(models)) as ex:
            results = list(ex.map(lambda m: run_model(m, tasks, fs_text, args.concurrency), models))
    else:
        results = [run_model(m, tasks, fs_text, args.concurrency) for m in models]

    print(json.dumps({"results": results}, indent=2), flush=True)


if __name__ == "__main__":
    main()
