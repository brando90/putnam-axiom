import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 5

/-- Center of force at the origin. A particle (mass absorbed into `c`) moves on an open time
interval with position `(x t, y t)` and velocity `(vx t, vy t)`. The acceleration is
`-c * position / r^(k+1)`, a central force of magnitude `|c| / r^k`, with `c ≠ 0` of either sign.
The particle stays on a circle with center `(p, q)` and radius `R`, and the circle passes through
the origin (`p^2 + q^2 = R^2`). The set of exponents `k` for which this is possible is `{5}`. -/
theorem statement :
    {k : ℝ | ∃ (c : ℝ), c ≠ 0 ∧ ∃ (p q R : ℝ), 0 < R ∧ p ^ 2 + q ^ 2 = R ^ 2 ∧
      ∃ (a b : ℝ), a < b ∧ ∃ (x y vx vy : ℝ → ℝ), ∀ t ∈ Set.Ioo a b,
        (x t, y t) ≠ (0, 0) ∧
        (x t - p) ^ 2 + (y t - q) ^ 2 = R ^ 2 ∧
        HasDerivAt x (vx t) t ∧ HasDerivAt y (vy t) t ∧
        HasDerivAt vx (-c * x t / (Real.sqrt (x t ^ 2 + y t ^ 2)) ^ (k + 1)) t ∧
        HasDerivAt vy (-c * y t / (Real.sqrt (x t ^ 2 + y t ^ 2)) ^ (k + 1)) t}
      = {answer} := by
  sorry

-- @@nonvac
-- `statement` has no hypotheses: it is a set equality, so the trivial non-vacuity check applies.
-- A concrete motion for k = 5 would need the implicit solution θ/2 + sin(2θ)/4 = h t of the
-- orbit equation, which has no elementary closed form.
example : True := trivial

end PA
