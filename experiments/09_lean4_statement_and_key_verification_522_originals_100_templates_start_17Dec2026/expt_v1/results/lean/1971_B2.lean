import Mathlib

namespace PA

-- @@core
/-- Reference key: F(x) = (x^3 - x^2 - 1) / (2 x (x - 1)), for x ≠ 0, 1. -/
noncomputable abbrev answer : ℝ → ℝ := fun x => (x ^ 3 - x ^ 2 - 1) / (2 * x * (x - 1))

/-- A function on ℝ \ {0,1} is modeled as `F : ℝ → ℝ` whose values at 0 and 1 are ignored.
`F` satisfies the functional equation on ℝ \ {0,1} iff it agrees with `answer` there. -/
theorem statement (F : ℝ → ℝ) :
    (∀ x : ℝ, x ≠ 0 → x ≠ 1 → F x + F ((x - 1) / x) = 1 + x) ↔
      (∀ x : ℝ, x ≠ 0 → x ≠ 1 → F x = answer x) := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ F : ℝ → ℝ, ∀ x : ℝ, x ≠ 0 → x ≠ 1 → F x + F ((x - 1) / x) = 1 + x := by
  refine ⟨answer, fun x h0 h1 => ?_⟩
  have h1' : x - 1 ≠ 0 := sub_ne_zero.mpr h1
  simp only [answer]
  field_simp
  ring

end PA
