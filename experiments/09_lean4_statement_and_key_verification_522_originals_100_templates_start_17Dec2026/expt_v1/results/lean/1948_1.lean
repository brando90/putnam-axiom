import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := Real.sqrt 13

theorem statement :
    IsGreatest {r : ℝ | ∃ z : ℂ, ‖z‖ = 1 ∧ r = ‖z ^ 3 - z + 2‖} answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ r : ℝ, ∃ z : ℂ, ‖z‖ = 1 ∧ r = ‖z ^ 3 - z + 2‖ :=
  ⟨‖(1 : ℂ) ^ 3 - (1 : ℂ) + 2‖, 1, norm_one, rfl⟩

end PA
