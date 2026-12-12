r"""Regression tests for Rylan Schaeffer & Brando Miranda's lm-evaluation-harness math/reasoning fixes.

Covers:
1. Task YAML inheritance, `!function` references, `max_gen_toks == 2048` (fixing the 256-token default
   truncation from EleutherAI/lm-evaluation-harness#3210#issuecomment-3193885294), and `math_verify` metric.
2. `<think>...</think>` reasoning-trace stripping (closed blocks, truncated unclosed `<think>`, chat-template
   prompt-opened `<think>` ending with `</think>`, and raw 4-shot DeepSeek-R1-Distill `ck800` completions).
3. `math_verify` gold-boxing fix (`EleutherAI/lm-evaluation-harness#3210`, `#3259`) and candidate boxed-required
   guard against bare-number false positives on truncated reasoning traces
   (`RylanSchaeffer/KoyejoLab-Test-Set-Contam-Generative-Evals` `db75c5f2`).
4. `\fbox{...}` unwrapping and upstream `#4037` (indexed `\sqrt[n]{x}`) + `#4039` (bare digit tuple comma) sync.
"""

from __future__ import annotations

import ast
import importlib.util
import pathlib
import re
import sys
import types

import pytest
import yaml


ROOT = pathlib.Path(__file__).resolve().parents[1]
TASKS_ROOT = ROOT / "src/lm_evaluation_harness/tasks"


def _load_module(name: str, rel_path: str):
    sys.modules.setdefault("datasets", types.SimpleNamespace(Dataset=object))
    sys.modules.setdefault("lm_eval", types.SimpleNamespace())
    sys.modules.setdefault("lm_eval.utils", types.SimpleNamespace(eval_logger=None))
    sys.modules.setdefault("lm_eval.tasks", types.SimpleNamespace())
    sys.modules.setdefault("lm_eval.tasks.minerva_math", types.SimpleNamespace())
    sys.modules.setdefault("lm_eval.tasks.minerva_math.utils", types.SimpleNamespace())
    spec = importlib.util.spec_from_file_location(name, ROOT / rel_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


PA_UTILS = _load_module("pa_task_utils", "src/lm_evaluation_harness/tasks/putnam_axiom/utils.py")
ZIPFIT_UTILS = _load_module(
    "pa_zipfit_utils", "src/lm_evaluation_harness/tasks/putnam_axiom_zipfit/utils.py"
)
LM_EVAL_UTILS = _load_module("pa_lm_eval_utils", "src/lm_eval_utils.py")


class _FunctionRef(str):
    pass


class _TaskLoader(yaml.SafeLoader):
    pass


_TaskLoader.add_constructor(
    "!function", lambda loader, node: _FunctionRef(loader.construct_scalar(node))
)


def _iter_func_refs(val):
    if isinstance(val, _FunctionRef):
        yield val
    elif isinstance(val, dict):
        for v in val.values():
            yield from _iter_func_refs(v)
    elif isinstance(val, list):
        for v in val:
            yield from _iter_func_refs(v)


def _resolve_yaml(path: pathlib.Path, raw_configs: dict) -> dict:
    cfg = raw_configs[path]
    merged: dict = {}
    includes = cfg.get("include", [])
    if isinstance(includes, str):
        includes = [includes]
    for inc in includes:
        merged.update(_resolve_yaml((path.parent / inc).resolve(), raw_configs))
    merged.update({k: v for k, v in cfg.items() if k != "include"})
    return merged


def test_task_yamls_resolve_with_max_gen_toks_and_math_verify():
    yaml_paths = sorted(set(TASKS_ROOT.rglob("*.yaml")) | set(TASKS_ROOT.rglob("*.yml")))
    assert len(yaml_paths) == 8

    # Check every sibling utils.py parses cleanly and collect defined function names.
    func_defs = {}
    for util_path in sorted({p.parent / "utils.py" for p in yaml_paths}):
        tree = ast.parse(util_path.read_text(encoding="utf-8"), filename=str(util_path))
        func_defs[util_path] = {
            n.name for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
        }

    raw_configs = {}
    for p in yaml_paths:
        cfg = yaml.load(p.read_text(encoding="utf-8"), Loader=_TaskLoader)
        assert isinstance(cfg, dict)
        raw_configs[p] = cfg
        for ref in _iter_func_refs(cfg):
            m = re.fullmatch(r"utils\.([A-Za-z_]\w*)", ref)
            assert m and m.group(1) in func_defs[p.parent / "utils.py"], (p, ref)

    seen_names = set()
    for p in yaml_paths:
        resolved = _resolve_yaml(p, raw_configs)
        name = resolved["task"]
        assert name not in seen_names
        seen_names.add(name)
        assert resolved["generation_kwargs"]["max_gen_toks"] == 2048, name
        metrics = {m["metric"] for m in resolved["metric_list"]}
        assert {"exact_match", "math_verify"}.issubset(metrics), (name, metrics)
        assert resolved["metadata"]["version"] == 2.0, name


def test_strip_thinking_trace_handles_reasoning_and_raw_4shot():
    s = PA_UTILS.strip_thinking_trace
    # Closed <think>...</think> strips tentative answer inside thoughts.
    closed = "<think>Tentative wrong answer \\boxed{999}</think>\nFinal derivation gives \\boxed{42}."
    assert "\\boxed{999}" not in s(closed)
    assert PA_UTILS.ground_truth_boxed_answer(s(closed)) == "42"

    # Unclosed <think> (truncated mid-thought) returns empty string.
    unclosed = "<think>Suppose the answer is \\boxed{42}, wait let us check n=3..."
    assert s(unclosed) == ""

    # Chat-template prompt-opened <think> (only </think> in completion).
    prompt_opened = "Tentative \\boxed{999}</think>\nTherefore \\boxed{42}."
    assert "\\boxed{999}" not in s(prompt_opened)
    assert PA_UTILS.ground_truth_boxed_answer(s(prompt_opened)) == "42"

    # Raw 4-shot DeepSeek-R1-Distill ck800 completion: boxed before stray </think> stutter.
    ck800 = "Let's think step by step. ... s $\\boxed{9}$.\n</think>\n\nLet's think step by step."
    assert PA_UTILS.ground_truth_boxed_answer(s(ck800)) == "9"


def test_fbox_unwrapping_and_upstream_4037_4039_normalizer_fixes():
    for mod in (PA_UTILS, ZIPFIT_UTILS, LM_EVAL_UTILS):
        assert mod.remove_boxed("\\fbox{42}") == "42"
        assert mod.ground_truth_boxed_answer("Thus \\fbox{42}.") == "42"

        # #4037: indexed roots survive normalize_final_answer.
        assert mod.normalize_final_answer("\\sqrt[3]{8}") == "\\sqrt[3]{8}"
        assert mod.normalize_final_answer("\\sqrt[3]2") == "\\sqrt[3]{2}"
        assert mod.is_equiv(mod.normalize_final_answer("\\sqrt[3]{8}"), mod.normalize_final_answer("2"))
        assert mod.normalize_final_answer("\\sqrt2") == "\\sqrt{2}"

        # #4039: bare digit tuples are not fused, true thousands separators still strip.
        assert mod.normalize_final_answer("0, 1") == "0,1"
        assert mod.normalize_final_answer("5, 5, 5, 5") == "5,5,5,5"
        assert mod.is_equiv(
            mod.normalize_final_answer("5, 5, 5, 5"),
            mod.normalize_final_answer("(5, 5, 5, 5)"),
        )
        assert mod.normalize_final_answer("100,000") == "100000"
        assert mod.normalize_final_answer("-1,234,567") == "-1234567"


def test_math_verify_rylan_fix_and_reasoning_guards():
    mv = pytest.importorskip("math_verify")

    # Reproduce the pre-#3259 bug: unboxed \dfrac{9}{7} fails math_verify.parse().
    assert mv.parse("\\dfrac{9}{7}") == []

    # Post-fix: process_results keeps \boxed{...} intact and scores verbatim & equivalent answers as 1.
    sol = "Solving gives $1 + \\dfrac{2}{7} = \\boxed{\\dfrac{9}{7}}$."
    doc = {
        "solution": sol,
        "answer": PA_UTILS.normalize_final_answer(
            PA_UTILS.remove_boxed(PA_UTILS.last_boxed_only_string(sol))
        ),
    }

    for mod in (PA_UTILS, ZIPFIT_UTILS, LM_EVAL_UTILS):
        assert mod.process_results(doc, [sol]) == {"exact_match": 1, "math_verify": 1}
        assert mod.process_results(doc, ["Thus \\boxed{9/7}."]) == {"exact_match": 1, "math_verify": 1}
        assert mod.process_results(doc, ["Thus \\boxed{1 + \\frac{2}{7}}."]) == {
            "exact_match": 1,
            "math_verify": 1,
        }
        assert mod.process_results(doc, ["Thus \\boxed{\\frac{8}{7}}."]) == {
            "exact_match": 0,
            "math_verify": 0,
        }
        # Explicit Minerva template fallback works.
        assert mod.process_results(
            doc, ["Final Answer: The final answer is $\\frac{9}{7}$. I hope it is correct."]
        ) == {"exact_match": 1, "math_verify": 1}

    # db75c5f2 guard: truncated/unboxed reasoning trace containing bare number 42 must NOT score 1.
    doc42 = {"solution": "Therefore the answer is $\\boxed{42}$.", "answer": "42"}
    truncated = "Let's think step by step. For k=1 we get 42, now consider k=2..."
    assert PA_UTILS.process_results(doc42, [truncated]) == {"exact_match": 0, "math_verify": 0}

    # Reasoning <think>...</think> cases end-to-end through process_results.
    assert PA_UTILS.process_results(
        doc42, ["<think>Maybe \\boxed{999}?</think>\nTherefore \\boxed{42}."]
    ) == {"exact_match": 1, "math_verify": 1}
    assert PA_UTILS.process_results(
        doc42, ["<think>Suppose the answer is \\boxed{42}, wait let us check n=3..."]
    ) == {"exact_match": 0, "math_verify": 0}
    assert PA_UTILS.process_results(
        doc42, ["Tentative \\boxed{999}</think>\nTherefore \\boxed{42}."]
    ) == {"exact_match": 1, "math_verify": 1}

    doc9 = {"solution": "The integer part is $\\boxed{9}$.", "answer": "9"}
    ck800 = "Let's think step by step. ... s $\\boxed{9}$.\n</think>\n\nLet's think step by step."
    assert PA_UTILS.process_results(doc9, [ck800]) == {"exact_match": 1, "math_verify": 1}

    # \fbox{42} end-to-end.
    assert PA_UTILS.process_results(doc42, ["Thus \\fbox{42}."]) == {
        "exact_match": 1,
        "math_verify": 1,
    }


def test_math_verify_representative_putnam_latex_gold_self_check():
    pytest.importorskip("math_verify")
    samples = [
        "\\boxed{\\dfrac{9}{7}}",
        "\\boxed{\\frac{1}{n}\\binom{2n-2}{n-1}}",
        "\\boxed{\\sqrt[3]{8}}",
        "\\boxed{2^{5167} \\cdot \\left(\\frac{2018}{2048}\\right)^{1221}}",
        "\\boxed{(5, 5, 5, 5)}",
        "\\boxed{\\frac{\\pi^2}{6}}",
    ]
    for s in samples:
        assert PA_UTILS.score_math_verify(f"Solution: {s}", f"Answer: {s}") == 1
