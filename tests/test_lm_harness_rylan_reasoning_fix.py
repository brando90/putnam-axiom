r"""Unit tests for Rylan Schaeffer & Brando Miranda's lm-evaluation-harness math/reasoning fixes.

Covers:
- EleutherAI/lm-evaluation-harness#3210, #3259: preserving \boxed{...} on gold for math_verify
- EleutherAI/lm-evaluation-harness#3210 comment-3193885294: max_gen_toks: 2048 in task YAMLs
- RylanSchaeffer/KoyejoLab-Test-Set-Contam-Generative-Evals@db75c5f2: boxed-required math_verify guard
- <think>...</think> reasoning trace stripping without resurrecting rejected guesses
- \fbox{...} / \fbox {7} / \boxed\frac{1}{2} / escaped \{...\} / trailing prose \boxed handling
- Upstream EleutherAI/lm-evaluation-harness#4034, #4037, #4039 normalizer/equivalence fixes
  (including multi-word units, comma-separated list/tuple checking, and trailing malformed-operator guards)
- Valid chained equalities vs. contradictory equations/chains
- Thread-safe SIGALRM timeout restoration
- Frozen Experiment 02 pax_utils.py preservation
- Recursive credential scan across src/, tests/, and experiments/07_*/
"""

import importlib.util
import re
import signal
import threading
from pathlib import Path
from types import SimpleNamespace

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]

HARNESS_UTILS_PATHS = [
    REPO_ROOT / "src/lm_evaluation_harness/tasks/putnam_axiom/utils.py",
    REPO_ROOT / "src/lm_evaluation_harness/tasks/putnam_axiom_zipfit/utils.py",
    REPO_ROOT / "src/lm_eval_utils.py",
    REPO_ROOT / "src/util.py",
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

    # 1947_11 lossy unit-stripping regression check (NormalizationConfig(units=False))
    assert mod.score_math_verify(r"\boxed{a + b + q + d}", r"\boxed{a + b + c + d}") == 0
    assert mod.score_math_verify(r"\boxed{a+b+c+d}", r"\boxed{a + b + c + d}") == 1

    # Explicit Final Answer / The answer is templates work across all 4 modules (including src/util.py)
    assert mod.score_math_verify("Final Answer: The final answer is 42. I hope it is correct.", "42") == 1
    assert mod.score_math_verify("Final Answer: The final answer is 42", "42") == 1
    assert mod.score_math_verify("The answer is: 42", "42") == 1


@pytest.mark.parametrize("mod_path", HARNESS_UTILS_PATHS, ids=lambda p: str(p.relative_to(REPO_ROOT)))
def test_strip_thinking_trace_and_boxed_edge_cases(mod_path: Path):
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

    # 3. Raw 4-shot DeepSeek-R1-Distill ck800 answer-first stutter (boxed BEFORE </think>, prose after)
    s3 = r"\boxed{9}." + "\n</think>\n\nLet's think step by step."
    assert mod.score_math_verify(s3, "9") == 1

    # 4. Prompt-opened reasoning with rejected guess MUST NOT resurrect pre-</think> guess
    s_rej1 = r"Maybe \boxed{5}? No, that is wrong.</think>I cannot solve this problem."
    s_rej2 = r"Wait, could it be \boxed{5}? No, redo: the answer is 7.</think> Therefore the answer is 7."
    s_rej3 = r"Maybe \boxed{5}?</think><think>No, wait, 5 is wrong..."
    s_rej4 = r"\boxed{5}. No, that is wrong.</think>I cannot solve this problem."
    s_rej5 = r"\boxed{5} might work? Wait, for n=2 it fails!</think>I could not solve this."
    for s_rej in (s_rej1, s_rej2, s_rej3, s_rej4, s_rej5):
        assert mod.score_math_verify(s_rej, "5") == 0

    # 4b. Interleaved <think>...</think> verification block MUST NOT wipe earlier valid boxed answer
    s_interleaved = "<think>step 1</think>\nThus $\\boxed{9}$.\n<think>double check: 3*3=9, ok.</think>\nVerified."
    assert mod.score_math_verify(s_interleaved, "9") == 1
    if hasattr(mod, "process_results"):
        assert mod.process_results({"answer": "9", "solution": r"$\boxed{9}$"}, [s_interleaved]) == {"exact_match": 1, "math_verify": 1}

    # 5. Unclosed <think> and unclosed second <think> after earlier </think>
    assert mod.score_math_verify(r"<think>Wait, could it be \boxed{9}? Let me keep checking...", "9") == 0
    s_unclosed2 = r"<think>first</think><think>Maybe \boxed{9}?"
    assert mod.score_math_verify(s_unclosed2, "9") == 0
    if hasattr(mod, "process_results"):
        doc9 = {"answer": "9", "solution": r"$\boxed{9}$"}
        assert mod.process_results(doc9, [s_unclosed2]) == {"exact_match": 0, "math_verify": 0}
        assert mod.process_results({"answer": "5", "solution": r"$\boxed{5}$"}, [s_rej1]) == {"exact_match": 0, "math_verify": 0}

    # 6. Final \fbox / \fbox {7} / newline \boxed\n{7} / trailing prose \boxed / \boxed\frac / escaped \{
    assert mod.last_boxed_only_string(r"\boxed{5}. Correction: \fbox{7}") == r"\fbox{7}"
    assert mod.last_boxed_only_string(r"\boxed{5} Correction: \fbox {7}") == r"\fbox{7}"
    assert mod.last_boxed_only_string("\\boxed{5}\n\\boxed\n{7}") == r"\boxed{7}"
    assert mod.last_boxed_only_string(r"\boxed{7}. Always put your answer in \boxed format.") == r"\boxed{7}"
    assert mod.last_boxed_only_string(r"Final Answer: $\boxed{42}$. Use \boxed -style formatting.") == r"\boxed{42}"
    assert mod.last_boxed_only_string(r"$\boxed{42}$, where \boxed a denotes boxing.") == r"\boxed{42}"
    assert mod.last_boxed_only_string(r"\boxed{5}. Correction: \boxed{7") is None
    assert mod.last_boxed_only_string(r"The answer is $\boxed 5!$") == r"\boxed 5!"
    assert mod.last_boxed_only_string(r"The answer is $\boxed (x+1)$") == r"\boxed (x+1)"
    assert mod.last_boxed_only_string(r"The answer is $\boxed \pi/2$") == r"\boxed{\pi/2}"
    assert mod.last_boxed_only_string(r"The answer is $\boxed \sin(x)$") == r"\boxed{\sin(x)}"
    assert mod.last_boxed_only_string(r"The answer is \boxed\frac{1}{2}.") == r"\boxed{\frac{1}{2}}"
    assert mod.last_boxed_only_string(r"Thus $A = \boxed 12^\circ$.") == r"\boxed 12^\circ"
    escaped_box = r"\boxed{\left\{ \begin{array}{ll} 1 & x>0 \\ 0 & x\le 0 \end{array} \right.}"
    assert mod.last_boxed_only_string(escaped_box) == escaped_box
    assert mod.score_math_verify(r"\boxed{5} Correction: \fbox {7}", "7") == 1
    assert mod.score_math_verify(r"\boxed{5} Correction: \fbox {7}", "5") == 0
    assert mod.score_math_verify(r"The answer is \boxed\frac{1}{2}.", r"\frac{1}{2}") == 1


@pytest.mark.parametrize("mod_path", HARNESS_UTILS_PATHS, ids=lambda p: str(p.relative_to(REPO_ROOT)))
def test_chained_vs_contradictory_equalities(mod_path: Path):
    pytest.importorskip("sympy")
    pytest.importorskip("math_verify")
    mod = _load_module(mod_path, f"eq_{mod_path.stem}_{abs(hash(mod_path))}")

    # Valid chained equalities must pass BOTH exact_match and math_verify
    for cand, gold in [
        (r"\boxed{x = \frac{1}{2} = 0.5}", r"\frac{1}{2}"),
        (r"\boxed{0.1 + 0.2 = 0.3}", "0.3"),
        (r"\boxed{S = 1 + 2 = 3}", "3"),
        (r"\boxed{S = a + 1 = 3}", "3"),
        (r"\boxed{a = b = 1}", "1"),
        (r"\boxed{2^3 = 4 + 4 = 8}", "8"),
        (r"\boxed{x = 1, x = 2}", r"1, 2"),
        (r"\boxed{x = 1, y = 2}", r"1, 2"),
        (r"\boxed{x = \pm \frac{1}{n!}}", r"\pm \frac{1}{n!}"),
    ]:
        assert mod.score_math_verify(cand, gold) == 1, f"MV failed on valid {cand}"
        if hasattr(mod, "process_results") and "pm" not in cand:
            doc = {"answer": mod.normalize_final_answer(gold), "solution": f"$\\boxed{{{gold}}}$"}
            assert mod.process_results(doc, [cand]) == {"exact_match": 1, "math_verify": 1}

    # Contradictory equations, chains, and conjunctions must be rejected by BOTH exact_match and math_verify
    for bad_cand, gold in [
        (r"\boxed{2=3}", "3"),
        (r"\boxed{0 = 1 = 3}", "3"),
        (r"\boxed{x = 2 = 3}", "3"),
        (r"\boxed{2 = 3 = 4}", "4"),
        (r"\boxed{x = x + 1}", "x+1"),
        (r"\boxed{x + 1 = x + 2}", "x+2"),
        (r"\boxed{0 \cdot x = 1}", "1"),
        (r"\boxed{x = 1 \land x = 2}", "2"),
        (r"\boxed{2 = 3\text{ units}}", "3"),
        (r"\boxed{1\text{ } = 2 = 3}", "3"),
    ]:
        assert mod.score_math_verify(bad_cand, gold) == 0, f"MV accepted contradictory {bad_cand}"
        assert mod.normalize_final_answer(mod.remove_boxed(mod.last_boxed_only_string(bad_cand))) == "[invalidanswer]"
        if hasattr(mod, "process_results"):
            doc = {"answer": mod.normalize_final_answer(gold), "solution": f"$\\boxed{{{gold}}}$"}
            assert mod.process_results(doc, [bad_cand]) == {"exact_match": 0, "math_verify": 0}


@pytest.mark.parametrize("mod_path", HARNESS_UTILS_PATHS, ids=lambda p: str(p.relative_to(REPO_ROOT)))
def test_upstream_normalizer_comma_and_equiv_fixes(mod_path: Path):
    pytest.importorskip("sympy")
    mod = _load_module(mod_path, f"norm_{mod_path.stem}_{abs(hash(mod_path))}")

    # #4037: \left preserved, standalone & multi-word units stripped, \sqrt[3]{2} preserved
    assert mod.normalize_final_answer(r"\left(x+1\right)") == r"\left(x+1\right)"
    assert mod.normalize_final_answer_minerva(r"\left(x+1\right)") == r"\le(x+1\right)"
    assert mod.normalize_final_answer("5 ft") == "5"
    assert mod.normalize_final_answer(r"5 \text{ m}") == "5"
    assert mod.normalize_final_answer(r"1 \text{ and } 2") == "1,2"
    assert mod.normalize_final_answer(r"1, \text{ and } 2") == "1,2"
    assert mod.normalize_final_answer(r"\tan \frac{\pi}{4}") == r"\tan\frac{\pi}{4}"
    assert mod.normalize_final_answer("a - 1") == "a-1"
    assert mod.normalize_final_answer("5 square meters") == "5"
    assert mod.normalize_final_answer(r"5\text{ square feet}") == "5"
    assert mod.normalize_final_answer(r"\sqrt[3]{2}") == r"\sqrt[3]{2}"
    assert mod.normalize_final_answer_minerva(r"\sqrt[3]{2}") == r"\sqrt{[}3]{2}"

    # #4039: thousands comma stripped, coordinate/set list preserved & compared elementwise
    assert mod.normalize_final_answer("100,000") == "100000"
    assert mod.normalize_final_answer("1,2") == "1,2"
    assert mod.normalize_final_answer_minerva("1,2") == "12"
    assert mod.is_equiv("1,3", "1,2") is False
    assert mod.is_equiv("1,2", "1") is False
    assert mod.is_equiv("1,\\frac{4}{2}", "1,2") is True
    assert mod.is_equiv("(1,3)", "(1,2)") is False
    assert mod.is_equiv("(1,\\frac{4}{2})", "(1,2)") is True
    assert mod.is_equiv(mod.normalize_final_answer(r"\left(1, \frac{1}{2}\right)"), mod.normalize_final_answer(r"(1, \frac{1}{2})")) is True

    # #4034: string identity fast-path for valid strings; reject empty/invalid/malformed trailing ops
    assert mod.is_equiv("(1,2)", "(1,2)") is True
    assert mod.is_equiv("[invalidanswer]", "[invalidanswer]") is False
    assert mod.is_equiv("", "") is False
    for malformed in ["1+", "1^+", "1^-", "1^{+}", r"1\cdot", "1,"]:
        assert mod.is_equiv(malformed, "1") is False, f"Accepted malformed {malformed}"
    assert mod.is_equiv("2=3", "3") is False


def test_timeout_restores_handler_and_is_thread_safe():
    pytest.importorskip("sympy")
    mod = _load_module(HARNESS_UTILS_PATHS[0], "pax_timeout_test")

    prev = signal.getsignal(signal.SIGALRM)
    signal.setitimer(signal.ITIMER_REAL, 10.0)
    try:
        assert mod.normalize_final_answer("x = 3") == "3"
        assert signal.getsignal(signal.SIGALRM) == prev
        rem, _ = signal.getitimer(signal.ITIMER_REAL)
        assert rem > 5.0
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0.0)

    results = {}

    def worker():
        results["contradict"] = mod.normalize_final_answer("2=3")
        results["equiv"] = mod.is_equiv(r"\frac{2}{2}", "1")

    t = threading.Thread(target=worker)
    t.start()
    t.join()
    assert results == {"contradict": "[invalidanswer]", "equiv": True}


def test_process_results_supports_strings_vllm_and_missing_mv(monkeypatch):
    pytest.importorskip("sympy")
    pytest.importorskip("math_verify")
    pax_mod = _load_module(HARNESS_UTILS_PATHS[0], "pax_utils_proc")
    lm_mod = _load_module(HARNESS_UTILS_PATHS[2], "lm_eval_utils_proc")

    doc = {"answer": r"\frac{9}{7}", "solution": r"Thus $\boxed{\dfrac{9}{7}}$."}
    assert pax_mod.process_results(doc, [r"<think>check</think> $\boxed{\frac{9}{7}}$"]) == {"exact_match": 1, "math_verify": 1}

    vllm_out = SimpleNamespace(outputs=[SimpleNamespace(text=r"<think>check</think> $\boxed{\frac{9}{7}}$")])
    assert lm_mod.process_results(doc, [vllm_out]) == {"exact_match": 1, "math_verify": 1}

    monkeypatch.setattr(pax_mod, "_HAS_MATH_VERIFY", False)
    with pytest.raises(ImportError):
        pax_mod.process_results(doc, [r"$\boxed{\frac{9}{7}}$"])


def test_frozen_exp02_pax_utils_untouched(monkeypatch):
    import sys

    pytest.importorskip("sympy")
    monkeypatch.setitem(sys.modules, "datasets", SimpleNamespace(Dataset=object))
    pax = _load_module(
        REPO_ROOT / "experiments/02_frontier_models_original_vs_variations_nov2026/code/pax_utils.py",
        "frozen_exp02_pax_utils",
    )
    assert not hasattr(pax, "score_math_verify")
    assert pax.normalize_final_answer(r"\left(x+1\right)") == r"\le(x+1\right)"


def test_repo_python_files_have_no_hardcoded_keys():
    pat = re.compile(r"(?:sk-[A-Za-z0-9_-]{12,}|hf_[A-Za-z0-9]{16,}|AIza[0-9A-Za-z_-]{20,}|sk-ant-[A-Za-z0-9_-]{12,})")
    scan_dirs = [
        REPO_ROOT / "src",
        REPO_ROOT / "tests",
        REPO_ROOT / "experiments/07_lm_harness_rylan_math_verify_and_reasoning_replay_start_12Dec2026",
    ]
    for base in scan_dirs:
        for py_path in sorted(base.rglob("*.py")):
            text = py_path.read_text(encoding="utf-8", errors="ignore")
            assert not pat.search(text), f"Hardcoded credential pattern in {py_path.relative_to(REPO_ROOT)}"
    assert 'os.environ["DEEPSEEK_API_KEY"]' in (REPO_ROOT / "src/deepseek_eval.py").read_text(encoding="utf-8")
    assert 'os.environ["OPENAI_API_KEY"]' in (REPO_ROOT / "src/api_eval.py").read_text(encoding="utf-8")
    assert 'os.environ["ANTHROPIC_API_KEY"]' in (REPO_ROOT / "src/claude_eval.py").read_text(encoding="utf-8")
    assert 'os.environ["DEEPSEEK_API_KEY"]' in (REPO_ROOT / "src/hf_eval.py").read_text(encoding="utf-8")
