import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 1 / 2

theorem statement :
    IsLeast {c : ℝ | ∀ x : ℝ,
      (Real.exp x + Real.exp (-x)) / 2 ≤ Real.exp (c * x ^ 2)} answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
