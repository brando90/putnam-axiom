import Mathlib

open Real

namespace PA

-- @@core
/-- All template parameters (`a`, `b`) only rename variables, so `Dom` is `True` and the
key is the constant `2`. -/
def Dom : Prop := True

noncomputable abbrev answer : ℝ := 2

/-- The closed region bounded by the limaçon `r = a - b cos θ`, in Cartesian coordinates. -/
def limaconRegion (a b : ℝ) : Set (ℝ × ℝ) :=
  {p | ∃ r θ : ℝ, 0 ≤ r ∧ r ≤ a - b * Real.cos θ ∧ p = (r * Real.cos θ, r * Real.sin θ)}

/-- For `a > b > 0`, the limaçon is convex exactly when `a / b ≥ answer`. So the set of
admissible ratios is `[answer, ∞)` and its lower bound is `answer`. -/
theorem statement (_h : Dom) :
    ∀ a b : ℝ, 0 < b → b < a → (Convex ℝ (limaconRegion a b) ↔ answer ≤ a / b) := by
  sorry

-- @@nonvac
theorem nonvacuity : Dom ∧ ∃ a b : ℝ, 0 < b ∧ b < a :=
  ⟨trivial, 2, 1, by norm_num, by norm_num⟩

end PA
