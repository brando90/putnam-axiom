import Mathlib

open Set

namespace PA

-- @@core
/-- The set of values `|P'(0)|` over quadratic (degree exactly 2) real polynomials
`P x = a x^2 + b x + c` with `|P x| ≤ 1` on `[0,1]`; note `P'(0) = b`. -/
def V : Set ℝ :=
  {y | ∃ a b c : ℝ, a ≠ 0 ∧ (∀ x ∈ Icc (0:ℝ) 1, |a * x ^ 2 + b * x + c| ≤ 1) ∧
    y = |deriv (fun x : ℝ => a * x ^ 2 + b * x + c) 0|}

noncomputable abbrev answer : ℝ := 8

theorem statement : IsLUB V answer := by sorry

-- @@nonvac
theorem nonvacuity : ∃ a b c : ℝ, a ≠ 0 ∧ (∀ x ∈ Icc (0:ℝ) 1, |a * x ^ 2 + b * x + c| ≤ 1) := by
  refine ⟨8, -8, 1, by norm_num, ?_⟩
  rintro x ⟨h0, h1⟩
  rw [abs_le]
  constructor <;> nlinarith [sq_nonneg (x - 1/2), mul_nonneg h0 (sub_nonneg.mpr h1)]

end PA
