import Mathlib

open MeasureTheory

namespace PA

-- @@core
/-- Stored reference key: the area of the region. -/
noncomputable abbrev answer : ℝ := 23 / 6

/-- The set of pairs `(a, b)` with `|a + b t + t^2| ≤ 1` for all `t ∈ [0,1]`
has Lebesgue area (in the `(a,b)`-plane) equal to `answer`. -/
theorem statement :
    volume {p : ℝ × ℝ | ∀ t ∈ Set.Icc (0:ℝ) 1, |p.1 + p.2 * t + t ^ 2| ≤ 1}
      = ENNReal.ofReal answer := by
  sorry

-- @@nonvac
-- The statement has no hypotheses (it is a closed claim about a fixed set).
example : True := trivial

end PA
