import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 12 - 8 * Real.sqrt 2

noncomputable def objective (r s t : ℝ) : ℝ :=
  (r - 1)^2 + (s / r - 1)^2 + (t / s - 1)^2 + (4 / t - 1)^2

theorem statement :
    IsLeast {v : ℝ | ∃ r s t : ℝ,
      (1 ≤ r ∧ r ≤ s ∧ s ≤ t ∧ t ≤ 4) ∧ v = objective r s t}
      answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ r s t : ℝ,
    1 ≤ r ∧ r ≤ s ∧ s ≤ t ∧ t ≤ 4 := by
  refine ⟨1, 1, 1, ?_⟩
  norm_num

end PA
