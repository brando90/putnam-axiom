import Mathlib
open Real
namespace PA
-- @@core
noncomputable abbrev answer : ℝ := 2 * Real.sqrt 2 - 1

/-- Minimum of |sin x + cos x + tan x + cot x + sec x + csc x| over the real x where every
term is defined (sin x ≠ 0 and cos x ≠ 0). sec and csc are written as 1/cos and 1/sin. -/
theorem statement :
    IsLeast {y : ℝ | ∃ x : ℝ, Real.sin x ≠ 0 ∧ Real.cos x ≠ 0 ∧
      y = |Real.sin x + Real.cos x + Real.tan x + Real.cot x + 1 / Real.cos x + 1 / Real.sin x|}
      answer := by sorry
-- @@nonvac
theorem nonvacuity : ∃ x : ℝ, Real.sin x ≠ 0 ∧ Real.cos x ≠ 0 := by
  refine ⟨Real.pi / 4, ?_, ?_⟩
  · rw [Real.sin_pi_div_four]; positivity
  · rw [Real.cos_pi_div_four]; positivity
end PA
