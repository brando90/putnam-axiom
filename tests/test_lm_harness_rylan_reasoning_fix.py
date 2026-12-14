r"""Unit tests for Rylan Schaeffer & Brando Miranda's lm-evaluation-harness math/reasoning fixes.

Covers:
- EleutherAI/lm-evaluation-harness#3210, #3259: preserving \boxed{...} on gold for math_verify
- EleutherAI/lm-evaluation-harness#3210 comment-3193885294: max_gen_toks: 2048 in task YAMLs
- RylanSchaeffer/KoyejoLab-Test-Set-Contam-Generative-Evals@db75c5f2: boxed-required math_verify guard
- <think>...</think> reasoning trace stripping (including raw 4-shot ck800 stutter & unclosed <think>)
- \fbox{...} unwrapping in remove_boxed and score_math_verify
- Upstream EleutherAI/lm-evaluation-harness#4034, #4037, #4039 normalizer/equivalence fixes
- No parser regressions (2=3 vs 3 -> False, 1+ vs 1 -> False)
- Secret scrub verification on src/deepseek_eval.py
"""

import importlib.util
from pathlib import Path
from types import SimpleNamespace

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]

HARNESS_UTILS_PATHS = [
    REPO_ROOT / "src/lm_evaluation_harness/tasks/putnam_axiom/utils.py",
    REPO_ROOT / "src/lm_evaluation_harness/tasks/putnam_axiom_zipfit/utils.py",
    REPO_ROOT / "src/lm_eval_utils.py",
    REPO_ROOT / "experiments/02_frontier_models_original_vs_variations_nov2026/code/pax_utils.py",
]

TASK_YAML_PATHS = [
    REPO_ROOT / "src/lm_evaluation_harness/tasks/putnam_axiom/putnam_axiom_original.yaml",
    REPO_ROOT / "src/lm_evaluation_harness/tasks/putnam_axiom_zipfit/putnam_axiom_zipfit.yaml",
]


def _load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def _load_yaml_ignoring_functions(path: Path) -> dict:
    yaml = pytest.importorskip("yaml")

    class _Loader(yaml.SafeLoader):
        pass

    _Loader.add_constructor(
        "!function", lambda loader, node: f"!function {loader.construct_scalar(node)}"
    )
    with open(path, "r", encoding="utf-8") as f:
        return yaml.load(f, Loader=_Loader)


@pytest.mark.parametrize("yaml_path", TASK_YAML_PATHS, ids=lambda p: p.name)
def test_task_yaml_has_max_gen_toks_and_math_verify(yaml_path: Path):
    cfg = _load_yaml_ignoring_functions(yaml_path)
    assert cfg["generation_kwargs"]["max_gen_toks"] == 2048
    metrics = [m["metric"] for m in cfg["metric_list"]]
    assert "exact_match" in metrics
    assert "math_verify" in metrics
    assert cfg["metadata"]["version"] == 2.0


@pytest.mark.parametrize("mod_path", HARNESS_UTILS_PATHS, ids=lambda p: str(p.relative_to(REPO_ROOT)))
def test_rylan_math_verify_gold_boxed_and_guards(mod_path: Path):
    pytest.importorskip("sympy")
    pytest.importorskip("math_verify")
    mod = _load_module(mod_path, f"mod_{mod_path.stem}_{abs(hash(mod_path))}")

    # #3210 / #3259: \dfrac{9}{7} fails unboxed in math_verify.parse, passes when boxed
    assert mod.score_math_verify(r"Therefore $\boxed{\frac{9}{7}}$.", r"\dfrac{9}{7}") == 1
    assert mod.score_math_verify(r"Therefore $\boxed{\dfrac{9}{7}}$.", r"Solution: $\boxed{\frac{9}{7}}$.") == 1

    # \fbox{...} unwrapping
    assert mod.remove_boxed(r"\fbox{42}") == "42"
    assert mod.score_math_verify(r"Hence \fbox{42}.", r"42") == 1

    # db75c5f2: unboxed bare numbers in prose must NOT score 1 under require_boxed=True
    truncated_prose = "Let us try n = 1, then n = 2, and check 42 next before running out of tokens..."
    assert mod.score_math_verify(truncated_prose, "42", require_boxed=True) == 0
    assert mod.score_math_verify(truncated_prose, "42", require_boxed=False) == 1

    # Explicit Final Answer template still works when unboxed
    explicit = "Final Answer: The final answer is 42. I hope it is correct."
    assert mod.score_math_verify(explicit, "42", require_boxed=True) == 1


@pytest.mark.parametrize("mod_path", HARNESS_UTILS_PATHS, ids=lambda p: str(p.relative_to(REPO_ROOT)))
def test_strip_thinking_trace_modes(mod_path: Path):
    pytest.importorskip("sympy")
    pytest.importorskip("math_verify")
    mod = _load_module(mod_path, f"think_{mod_path.stem}_{abs(hash(mod_path))}")

    # 1. Standard <think>...</think> with wrong intermediate boxed answer
    s1 = r"<think>Maybe \boxed{5}? No, wait.</think> Final Answer: $\boxed{7}$."
    assert mod.score_math_verify(s1, "7") == 1
    assert mod.score_math_verify(s1, "5") == 0

    # 2. Prompt-opened <think> where completion only has </think>
    s2 = r"Let's check 5... no it is 7.</think> The final answer is $\boxed{7}$."
    assert mod.score_math_verify(s2, "7") == 1

    # 3. Raw 4-shot DeepSeek-R1-Distill ck800 stutter (boxed BEFORE </think>, prose after)
    s3 = r"\boxed{9}." + "\n</think>\n\nLet's think step by step."
    assert mod.score_math_verify(s3, "9") == 1

    # 4. Unclosed <think> truncation must not scrape boxed/bare numbers inside reasoning
    s4 = r"<think>Wait, could it be \boxed{9}? Let me keep checking..."
    assert mod.score_math_verify(s4, "9") == 0

    # 5. Unclosed second <think> after an earlier </think> must not score
    s5 = r"<think>first</think><think>Maybe \boxed{9}?"
    assert mod.score_math_verify(s5, "9") == 0
    doc9 = {"answer": "9", "solution": r"$\boxed{9}$"}
    assert mod.process_results(doc9, [s5]) == {"exact_match": 0, "math_verify": 0}

    # 6. Final \fbox after an earlier \boxed must win
    s6 = r"\boxed{5}. Correction: \fbox{7}"
    assert mod.last_boxed_only_string(s6) == r"\fbox{7}"
    assert mod.score_math_verify(s6, "7") == 1
    assert mod.score_math_verify(s6, "5") == 0

    # 7. Contradictory equation \boxed{2=3} rejected, valid equations accepted (including \pm sets)
    doc3 = {"answer": "3", "solution": r"$\boxed{3}$"}
    assert mod.score_math_verify(r"\boxed{2=3}", "3") == 0
    assert mod.process_results(doc3, [r"\boxed{2=3}"]) == {"exact_match": 0, "math_verify": 0}
    assert mod.score_math_verify(r"\boxed{x=3}", "3") == 1
    assert mod.score_math_verify(r"\boxed{1+2=3}", "3") == 1
    assert mod.score_math_verify(r"\boxed{x = \pm \frac{1}{n!}}", r"\boxed{\pm \frac{1}{n!}}") == 1


@pytest.mark.parametrize("mod_path", HARNESS_UTILS_PATHS, ids=lambda p: str(p.relative_to(REPO_ROOT)))
def test_upstream_normalizer_and_equiv_fixes(mod_path: Path):
    pytest.importorskip("sympy")
    mod = _load_module(mod_path, f"norm_{mod_path.stem}_{abs(hash(mod_path))}")

    # #4037: \left preserved (not corrupted to \le), standalone unit stripped, \sqrt[3]{2} preserved
    assert mod.normalize_final_answer(r"\left(x+1\right)") == r"\left(x+1\right)"
    assert mod.normalize_final_answer_minerva(r"\left(x+1\right)") == r"\le(x+1\right)"
    assert mod.normalize_final_answer("5 ft") == "5"
    assert mod.normalize_final_answer(r"\sqrt[3]{2}") == r"\sqrt[3]{2}"
    assert mod.normalize_final_answer_minerva(r"\sqrt[3]{2}") == r"\sqrt{[}3]{2}"

    # #4039: thousands comma stripped, coordinate/set list preserved
    assert mod.normalize_final_answer("100,000") == "100000"
    assert mod.normalize_final_answer("1,2") == "1,2"
    assert mod.normalize_final_answer_minerva("1,2") == "12"

    # #4034: string identity fast-path for non-empty valid strings
    assert mod.is_equiv("(1,2)", "(1,2)") is True
    assert mod.is_equiv("[invalidanswer]", "[invalidanswer]") is False
    assert mod.is_equiv("", "") is False

    # Guard against 71862a1-style parser regressions
    assert mod.is_equiv("2=3", "3") is False
    assert mod.is_equiv("1+", "1") is False


def test_process_results_supports_strings_and_vllm_outputs():
    pytest.importorskip("sympy")
    pytest.importorskip("math_verify")
    pax_mod = _load_module(HARNESS_UTILS_PATHS[0], "pax_utils_proc")
    lm_mod = _load_module(HARNESS_UTILS_PATHS[2], "lm_eval_utils_proc")

    doc = {"answer": r"\frac{9}{7}", "solution": r"Thus $\boxed{\dfrac{9}{7}}$."}
    res_str = pax_mod.process_results(doc, [r"<think>check</think> $\boxed{\frac{9}{7}}$"])
    assert res_str == {"exact_match": 1, "math_verify": 1}

    vllm_out = SimpleNamespace(outputs=[SimpleNamespace(text=r"<think>check</think> $\boxed{\frac{9}{7}}$")])
    res_vllm = lm_mod.process_results(doc, [vllm_out])
    assert res_vllm == {"exact_match": 1, "math_verify": 1}


def test_src_util_parity():
    pytest.importorskip("sympy")
    pytest.importorskip("math_verify")
    util_mod = _load_module(REPO_ROOT / "src/util.py", "src_util_parity")
    assert util_mod.remove_boxed(r"\fbox{12}") == "12"
    assert util_mod.normalize_final_answer(r"\left(x\right)") == r"\left(x\right)"
    assert util_mod.normalize_final_answer(r"\sqrt[3]{2}") == r"\sqrt[3]{2}"
    assert util_mod.normalize_final_answer("1,2") == "1,2"
    assert util_mod.score_math_verify(r"<think>x</think>\boxed{\frac{9}{7}}", r"\dfrac{9}{7}") == 1


def test_process_results_raises_when_math_verify_missing(monkeypatch):
    pytest.importorskip("sympy")
    mod = _load_module(HARNESS_UTILS_PATHS[0], "pax_utils_missing_mv")
    monkeypatch.setattr(mod, "_HAS_MATH_VERIFY", False)
    doc = {"answer": "7", "solution": r"$\boxed{7}$"}
    with pytest.raises(ImportError):
        mod.process_results(doc, [r"$\boxed{7}$"])


def test_src_eval_scripts_have_no_hardcoded_keys():
    import re

    pat = re.compile(r"(?:sk-[A-Za-z0-9_-]{12,}|hf_[A-Za-z0-9]{16,}|AIza[0-9A-Za-z_-]{20,}|sk-ant-[A-Za-z0-9_-]{12,})")
    for py_path in sorted((REPO_ROOT / "src").glob("*.py")):
        text = py_path.read_text(encoding="utf-8")
        assert not pat.search(text), f"Hardcoded credential pattern in {py_path.name}"
    assert 'os.environ["DEEPSEEK_API_KEY"]' in (REPO_ROOT / "src/deepseek_eval.py").read_text(encoding="utf-8")
    assert 'os.environ["OPENAI_API_KEY"]' in (REPO_ROOT / "src/api_eval.py").read_text(encoding="utf-8")
    assert 'os.environ["ANTHROPIC_API_KEY"]' in (REPO_ROOT / "src/claude_eval.py").read_text(encoding="utf-8")
    assert 'os.environ["DEEPSEEK_API_KEY"]' in (REPO_ROOT / "src/hf_eval.py").read_text(encoding="utf-8")
