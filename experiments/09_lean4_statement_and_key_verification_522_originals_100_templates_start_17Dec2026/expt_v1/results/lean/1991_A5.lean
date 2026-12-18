import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 1 / 3

noncomputable def integralValue (y : ℝ) : ℝ :=
  ∫ x in (0 : ℝ)..y, Real.sqrt (x ^ 4 + (y - y ^ 2) ^ 2)

theorem statement :
    IsGreatest (integralValue '' Set.Icc (0 : ℝ) 1) answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ y : ℝ, y ∈ Set.Icc (0 : ℝ) 1 := by
  exact ⟨0, le_rfl, by norm_num⟩

example : True := trivial

end PA
