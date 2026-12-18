import Mathlib
open Set

namespace PA

-- @@core
/-- The closed unit square `[0,1] × [0,1]`. -/
def sq : Set (ℝ × ℝ) := Icc (0:ℝ) 1 ×ˢ Icc (0:ℝ) 1

/-- The solutions of the integral equation that are continuous on the square. -/
def Sol : Set (ℝ × ℝ → ℝ) :=
  {f | ContinuousOn f sq ∧
    ∀ x ∈ Icc (0:ℝ) 1, ∀ y ∈ Icc (0:ℝ) 1,
      f (x, y) = 1 + ∫ u in (0:ℝ)..x, ∫ v in (0:ℝ)..y, f (u, v)}

noncomputable abbrev answer : ℕ := 1

/-- Solutions are counted as functions on the square: two functions that agree on `sq` are
the same solution. If there were infinitely many, `ncard` would be 0, which is not 1. -/
theorem statement :
    Set.ncard ((fun f : ℝ × ℝ → ℝ => sq.restrict f) '' Sol) = answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
