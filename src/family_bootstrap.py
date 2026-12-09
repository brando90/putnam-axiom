"""Family-clustered paired bootstrap for Putnam-AXIOM variation results.

Why this exists
---------------
A "family" is one original problem, keyed by (year, id). Its variants (one per variation snapshot 1 to 5) share the
original's content, so they are NOT independent rows. In v5 the 88 rewritten rows come from only 24 families
(15 families with 5 rewritten variants, 2 with 3, 7 with 1) and the 388 rewritten+rest rows from 83 families.
A row-wise bootstrap treats 88 (or 388) rows as independent and gives intervals that are too narrow.

What it does (one draw)
-----------------------
1. Resample FAMILIES with replacement (a multiplicity count per family). A drawn family brings ALL its variants, across
   ALL snapshots, in the split, exactly as many times as it was drawn. A family is never split.
2. Resample decoding seeds with replacement (the 5 eval seeds), one seed draw per bootstrap draw.
3. The family draw (per universe) and the seed draw are produced by fixed-seed generators that depend only on
   (rng_seed, universe label, draw index). They are therefore IDENTICAL for every arm (base, FT, 7B, 14B, ck800), every
   prompt and every dataset version (v4, v5) evaluated in the same run. Gains are computed arm against arm WITHIN a draw.
4. For each draw: originals gain, variations gain, and difference in gains (variations gain minus the originals gain of the
   SAME drawn families, same seeds) are computed together.

Weighting (family sizes differ: a family has 1 to 5 variant rows in a split)
----------------------------------------------------------------------------
- "family_equal" (PRIMARY): mean over the family's variant rows (and drawn seeds) first, then mean over drawn families.
  Every drawn family counts the same, whatever its number of variants.
- "row_weighted" (sensitivity): every variant row counts the same, so a family with 5 variants counts 5 times a family
  with 1. The originals are weighted by the same family weight (n_f), so the comparison stays like for like.
A contrast that scores only some snapshots resamples the families that have rows in the split at those snapshots
(Universe.restrict), so the frame always matches what was scored. Families with no row in a cell's scored snapshots can
still occur inside a larger frame; they get weight 0 and drop out of numerator and denominator.
"""
from __future__ import annotations

import hashlib
import json
import zlib
from collections import defaultdict

import numpy as np

N_SEEDS = 5
WEIGHTINGS = ("family_equal", "row_weighted")


def family_key(year, pid) -> str:
    """Family id used by the eval outputs: '<year>_<id>' of the ORIGINAL problem."""
    return f"{year}_{pid}"


def load_row_splits(test_json_path):
    """{(family, snapshot:int): split} from a Putnam-AXIOM variations test.json (v5 carries `split`)."""
    rows = json.load(open(test_json_path))
    return {(family_key(r["year"], r["id"]), int(r["variation"])): r["split"] for r in rows}


class Universe:
    """The families a split draws from, fixed by the dataset across ALL snapshots (not by what one cell scored)."""

    def __init__(self, label, row_splits, splits=None, originals_only=False, all_families=None):
        self.label = label
        self.originals_only = originals_only
        if originals_only:
            fams = sorted(all_families)
            self.rowmap = {}
        else:
            self.rowmap = {k: s for k, s in row_splits.items() if s in set(splits)}
            fams = sorted({f for f, _ in self.rowmap})
        self.families = fams
        self.index = {f: i for i, f in enumerate(fams)}

    def __len__(self):
        return len(self.families)

    def restrict(self, snapshots):
        """The universe of families that have at least one row in the split at `snapshots`.

        Use it when a contrast scores only some snapshots (for example snapshot 1 alone): the bootstrap must resample the
        families that were actually scored, not families that only have rows at unscored snapshots. When nothing is dropped
        the original label (and so the original draws) is kept; otherwise the label carries the snapshot set, and the draws are
        shared by every arm and version scored on that same snapshot set."""
        if self.originals_only:
            return self
        snaps = set(snapshots)
        rowmap = {k: v for k, v in self.rowmap.items() if k[1] in snaps}
        if len(rowmap) == len(self.rowmap):
            return self
        u = Universe.__new__(Universe)
        u.originals_only = False
        u.rowmap = rowmap
        u.families = sorted({f for f, _ in rowmap})
        u.index = {f: i for i, f in enumerate(u.families)}
        u.label = f"{self.label}@{','.join(map(str, sorted(snaps)))}"
        return u

    def rows_per_family(self, snapshots):
        """n_f: number of variant rows of each family in this split at the given snapshots."""
        n = np.zeros(len(self.families))
        for (f, s) in self.rowmap:
            if s in snapshots:
                n[self.index[f]] += 1
        return n

    def multiplicity_table(self):
        """{rows_in_split: n_families} over all snapshots, e.g. {5: 15, 3: 2, 1: 7} for v5 rewritten."""
        n = defaultdict(int)
        for (f, _s) in self.rowmap:
            n[f] += 1
        out = defaultdict(int)
        for v in n.values():
            out[v] += 1
        return dict(sorted(out.items(), reverse=True))


def family_draws(universe: Universe, n_draws: int, rng_seed: int) -> np.ndarray:
    """(n_draws, n_families) int multiplicities; each row sums to n_families (sampling with replacement)."""
    ss = np.random.SeedSequence([rng_seed, zlib.crc32(universe.label.encode()), 1])
    rng = np.random.default_rng(ss)
    u = len(universe)
    idx = rng.integers(0, u, size=(n_draws, u))
    m = np.zeros((n_draws, u), dtype=np.int32)
    np.add.at(m, (np.repeat(np.arange(n_draws), u), idx.ravel()), 1)
    return m


def seed_draws(n_draws: int, rng_seed: int, n_seeds: int = N_SEEDS) -> np.ndarray:
    """(n_draws, n_seeds) int multiplicities over eval seeds, shared by every cell in the run."""
    ss = np.random.SeedSequence([rng_seed, 2])
    rng = np.random.default_rng(ss)
    idx = rng.integers(0, n_seeds, size=(n_draws, n_seeds))
    m = np.zeros((n_draws, n_seeds), dtype=np.int32)
    np.add.at(m, (np.repeat(np.arange(n_draws), n_seeds), idx.ravel()), 1)
    return m


def draw_fingerprint(*arrays) -> str:
    h = hashlib.sha256()
    for a in arrays:
        h.update(np.ascontiguousarray(a).tobytes())
    return h.hexdigest()[:12]


class Arm:
    """Outcomes of one model/prompt/version: {snapshot: cell} where cell['rows'][split][family] = [em per seed]."""

    def __init__(self, cells_by_snapshot):
        self.cells = cells_by_snapshot

    @property
    def snapshots(self):
        return sorted(self.cells)


def arm_arrays(arm: Arm, universe: Universe, snapshots, n_seeds: int | None = None):
    """Per-family arrays for one arm over `snapshots` (a set common to every arm of the contrast).

    Returns dict(var_sum (U,K): sum of exact_match over the family's variant rows per seed, n (U,): row counts,
                 orig_mean (U,K): original-problem accuracy per seed averaged over the snapshots' original runs).
    """
    U = len(universe)
    snaps = sorted(snapshots)
    if n_seeds is None:  # inferred from the data (5 for A12 and v5 rescore, 3 for A10)
        n_seeds = len(next(iter(arm.cells[snaps[0]]["rows"]["original"].values())))
    orig_sum = np.zeros((U, n_seeds))
    var_sum = np.zeros((U, n_seeds))
    n = universe.rows_per_family(set(snaps))
    for s in snaps:
        cell = arm.cells[s]
        for f, i in universe.index.items():
            orig_sum[i] += np.asarray(cell["rows"]["original"][f], dtype=float)
        for (f, sn), _sp in universe.rowmap.items():
            if sn == s:
                var_sum[universe.index[f]] += np.asarray(cell["rows"]["variation"][f], dtype=float)
    return dict(var_sum=var_sum, n=n, orig_mean=orig_sum / len(snaps))


def _weights(n, weighting, originals_only=False):
    if originals_only:
        return np.ones_like(n)
    if weighting == "family_equal":
        return (n > 0).astype(float)
    if weighting == "row_weighted":
        return n.astype(float)
    raise ValueError(weighting)


def _estimate(m, sm, ybar, w):
    """sum_f m_f w_f * (mean over drawn seeds of ybar_f) / sum_f m_f w_f, for every draw. m (D,U), sm (D,K), ybar (U,K)."""
    k = sm.sum(1, keepdims=True)  # seeds drawn per draw (= K)
    a = (sm @ ybar.T) / k          # (D,U) family accuracy averaged over the drawn seeds
    num = (m * w * a).sum(1)
    den = (m * w).sum(1)
    return np.where(den > 0, num / np.where(den > 0, den, 1), np.nan)


def stats_for_arm(arrs, m, sm, weighting, originals_only=False):
    """(variation accuracy, originals accuracy) per draw for one arm, same m and sm for every arm."""
    n = arrs["n"]
    if originals_only:
        w = np.ones_like(n)
        return None, _estimate(m, sm, arrs["orig_mean"], w)
    w = _weights(n, weighting)
    ybar = arrs["var_sum"] / np.maximum(n, 1)[:, None]
    return _estimate(m, sm, ybar, w), _estimate(m, sm, arrs["orig_mean"], w)


def paired_contrast(ft: Arm, base: Arm, universe: Universe, snapshots, draws_m, draws_sm, weighting, originals_only=False):
    """FT minus base inside every draw. Returns dict of (point, lo, hi) in percentage points plus accuracies.

    keys: originals_gain, variations_gain, diff_in_gains (= variations_gain - originals_gain of the same families),
          base_var, ft_var, base_orig, ft_orig (point accuracies, percent).
    """
    aft, abase = arm_arrays(ft, universe, snapshots), arm_arrays(base, universe, snapshots)
    one_m = np.ones((1, len(universe)), dtype=np.int32)
    one_sm = np.ones((1, draws_sm.shape[1]), dtype=np.int32)
    res = {}
    for tag, (m, sm) in (("point", (one_m, one_sm)), ("draws", (draws_m, draws_sm))):
        vf, of = stats_for_arm(aft, m, sm, weighting, originals_only)
        vb, ob = stats_for_arm(abase, m, sm, weighting, originals_only)
        d = {"ft_orig": of, "base_orig": ob, "originals_gain": of - ob}
        if not originals_only:
            d.update(ft_var=vf, base_var=vb, variations_gain=vf - vb, diff_in_gains=(vf - vb) - (of - ob))
        res[tag] = d
    out = {}
    for k, v in res["draws"].items():
        p = float(res["point"][k][0]) * 100
        if k in ("ft_orig", "base_orig", "ft_var", "base_var"):
            out[k] = p
        else:
            lo, hi = np.nanpercentile(v, [2.5, 97.5]) * 100
            out[k] = (p, float(lo), float(hi))
    return out


def contrast_draws(ft: Arm, base: Arm, universe: Universe, snapshots, draws_m, draws_sm, weighting):
    """Per-draw arrays (not summarised) so callers can difference across versions inside the same draws."""
    aft, abase = arm_arrays(ft, universe, snapshots), arm_arrays(base, universe, snapshots)
    vf, of = stats_for_arm(aft, draws_m, draws_sm, weighting)
    vb, ob = stats_for_arm(abase, draws_m, draws_sm, weighting)
    return dict(originals_gain=of - ob, variations_gain=vf - vb, diff_in_gains=(vf - vb) - (of - ob))


def summarize(x, point):
    lo, hi = np.nanpercentile(x, [2.5, 97.5]) * 100
    return (float(point) * 100, float(lo), float(hi))


def brute_force_draw(ybar_rows, family_of_row, drawn_families, seed_idx):
    """Reference implementation by explicit row expansion, for tests. ybar_rows[(row)] = per-seed em list.

    drawn_families: list of family ids (with repeats) = one draw. Every row of a drawn family is included once per
    occurrence; a family is never partially included. Returns family-equal and row-weighted accuracy over drawn seeds.
    """
    per_family_rows = defaultdict(list)
    for r, f in family_of_row.items():
        per_family_rows[f].append(r)
    fam_means, all_rows = [], []
    for f in drawn_families:
        rows = per_family_rows.get(f, [])
        if not rows:
            continue
        vals = [np.mean([ybar_rows[r][k] for k in seed_idx]) for r in rows]
        fam_means.append(np.mean(vals))
        all_rows.extend(vals)
    fe = float(np.mean(fam_means)) if fam_means else float("nan")
    rw = float(np.mean(all_rows)) if all_rows else float("nan")
    return fe, rw
