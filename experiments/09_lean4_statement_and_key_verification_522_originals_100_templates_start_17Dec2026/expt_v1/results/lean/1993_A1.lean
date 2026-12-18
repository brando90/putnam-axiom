import Mathlib

open Real

namespace PA

-- @@core
/-- The curve y = 2x - 3x^3. -/
noncomputable def f (x : ℝ) : ℝ := 2 * x - 3 * x ^ 3

noncomputable abbrev answer : ℝ := 4 / 9

/-- `c` is admissible iff the line `y = c` meets the curve in the first quadrant at two
points `0 < a < b`, and the area bounded by the y-axis, the line and the curve (on `[0,a]`)
equals the area under the curve and above the line (on `[a,b]`). -/
theorem statement :
    ∀ c : ℝ, (0 < c ∧ ∃ a b : ℝ, 0 < a ∧ a < b ∧ f a = c ∧ f b = c ∧
      (∫ x in (0:ℝ)..a, (c - f x)) = (∫ x in a..b, (f x - c))) ↔ c = answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ c a b : ℝ, 0 < c ∧ 0 < a ∧ a < b ∧ f a = c ∧ f b = c := by
  have h3 : Real.sqrt 3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  have hlo : (1:ℝ) < Real.sqrt 3 := by
    rw [show (1:ℝ) = Real.sqrt 1 by simp]
    exact Real.sqrt_lt_sqrt (by norm_num) (by norm_num)
  have hhi : Real.sqrt 3 < 3 := by nlinarith [Real.sqrt_nonneg 3]
  refine ⟨4/9, (Real.sqrt 3 - 1) / 3, 2/3, by norm_num, by linarith, by linarith, ?_, ?_⟩
  · unfold f
    have : Real.sqrt 3 ^ 3 = 3 * Real.sqrt 3 := by rw [pow_succ, h3]
    ring_nf
    rw [this, h3]; ring
  · unfold f; norm_num

end PA
