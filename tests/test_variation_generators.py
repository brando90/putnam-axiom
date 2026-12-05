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

def _gate_rows(problem, rename_only):
    o = [dict(year="1", id="a", problem=LONG, solution="\\boxed{9}", type="variable")]
    v = [dict(year="1", id="a", problem=problem, solution="\\boxed{9}", type="variable", variation="1", rename_only=rename_only)]
    return v, o

LONG = "Let $x$ be a real number such that " + "the quantity is positive and bounded " * 12 + "Find the value of $x$."

def test_release_gate_refuses_identical_and_non_rename_near_copies(tmp_path):
    for prob, ro in [(LONG, True), (LONG.replace("$x$", "$y$"), False)]:
        v, o = _gate_rows(prob, ro)
        with pytest.raises(SystemExit):
            gv.release_gate(v, o, tmp_path / "g")

def test_release_gate_puts_rename_only_rows_in_their_own_split(tmp_path):
    v, o = _gate_rows(LONG.replace("$x$", "$y$"), True)
    assert gv.release_gate(v, o, tmp_path / "g") == []
    assert v[0]["split"] == "renamed"
    al = json.load(open(tmp_path / "g" / "renamed_allowlist.json"))["rows"]
    assert al == [{"item": "1_a", "set": "1"}]

def test_tags_alone_never_exempt():
    import variation_guard
    v, o = _gate_rows(LONG.replace("$x$", "$y$"), True)
    with pytest.raises(ValueError):
        variation_guard.check(v, o, allow_rename_only=True)

def test_callable_generators_are_refused():
    from variations.utils import variation
    with pytest.raises(TypeError):
        @variation(year="0000", id="T1", generators=lambda rng=None: {}, original_params={})
        def f():
            return {}

def test_generator_release_gate_full_run(tmp_path):
    """Full generate run without override: either it refuses (guard failures remain) or the written set passes require_clean."""
    r = subprocess.run([sys.executable, "generate_variations.py", "--save_dir", str(tmp_path / "g"), "--save_orig_dir",
                        str(tmp_path / "g" / "orig"), "--original_data_dir", str(ORIG)], cwd=SRC, capture_output=True, text=True)
    if r.returncode == 0:
        import variation_guard
        assert variation_guard.require_clean(str(tmp_path / "g" / "test.json"), str(tmp_path / "g" / "original.json")) == []
        return
    assert "variation_guard" in (r.stderr + r.stdout) and not (tmp_path / "g" / "test.json").exists()

# ---- numeric generators never return the original constant (12-05-2026 follow-up) ----
def _flat(v):
    return list(v) if isinstance(v, (list, tuple)) else [v]

def test_numeric_generators_avoid_the_original_constant():
    for seed in range(300):
        rng = random.Random(seed)
        assert generators.RandomInt(1, 3).sample({}, rng=rng, avoid=(2,)) in (1, 3)
        assert generators.RandomInt(5, 5).sample({}, rng=rng, avoid=()) == 5
        assert generators.RandomFloat(0, 1).sample({}, rng=rng, avoid=(0.5,)) != 0.5
        assert generators.RandomPrime(2, 11, n=3).sample({}, rng=rng, avoid=(2, 3)) and \
            all(p not in (2, 3) for p in generators.RandomPrime(2, 11, n=3).sample({}, rng=rng, avoid=(2, 3)))
    with pytest.raises(ValueError):
        generators.RandomInt(4, 4).sample({}, rng=random.Random(0), avoid=(4,))
    with pytest.raises(ValueError):
        generators.RandomPrime(2, 2).sample({}, rng=random.Random(0), avoid=(2,))

def test_randint_avoid_is_uniform_over_the_rest():
    counts = {}
    for seed in range(6000):
        v = generators.RandomInt(1, 4).sample({}, rng=random.Random(seed), avoid=(2, 3))
        counts[v] = counts.get(v, 0) + 1
    assert set(counts) == {1, 4} and all(2500 < c < 3500 for c in counts.values()), counts

def test_property_no_numeric_param_equals_its_original(items):
    for seed in range(10):
        for y, i, f, orig in items:
            out = f.sample(rng=random.Random(f"{seed}|{y}_{i}|1"), original=orig)
            for name, g in f.generators.items():
                if isinstance(g, (generators.RandomInt, generators.RandomFloat, generators.RandomPrime)):
                    banned = _flat(f.original_params[name])
                    assert not set(map(int, _flat(out["params"][name]))) & set(map(int, banned)), (seed, y, i, name, out["params"][name], banned)

# ---- single_char_variable uses the seeded rng; no global random in the sampling code ----
def test_single_char_variable_needs_rng_and_is_deterministic():
    from variations.utils import single_char_variable
    with pytest.raises(ValueError):
        single_char_variable("abc", "lower")
    a = [single_char_variable("abc", "lower", rng=random.Random(s)) for s in range(50)]
    assert a == [single_char_variable("abc", "lower", rng=random.Random(s)) for s in range(50)]
    assert not set(a) & set("abc")

def test_no_global_random_state_in_variation_code():
    pat = re.compile(r"(?<![\w.])(?:np\.random\.|random\.(?:choice|choices|randint|random|uniform|seed|sample|shuffle|randrange)\()")
    offenders = []
    for f in list((SRC / "variations").glob("*.py")) + [SRC / "generate_variations.py"]:
        for n, line in enumerate(f.read_text().splitlines(), 1):
            code = line.split("#")[0]
            if pat.search(code):
                offenders.append(f"{f.name}:{n}: {line.strip()[:80]}")
    assert not offenders, offenders

# ---- no generator module is silently skipped ----
def test_every_generator_module_compiles_except_the_documented_exclusion():
    broken = []
    for f in sorted((SRC / "variations").glob("putnam*.py")):
        try:
            compile(f.read_text(), str(f), "exec")
        except SyntaxError:
            broken.append(f.stem.replace("putnam", ""))
    assert set(broken) == set(gv.EXCLUDED_YEARS), (broken, gv.EXCLUDED_YEARS)  # fix the module AND drop it from EXCLUDED_YEARS, or the reverse

def test_excluded_year_has_no_published_rows():
    for name in ("Putnam-AXIOM_Variations_v4", "Putnam-AXIOM_Variations_v5"):
        p = ROOT / "data" / name / "test.json"
        if p.exists():
            assert not any(str(r["year"]) in gv.EXCLUDED_YEARS for r in json.load(open(p))), name

def test_broken_generator_module_raises_instead_of_skipping(tmp_path, monkeypatch):
    bad = SRC / "variations" / "putnam2099.py"
    bad.write_text("def broken(:\n")
    try:
        data = tmp_path / "o.json"
        data.write_text(json.dumps([{"id": "2099_A1", "year": "2099"}]))
        with pytest.raises(RuntimeError):
            gv.load_generators(data)
    finally:
        bad.unlink()
