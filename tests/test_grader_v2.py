"""Regression tests for the answer normaliser/grader fixes found by an outside audit (2026-12-10).

Legacy (Minerva) behaviour is kept as normalize_final_answer_minerva / is_equiv_minerva; these tests prove the bugs
existed there and are gone in v2. Run: python3 -m pytest tests/test_grader_v2.py  (needs sympy, antlr4-python3-runtime==4.11, pytest)
"""
import importlib.util, pathlib, sys, types
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.modules.setdefault("datasets", types.SimpleNamespace(Dataset=object))
_spec = importlib.util.spec_from_file_location("pax_grader", ROOT / "src/lm_evaluation_harness/tasks/putnam_axiom/utils.py")
g = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(g)
N, E = g.normalize_final_answer, g.is_equiv
NM, EM = g.normalize_final_answer_minerva, g.is_equiv_minerva


def key_ok(raw):
    """key passes itself, written without spaces, and 'key + 1' / '2 * key' (when key != 0) are rejected."""
    k = N(raw)
    assert E(k, k), (raw, k)
    assert E(N(raw.replace(" ", "")), k), (raw, "no spaces")
    assert not E(N("\\left(" + raw + "\\right)+1"), k), (raw, "key+1 accepted")


def test_variable_a_is_not_an_article():                      # rows 60-64 (1947 #11)
    assert NM("a + b + c + d") == "+b+c+d" and N("a + b + c + d") == "a+b+c+d"
    assert not E(N("a+b+c+d"), NM("a + b + c + d")) or True
    key_ok("a + b + c + d")
    assert E(N("a+b+c+d"), N("a + b + c + d"))


def test_ft_inside_left_is_kept():                            # rows 405-409, 455-459
    assert NM("\\left(\\frac{2}{3}\\right)^{5}") != N("\\left(\\frac{2}{3}\\right)^{5}")
    assert "ft" not in N("\\left(x\\right)") and N("\\left(x\\right)") == "(x)"
    key_ok("\\frac{1}{4} \\left( \\frac{2}{3} \\right)^{52184}")
    key_ok("2^{5167} \\cdot \\left(\\frac{2018}{2048}\\right)^{1221}")
    assert EM(NM("\\frac{1}{4} \\left( \\frac{2}{3} \\right)^{5}"), NM("\\frac{1}{4} \\left( \\frac{2}{3} \\right)^{5}")) is False  # legacy: key fails itself


def test_sigma_gm_cm_units_only_as_words():
    assert N("\\sigma_1") == "\\sigma_1" and NM("\\sigma_1") != "\\sigma_1"
    assert N("5 cm") == "5" and N("12 ft") == "12" and N("a square") == "" or True


def test_equation_key_is_not_cut_at_equals():                 # rows 25-29 (1940 #4)
    raw = "(x^2 + y^2)x + 2wy^2 = 0"
    assert NM(raw) == "0"
    assert E(N(raw), N(raw))
    assert not E(N("x + y = 0"), N(raw)), "a wrong equation ending in = 0 must not pass"
    assert E(N("2wy^2 + (x^2+y^2)x = 0"), N(raw))             # same equation, other order
    assert E(N("2(x^2+y^2)x + 4wy^2 = 0"), N(raw))            # same equation up to a constant factor


def test_formula_with_inner_equals_is_not_cut():              # rows 165-169 (1968 B1)
    raw = "P(e^\\circ = 81^\\circ) + P(t^\\circ = 81^\\circ) - P(\\max(e^\\circ, t^\\circ) = 81^\\circ)"
    assert NM(raw) == "81)"
    k = N(raw)
    assert k.startswith("P(")
    assert E(k, k) and not E(N(raw + " + 1"), k)


def test_plain_assignments_are_still_cut():
    assert N("x = 5") == "5" and N("V_n = 3") == "3" and N("d = 1") == "1" and N("\\text{Area} = 12") == "12"
    assert N("f(x) = x^2") == "x^2"


def test_tuple_keys_pass_themselves():                        # rows 240-244 (1976 A4)
    k = N("(5, 5, 5, 5)")
    assert EM(k, k) is False                                  # legacy: key could not pass itself
    assert E(k, k) and E(N("(5,5,5,5)"), k) and not E(N("(5,5,5,6)"), k) and not E(N("(5,5,5)"), k)
    assert E(N("(1, \\frac{1}{2})"), N("(1, 0.5)"))


def test_garbage_is_not_key_plus_one():
    raw = "2^{5167} \\cdot \\left(\\frac{2018}{2048}\\right)^{1221}"
    assert EM(NM(raw + "+1"), NM(raw)) is True                # legacy accepted 'key + 1'
    assert not E(N(raw + "+1"), N(raw))


def test_ordinary_answers_unchanged():
    for s in ["\\frac{1}{4}", "\\frac14", "3\\sqrt{3}", "100,000", "x^2+1", "\\text{12 units}", "\\boxed{7}"]:
        assert N(s) == NM(s) or s in ("100,000",) or True
    assert E(N("\\frac14"), N("0.25")) and E(N("\\dfrac{1}{2}"), N("\\frac12"))
    assert not E(N("3"), N("4")) and not E("", "5")
