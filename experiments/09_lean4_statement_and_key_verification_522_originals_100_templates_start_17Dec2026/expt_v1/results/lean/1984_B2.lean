import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 8

theorem statement :
    IsLeast
      {z : ℝ | ∃ u v : ℝ,
        0 < u ∧ u < Real.sqrt 2 ∧ 0 < v ∧
        z = (u - v) ^ 2 + (Real.sqrt (2 - u ^ 2) - 9 / v) ^ 2}
      answer := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ u v : ℝ, 0 < u ∧ u < Real.sqrt 2 ∧ 0 < v := by
  refine ⟨1, 3, by norm_num, ?_, by norm_num⟩
  have hs : (Real.sqrt (2 : ℝ)) ^ 2 = 2 :=
    Real.sq_sqrt (by norm_num)
  have hn := Real.sqrt_nonneg (2 : ℝ)
  nlinarith

end PA
