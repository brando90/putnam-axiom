import Mathlib

open Complex

namespace PA

-- @@core

/-- Stored key: the sum of the three vertices of the triangle. -/
noncomputable abbrev answer : ℝ × ℝ := (0, 1)

/-- The set of real pairs `(b, c)` for which every complex root of `z^2 + b z + c` lies in the
open unit disk is the interior of a triangle with vertices `v₁, v₂, v₃`, and those vertices
sum to `answer`. -/
theorem statement :
    ∃ v₁ v₂ v₃ : ℝ × ℝ,
      {p : ℝ × ℝ | ∀ z : ℂ, z ^ 2 + (p.1 : ℂ) * z + (p.2 : ℂ) = 0 → ‖z‖ < 1}
        = interior (convexHull ℝ ({v₁, v₂, v₃} : Set (ℝ × ℝ)))
      ∧ v₁ + v₂ + v₃ = answer := by
  sorry

-- @@nonvac

example : True := trivial

end PA
