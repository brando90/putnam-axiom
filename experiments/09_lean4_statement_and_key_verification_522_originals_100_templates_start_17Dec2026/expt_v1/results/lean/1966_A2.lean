import Mathlib

namespace PA

-- @@core
/-- Stored key: the greatest lower bound is `1 / r^2`. -/
noncomputable abbrev answer : ℝ → ℝ := fun r => 1 / r ^ 2

/-- Sides `a b c` form a nondegenerate triangle with inradius `r`
(inradius = area / semiperimeter, area by Heron's formula). -/
def IsTriangleWithInradius (a b c r : ℝ) : Prop :=
  0 < a ∧ 0 < b ∧ 0 < c ∧ a < b + c ∧ b < a + c ∧ c < a + b ∧
  r = Real.sqrt (((a + b + c) / 2) * ((a + b + c) / 2 - a) *
        ((a + b + c) / 2 - b) * ((a + b + c) / 2 - c)) / ((a + b + c) / 2)

theorem statement (r : ℝ) (hr : 0 < r) :
    IsGLB {S : ℝ | ∃ a b c : ℝ, IsTriangleWithInradius a b c r ∧
      S = 1 / ((a + b + c) / 2 - a) ^ 2 + 1 / ((a + b + c) / 2 - b) ^ 2 +
          1 / ((a + b + c) / 2 - c) ^ 2} (answer r) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ r a b c : ℝ, 0 < r ∧ IsTriangleWithInradius a b c r := by
  refine ⟨1, 3, 4, 5, by norm_num, by norm_num, by norm_num, by norm_num,
    by norm_num, by norm_num, by norm_num, ?_⟩
  have h : ((3 + 4 + 5 : ℝ) / 2) * ((3 + 4 + 5) / 2 - 3) * ((3 + 4 + 5) / 2 - 4) *
      ((3 + 4 + 5) / 2 - 5) = 6 ^ 2 := by norm_num
  rw [h, Real.sqrt_sq (by norm_num)]
  norm_num

end PA
