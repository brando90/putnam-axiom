import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 18

theorem statement :
    IsGreatest {y : ℝ | ∃ x : ℝ, x ^ 4 + 36 ≤ 13 * x ^ 2 ∧ y = x ^ 3 - 3 * x} answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ x : ℝ, x ^ 4 + 36 ≤ 13 * x ^ 2 := ⟨3, by norm_num⟩

end PA
