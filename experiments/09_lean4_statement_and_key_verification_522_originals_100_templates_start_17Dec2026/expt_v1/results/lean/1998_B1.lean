import Mathlib

namespace PA

-- @@core
noncomputable def expression (x : ℝ) : ℝ :=
  ((x + 1 / x) ^ 6 - (x ^ 6 + 1 / x ^ 6) - 2) /
    ((x + 1 / x) ^ 3 + (x ^ 3 + 1 / x ^ 3))

noncomputable abbrev answer : ℝ := 6

theorem statement :
    IsLeast {y : ℝ | ∃ x : ℝ, 0 < x ∧ y = expression x} answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ x : ℝ, 0 < x := by
  exact ⟨1, by norm_num⟩

end PA
