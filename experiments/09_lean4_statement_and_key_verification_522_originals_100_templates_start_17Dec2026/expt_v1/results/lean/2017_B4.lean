import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := (Real.log 2) ^ 2

noncomputable def summand (k : ℕ) : ℝ :=
  3 * (Real.log (4 * (k : ℝ) + 2) / (4 * (k : ℝ) + 2)) -
    Real.log (4 * (k : ℝ) + 3) / (4 * (k : ℝ) + 3) -
    Real.log (4 * (k : ℝ) + 4) / (4 * (k : ℝ) + 4) -
    Real.log (4 * (k : ℝ) + 5) / (4 * (k : ℝ) + 5)

theorem statement : HasSum summand answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
