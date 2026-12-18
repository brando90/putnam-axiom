import Mathlib

open Filter

namespace PA

-- @@core
noncomputable abbrev answer (a : ℝ) : ℝ := max a 1

theorem statement (a : ℝ) (ha : 0 < a) (ha1 : a ≠ 1) :
    Tendsto
      (fun x : ℝ =>
        Real.rpow ((1 / x) * ((Real.rpow a x - 1) / (a - 1))) (1 / x))
      atTop (nhds (answer a)) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ a : ℝ, 0 < a ∧ a ≠ 1 := by
  exact ⟨2, by norm_num, by norm_num⟩

end PA
