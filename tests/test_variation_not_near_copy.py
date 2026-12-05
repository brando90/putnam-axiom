"""Guard tests: no Putnam-AXIOM variation may be a near-copy of its original.
Run: python3 -m pytest tests/test_variation_not_near_copy.py  (or `python3 tests/test_variation_not_near_copy.py`)
- v5 (the regenerated release, when present) must pass; v4 is the known-bad published set and is asserted to FAIL, so a silent edit of v4 is noticed.
"""
import json, os, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import variation_guard as g

def _set(name):
    d = ROOT / "data" / name
    return json.load(open(d / "test.json")), json.load(open(d / "original.json"))

def test_synthetic_identical_row_is_caught():
    o = [dict(year="1", id="a", problem="Let $L$ be 3. Find $L^2$.", solution="\\boxed{9}", type="variable")]
    v = [dict(year="1", id="a", problem="Let $L$ be 3. Find $L^2$.", solution="\\boxed{9}", type="variable", variation="1")]
    assert g.check(v, o)

def test_synthetic_renamed_long_problem_is_caught_by_similarity():
    base = "Let $x$ be a real number such that " + "the quantity is positive and bounded " * 12 + "Find the value of $x$."
    o = [dict(year="1", id="a", problem=base, solution="\\boxed{7}", type="variable")]
    v = [dict(year="1", id="a", problem=base.replace("$x$", "$y$"), solution="\\boxed{8}", type="variable", variation="1")]
    assert g.check(v, o)

def test_synthetic_genuine_variation_passes():
    o = [dict(year="1", id="a", problem="Find the sum of the first 10 odd numbers.", solution="\\boxed{100}", type="constant")]
    v = [dict(year="1", id="a", problem="Compute the total of the initial 17 positive odd integers, please.", solution="\\boxed{289}", type="constant", variation="1")]
    assert not g.check(v, o)

def test_v4_is_known_bad():
    v, o = _set("Putnam-AXIOM_Variations_v4")
    bad = g.check(v, o, answer_rule="off")
    assert len(bad) == 152, len(bad)           # audit: docs/reproduction/VARIATION_LEAKAGE_AUDIT.md section 2.3
    assert sum(1 for b in bad if b["ratio"] == 1.0) == 3

def test_v5_passes_if_present():
    d = ROOT / "data" / "Putnam-AXIOM_Variations_v5"
    if not (d / "test.json").exists():
        try:
            import pytest
            pytest.skip("v5 not released yet")
        except ImportError:
            return
    v, o = _set("Putnam-AXIOM_Variations_v5")
    bad = g.check(v, o)
    assert not bad, bad[:5]

if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_"):
            try: f(); print("ok  ", n)
            except BaseException as e: print("FAIL" if type(e).__name__ != "Skipped" else "skip", n, repr(e)[:150])
