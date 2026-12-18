import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer (a b : ℝ) : ℝ :=
  (Real.exp (a ^ 2 * b ^ 2) - 1) / (a * b)

theorem statement (a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    (∫ x in (0 : ℝ)..a, ∫ y in (0 : ℝ)..b,
      Real.exp (max (b ^ 2 * x ^ 2) (a ^ 2 * y ^ 2))) = answer a b := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ a b : ℝ, 0 < a ∧ 0 < b := by
  exact ⟨1, 1, by norm_num, by norm_num⟩

end PA
