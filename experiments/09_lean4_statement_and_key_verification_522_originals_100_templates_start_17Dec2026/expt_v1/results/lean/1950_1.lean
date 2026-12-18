import Mathlib

open Real

namespace PA

-- @@core

/-- The closed region bounded by the limaçon `r = a - b cos θ`, as a subset of the plane `ℝ × ℝ`.
When `a > b > 0` we have `r > 0` for every `θ`, so the limaçon is a simple closed curve around
the origin and this region is star-shaped from the origin. -/
def limaconRegion (a b : ℝ) : Set (ℝ × ℝ) :=
  {p | ∃ r θ : ℝ, 0 ≤ r ∧ r ≤ a - b * Real.cos θ ∧ p = (r * Real.cos θ, r * Real.sin θ)}

noncomputable abbrev answer : ℝ := 2

/-- The set of ratios `a / b` (with `a > b > 0`) for which the limaçon is convex
(the region it bounds is convex) has least element `answer`. -/
theorem statement :
    IsLeast {t : ℝ | ∃ a b : ℝ, b < a ∧ 0 < b ∧ t = a / b ∧ Convex ℝ (limaconRegion a b)} answer := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ a b : ℝ, b < a ∧ 0 < b :=
  ⟨2, 1, by norm_num, by norm_num⟩

end PA
