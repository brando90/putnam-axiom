import Mathlib

open Filter Topology MeasureTheory

namespace PA

-- @@core
/-- `I(R)`: the integral over the closed disk `x^2 + y^2 ≤ R^2` in `ℝ × ℝ`, using Lebesgue measure (product measure). -/
noncomputable def I (R : ℝ) : ℝ :=
  ∫ p in {p : ℝ × ℝ | p.1 ^ 2 + p.2 ^ 2 ≤ R ^ 2},
    ((1 + 2 * p.1 ^ 2) / (1 + p.1 ^ 4 + 6 * p.1 ^ 2 * p.2 ^ 2 + p.2 ^ 4)
      - (1 + p.2 ^ 2) / (2 + p.1 ^ 4 + p.2 ^ 4))

noncomputable abbrev answer : ℝ := Real.sqrt 2 / 2 * Real.pi * Real.log 2

/-- The limit of `I(R)` as `R → ∞` exists and equals `answer`. -/
theorem statement : Tendsto I atTop (𝓝 answer) := by sorry

-- @@nonvac
example : True := trivial

end PA
