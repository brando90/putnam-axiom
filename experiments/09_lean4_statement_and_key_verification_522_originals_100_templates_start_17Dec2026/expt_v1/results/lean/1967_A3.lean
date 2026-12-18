import Mathlib

namespace PA

-- @@core
/-- Least positive integer `a` such that some `a x^2 - b x + c` with integer coefficients
has two distinct zeros in `(0,1)`. -/
noncomputable abbrev answer : ℤ := 5

def Admissible (a : ℤ) : Prop :=
  ∃ b c : ℤ, ∃ r s : ℝ, 0 < r ∧ r < 1 ∧ 0 < s ∧ s < 1 ∧ r ≠ s ∧
    (a : ℝ) * r ^ 2 - (b : ℝ) * r + (c : ℝ) = 0 ∧
    (a : ℝ) * s ^ 2 - (b : ℝ) * s + (c : ℝ) = 0

theorem statement : IsLeast {a : ℤ | 0 < a ∧ Admissible a} answer := by sorry

-- @@nonvac
theorem nonvacuity : ∃ a : ℤ, 0 < a ∧ Admissible a :=
  ⟨6, by norm_num, 5, 1, 1/2, 1/3, by norm_num, by norm_num, by norm_num, by norm_num,
    by norm_num, by norm_num, by norm_num⟩

end PA
