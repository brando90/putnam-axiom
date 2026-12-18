import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 1 / 16

noncomputable def I (f : ℝ → ℝ) : ℝ :=
  ∫ x in (0 : ℝ)..1, x ^ 2 * f x

noncomputable def J (f : ℝ → ℝ) : ℝ :=
  ∫ x in (0 : ℝ)..1, x * (f x) ^ 2

theorem statement :
    IsGreatest {y : ℝ | ∃ f : ℝ → ℝ,
      ContinuousOn f (Set.Icc (0 : ℝ) 1) ∧ y = I f - J f} answer := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ f : ℝ → ℝ, ContinuousOn f (Set.Icc (0 : ℝ) 1) := by
  exact ⟨fun _ => 0, continuous_const.continuousOn⟩

example : True := trivial

end PA
