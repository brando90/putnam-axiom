import Mathlib

namespace PA

-- @@core

noncomputable abbrev answer (k b : ℝ) : ℝ :=
  Real.arccos ((2 / 3 : ℝ) * (k / b) + (1 / 3 : ℝ) * (b / k))

-- Adopt the source solution's explicit non-vertical qualification.
-- Wall x = 0; B = (x, 0), A = (0, a), C = (0, c).
-- R is the wall reaction; T is the string tension.
def equilibriumAngles (k b w : ℝ) : Set ℝ :=
  {θ | ∃ x a c R T : ℝ,
    0 < x ∧
    0 < a ∧
    a < c ∧
    x ^ 2 + a ^ 2 = (2 * k) ^ 2 ∧
    x ^ 2 + c ^ 2 = (2 * b) ^ 2 ∧
    0 ≤ R ∧
    0 ≤ T ∧
    R = T * x / (2 * b) ∧
    T * c / (2 * b) = w ∧
    a * R = w * x / 2 ∧
    θ = Real.arccos ((x ^ 2 + a * c) / (4 * k * b))}

theorem statement :
    ∀ k b w : ℝ,
      0 < k → 0 < b → 0 < w →
      (equilibriumAngles k b w).Nonempty →
      equilibriumAngles k b w = {answer k b} := by
  sorry

-- @@nonvac

theorem nonvacuity :
    ∃ k b w : ℝ,
      0 < k ∧ 0 < b ∧ 0 < w ∧
      (equilibriumAngles k b w).Nonempty := by
  have h2 : 0 < Real.sqrt 2 := by positivity
  have h5 : 0 < Real.sqrt 5 := by positivity
  refine ⟨Real.sqrt 2, Real.sqrt 5, 2, h2, h5, by norm_num, ?_⟩
  refine ⟨Real.arccos ((2 ^ 2 + 2 * 4) /
    (4 * Real.sqrt 2 * Real.sqrt 5)), ?_⟩
  refine ⟨2, 2, 4, 1, Real.sqrt 5, ?_, ?_, ?_, ?_, ?_, ?_,
    le_of_lt h5, ?_, ?_, ?_, rfl⟩
  · norm_num
  · norm_num
  · norm_num
  · norm_num [mul_pow, Real.sq_sqrt]
  · norm_num [mul_pow, Real.sq_sqrt]
  · norm_num
  · field_simp [ne_of_gt h5]; ring
  · field_simp [ne_of_gt h5]; ring
  · norm_num

end PA
