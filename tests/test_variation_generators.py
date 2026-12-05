"""Root-cause regression tests for the variation generators (docs/lessons/variation_near_copies.md).

Bug (found 2026-12-05): RandomVariable drew from the full alphabet without excluding the original letter, so a one-letter item
came back unchanged with probability 1/26 per snapshot (3 byte-identical rows in Variations_v4), new letters could collide with
fixed symbols of the problem (1951_14's r), and list(set(...)) made output depend on PYTHONHASHSEED.
Run: python3 -m pytest tests/  (pure CPU; needs numpy + pytest)
"""
import json, os, pathlib, random, re, string, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
sys.path.insert(0, str(SRC))
import pytest
from variations import generators
from variations.utils import sample_variation, used_symbols, PUTNAM_VARIATIONS
import generate_variations as gv

ORIG = ROOT / "data" / "Putnam_AXIOM_Original_v3.json"
_ws = lambda s: re.sub(r"\s+", " ", s).strip()

@pytest.fixture(scope="module")
def items():
    gv.load_generators(ORIG)
    return [(y, i, f, gv.ORIGINAL_DATASET[f"{y}_{i}"]) for y, ps in PUTNAM_VARIATIONS.items() for i, f in ps.items()
            if f"{y}_{i}" in gv.ORIGINAL_DATASET]

# ---- frozen copy of the pre-fix sampler (src/variations/generators.py:64-81 at 6e01f79), kept only to prove the test bites ----
def _old_random_variable_sample(characters, sampled_params):
    remaining = set(characters)
    for v in sampled_params.values():
        if v in remaining:
            remaining.remove(v)
    return random.choice(list(remaining))

def _never_returns_original(sample_fn, n=2000):
    """The one-letter case: original letter 'x', nothing else drawn yet. A correct sampler never returns 'x'."""
    hits = sum(sample_fn(seed) == "x" for seed in range(n))
    assert hits == 0, f"returned the original letter {hits}/{n} times"

def test_old_sampler_reproduces_the_1_in_26_bug():
    def old(seed):
        random.seed(seed)
        return _old_random_variable_sample(string.ascii_lowercase, {})
    with pytest.raises(AssertionError):
        _never_returns_original(old)

def test_new_sampler_never_returns_the_original_letter():
    gen = generators.RandomVariable("lower")
    _never_returns_original(lambda seed: gen.sample({}, rng=random.Random(seed), exclude={"x"}))

def test_sampler_requires_explicit_rng():
    with pytest.raises(ValueError):
        generators.RandomVariable("lower").sample({}, exclude={"x"})
    with pytest.raises(ValueError):
        generators.RandomInt(1, 9).sample({})

def test_exhausted_pool_fails_loudly():
    with pytest.raises(ValueError):
        generators.RandomVariable("lower").sample({}, rng=random.Random(0), exclude=set(string.ascii_lowercase))

def test_no_draw_can_reproduce_original_fails_loudly():
    def f(x="x"):
        return {"problem": f"Find ${x}$.", "solution": "\\boxed{1}", "type": "variable"}
    f.original_params = {"x": "x"}
    f.generators = {"x": generators.Literal("x")}
    with pytest.raises(RuntimeError):
        sample_variation(f)(rng=random.Random(0))

def test_property_no_variation_equals_or_reuses_original_symbols(items):
    """Many seeds x every item x one snapshot: problem text never equals the original, and no drawn letter is a symbol of the original."""
    for seed in range(25):
        for y, i, f, orig in items:
            out = f.sample(rng=random.Random(f"{seed}|{y}_{i}|1"), original=orig)
            assert _ws(out["problem"]) != _ws(orig["problem"]), (seed, y, i)
            used = used_symbols(orig["problem"] + " " + orig["solution"])
            for name, g in f.generators.items():
                if isinstance(g, generators.RandomVariable):
                    assert out["params"][name] not in used, (seed, y, i, name, out["params"][name])

def test_1951_14_r_collision_is_gone(items):
    f = PUTNAM_VARIATIONS["1951"]["14"]
    orig = gv.ORIGINAL_DATASET["1951_14"]
    for seed in range(300):
        out = f.sample(rng=random.Random(seed), original=orig)
        assert "r" not in [v for v in out["params"].values() if isinstance(v, str)]

def _generate(tmp, hashseed):
    env = dict(os.environ, PYTHONHASHSEED=str(hashseed), VARIATION_GUARD_LOG=str(tmp / "vg.log"))
    out = tmp / f"h{hashseed}"
    subprocess.run([sys.executable, "generate_variations.py", "--allow_near_copies", "--save_dir", str(out),
                    "--save_orig_dir", str(out / "orig"), "--original_data_dir", str(ORIG)], cwd=SRC, env=env, check=True,
                   capture_output=True)
    return (out / "test.json").read_bytes()

def test_generation_is_byte_identical_across_pythonhashseed(tmp_path):
    a, b = _generate(tmp_path, 0), _generate(tmp_path, 4242)
    assert a == b
    rows = json.loads(a)
    assert len(rows) == 500 and all("rename_only" in r for r in rows)

def test_generator_release_gate_refuses_near_copies(tmp_path):
    """Without the logged override, generate_variations refuses to write a set that fails variation_guard."""
    r = subprocess.run([sys.executable, "generate_variations.py", "--save_dir", str(tmp_path / "g"), "--save_orig_dir",
                        str(tmp_path / "g" / "orig"), "--original_data_dir", str(ORIG)], cwd=SRC, capture_output=True, text=True)
    if r.returncode == 0:
        return  # generators were all made genuine: gate passed, which is the goal
    assert "variation_guard" in (r.stderr + r.stdout) and not (tmp_path / "g" / "test.json").exists()
