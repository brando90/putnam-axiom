import Mathlib

open Real

namespace PA

-- @@core
/-- Exact perimeter of the ellipse with semi-axes `a`, `b` (x = a cos t, y = b sin t). -/
noncomputable def perimeter (a b : ℝ) : ℝ :=
  ∫ t in (0:ℝ)..(2 * Real.pi), Real.sqrt (a ^ 2 * Real.sin t ^ 2 + b ^ 2 * Real.cos t ^ 2)

/-- The two candidate approximations. -/
noncomputable def approxAM (a b : ℝ) : ℝ := Real.pi * (a + b)
noncomputable def approxGM (a b : ℝ) : ℝ := 2 * Real.pi * Real.sqrt (a * b)

/-- Stored key: π(a+b). -/
noncomputable abbrev answer : ℝ → ℝ → ℝ := approxAM

/-- The other candidate (the one not chosen by the key). -/
noncomputable abbrev other : ℝ → ℝ → ℝ := approxGM

/-- For `b/a` sufficiently close to 1 (and `b ≠ a`), the key is strictly nearer to the
true perimeter than the other candidate. -/
theorem statement :
    ∃ δ > 0, ∀ a b : ℝ, 0 < a → 0 < b → b ≠ a → |b / a - 1| < δ →
      |perimeter a b - answer a b| < |perimeter a b - other a b| := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ a b : ℝ, 0 < a ∧ 0 < b ∧ b ≠ a ∧ |b / a - 1| < 1 := by
  refine ⟨2, 3, by norm_num, by norm_num, by norm_num, ?_⟩
  rw [abs_lt]; constructor <;> norm_num

end PA
