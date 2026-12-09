"""Tests for the family-clustered paired bootstrap (src/family_bootstrap.py) on the v5 release (PR #9, v5-release-05dec).
Run: python3 -m pytest -q tests/test_family_bootstrap.py
They check (1) the family structure of v5 (24 families for the 88 rewritten rows, 83 for the 388 rewritten + rest rows, renamed apart),
(2) that a resample never splits a family, (3) that draws are shared across arms and versions.
"""
import json, pathlib, sys
import numpy as np
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import family_bootstrap as fb

V5 = ROOT / "data" / "Putnam-AXIOM_Variations_v5" / "test.json"
OUT = ROOT / "experiments" / "04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026" / "v5_family_bootstrap" / "outcomes_compact.json"
needs_v5 = pytest.mark.skipif(not V5.exists(), reason="v5 data is on the v5-release-05dec branch")
needs_out = pytest.mark.skipif(not (V5.exists() and OUT.exists()), reason="outcomes_compact.json is on the v5-release-05dec branch")


@pytest.fixture(scope="module")
def rs():
    return fb.load_row_splits(V5)


def U(rs, label, splits):
    return fb.Universe(label, rs, splits)


@needs_v5
def test_rewritten_is_24_families_with_15x5_2x3_7x1(rs):
    u = U(rs, "rewritten", ["rewritten"])
    assert len(u.rowmap) == 88 and len(u) == 24
    assert u.multiplicity_table() == {5: 15, 3: 2, 1: 7}
    assert sum(k * v for k, v in u.multiplicity_table().items()) == 88


@needs_v5
def test_rewritten_plus_rest_is_83_families_388_rows(rs):
    u = U(rs, "rewritten + rest", ["rewritten", "rest"])
    assert len(u.rowmap) == 388 and len(u) == 83
    assert sum(k * v for k, v in u.multiplicity_table().items()) == 388


@needs_v5
def test_renamed_is_its_own_split_and_disjoint(rs):
    ren, rw, rest = (U(rs, n, [n]) for n in ("renamed", "rewritten", "rest"))
    assert len(ren.rowmap) == 112 and len(ren) == 26
    assert not (set(ren.rowmap) & set(rw.rowmap)) and not (set(ren.rowmap) & set(rest.rowmap))
    assert len(rs) == 500 and len({f for f, _ in rs}) == 100  # 100 originals, 5 snapshots each


@needs_v5
def test_family_draw_keeps_whole_families(rs):
    """Each draw is a multiplicity per family; expanding it must include every row of a drawn family exactly m_f times."""
    u = U(rs, "rewritten", ["rewritten"])
    m = fb.family_draws(u, 200, 1)
    assert m.shape == (200, 24) and (m.sum(1) == 24).all() and (m >= 0).all()
    rows_of = {}
    for (f, s) in u.rowmap:
        rows_of.setdefault(f, []).append((f, s))
    for d in range(200):
        expanded = [r for f, c in zip(u.families, m[d]) for _ in range(int(c)) for r in rows_of[f]]
        for f, c in zip(u.families, m[d]):
            got = [r for r in expanded if r[0] == f]
            assert len(got) == int(c) * len(rows_of[f])  # never a partial family
            for r in rows_of[f]:
                assert got.count(r) == int(c)  # every variant of the family appears exactly m_f times, across all snapshots


@needs_v5
def test_vectorised_estimator_equals_explicit_row_expansion(rs):
    """The matrix estimator must equal a brute-force bootstrap that literally lists the drawn rows."""
    rng = np.random.default_rng(0)
    u = U(rs, "rewritten + rest", ["rewritten", "rest"])
    K = 5
    cell = {s: {"rows": {"original": {}, "variation": {}}} for s in range(1, 6)}
    for f in {f for f, _ in rs}:
        for s in range(1, 6):
            cell[s]["rows"]["original"][f] = rng.integers(0, 2, K).tolist()
            cell[s]["rows"]["variation"][f] = rng.integers(0, 2, K).tolist()
    arm = fb.Arm(cell)
    m = fb.family_draws(u, 50, 3); sm = fb.seed_draws(50, 3)
    arrs = fb.arm_arrays(arm, u, range(1, 6))
    for weighting, pos in (("family_equal", 0), ("row_weighted", 1)):
        var, orig = fb.stats_for_arm(arrs, m, sm, weighting)
        ybar_rows, fam_of = {}, {}
        for (f, s) in u.rowmap:
            ybar_rows[(f, s)] = cell[s]["rows"]["variation"][f]; fam_of[(f, s)] = f
        for d in range(50):
            drawn = [f for f, c in zip(u.families, m[d]) for _ in range(int(c))]
            seed_idx = [k for k, c in enumerate(sm[d]) for _ in range(int(c))]
            assert fb.brute_force_draw(ybar_rows, fam_of, drawn, seed_idx)[pos] == pytest.approx(var[d], abs=1e-12)
            # originals: every variant row of a drawn family carries that family's original (mean over the five snapshots)
            orig_rows = {(f, s): np.mean([cell[t]["rows"]["original"][f] for t in range(1, 6)], axis=0).tolist() for (f, s) in u.rowmap}
            assert fb.brute_force_draw(orig_rows, fam_of, drawn, seed_idx)[pos] == pytest.approx(orig[d], abs=1e-12)


@needs_v5
def test_draws_are_shared_across_arms_prompts_and_versions(rs):
    u = U(rs, "rewritten", ["rewritten"])
    # same label and seed give the same draw object content, whoever asks
    assert (fb.family_draws(u, 100, 9) == fb.family_draws(u, 100, 9)).all() and (fb.seed_draws(100, 9) == fb.seed_draws(100, 9)).all()
    assert fb.draw_fingerprint(fb.family_draws(u, 100, 9)) != fb.draw_fingerprint(fb.family_draws(u, 100, 10))
    rng = np.random.default_rng(1)
    def arm(seedoff):
        r = np.random.default_rng(seedoff)
        return fb.Arm({s: {"rows": {"original": {f: r.integers(0, 2, 5).tolist() for f, _ in rs}, "variation": {f: r.integers(0, 2, 5).tolist() for f, _ in rs}}} for s in range(1, 6)})
    a, b = arm(1), arm(2)
    m, sm = fb.family_draws(u, 300, 5), fb.seed_draws(300, 5)
    ab = fb.contrast_draws(a, b, u, range(1, 6), m, sm, "family_equal")
    ba = fb.contrast_draws(b, a, u, range(1, 6), m, sm, "family_equal")
    aa = fb.contrast_draws(a, a, u, range(1, 6), m, sm, "family_equal")
    for k in ab:
        assert np.allclose(ab[k], -ba[k], atol=1e-12)   # antisymmetric inside each draw
        assert np.all(aa[k] == 0)                        # an arm against itself is exactly 0 in EVERY draw (impossible with independent draws)
    # two "versions" with identical outcomes give identical per-draw statistics, so their change is exactly 0 in every draw
    v4, v5 = fb.contrast_draws(a, b, u, [1], m, sm, "family_equal"), fb.contrast_draws(a, b, u, [1], m, sm, "family_equal")
    assert np.all(v5["diff_in_gains"] - v4["diff_in_gains"] == 0)
    # diff_in_gains is variations gain minus originals gain of the SAME drawn families and seeds
    assert np.allclose(ab["diff_in_gains"], ab["variations_gain"] - ab["originals_gain"], atol=1e-12)


@needs_out
def test_real_v5_outcomes_cover_the_whole_family_structure(rs):
    d = json.load(open(OUT))["cells"]
    assert len(d) >= 56
    c = d["V5-L7-eric_train-s3"]
    assert c["snapshot"] == 3 and c["n_original"] == 100 and c["n_variation"] == 100
    fams = {f for f, _ in rs}
    for name in ("V5-L7-eric_train", "V5-ck800-eric_train-s5", "V4-L7-harness_exact", "A12-L7-eric_train"):
        assert set(d[name]["rows"]["original"]) == fams and set(d[name]["rows"]["variation"]) == fams
        assert all(len(v) == 5 for v in d[name]["rows"]["variation"].values())
    u = U(rs, "rewritten", ["rewritten"])
    arm = fb.Arm({s: d[n] for s, n in ((1, "V5-L7-eric_train"), (2, "V5-L7-eric_train-s2"), (3, "V5-L7-eric_train-s3"), (4, "V5-L7-eric_train-s4"), (5, "V5-L7-eric_train-s5"))})
    a = fb.arm_arrays(arm, u, range(1, 6))
    assert int(a["n"].sum()) == 88 and int((a["n"] > 0).sum()) == 24
    assert sorted(set(a["n"].astype(int).tolist()), reverse=True) == [5, 3, 1]


@needs_v5
def test_snapshot_subset_frame_is_the_scored_families_and_matches_brute_force(rs):
    """Snapshot 1 only: the frame is the 17 rewritten families that have a snapshot-1 row (not all 24), and the vectorised
    originals, variations and difference in gains equal an explicit row expansion for both weightings."""
    full = U(rs, "rewritten", ["rewritten"])
    u = full.restrict([1])
    assert len(full) == 24 and len(u) == 17 and len(u.rowmap) == 17 and u.label != full.label
    assert full.restrict(range(1, 6)) is full                      # nothing dropped: same label, same draws
    rng = np.random.default_rng(4)
    K = 5
    def mk():
        return fb.Arm({1: {"rows": {"original": {f: rng.integers(0, 2, K).tolist() for f, _ in rs},
                                    "variation": {f: rng.integers(0, 2, K).tolist() for f, _ in rs}}}})
    ft, base = mk(), mk()
    m, sm = fb.family_draws(u, 40, 8), fb.seed_draws(40, 8)
    assert m.shape == (40, 17) and (m.sum(1) == 17).all()
    for weighting, pos in (("family_equal", 0), ("row_weighted", 1)):
        cd = fb.contrast_draws(ft, base, u, [1], m, sm, weighting)
        for d in range(40):
            drawn = [f for f, c in zip(u.families, m[d]) for _ in range(int(c))]
            seeds = [k for k, c in enumerate(sm[d]) for _ in range(int(c))]
            def acc(arm, kind):
                rows = {(f, 1): arm.cells[1]["rows"][kind][f] for f in u.families}   # one variant row per family at snapshot 1
                if kind == "original":                                              # originals follow the drawn families, same weights
                    rows = {(f, 1): arm.cells[1]["rows"]["original"][f] for f in u.families}
                return fb.brute_force_draw(rows, {r: r[0] for r in rows}, drawn, seeds)[pos]
            vg = acc(ft, "variation") - acc(base, "variation"); og = acc(ft, "original") - acc(base, "original")
            assert cd["variations_gain"][d] == pytest.approx(vg, abs=1e-12)
            assert cd["originals_gain"][d] == pytest.approx(og, abs=1e-12)
            assert cd["diff_in_gains"][d] == pytest.approx(vg - og, abs=1e-12)
