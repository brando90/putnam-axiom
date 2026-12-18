import Mathlib

open Real

namespace PA

-- @@core

/-- Reference key, as a relation between the polar coordinates `(r, θ)` of a point.
It depends on the parameter `a` of the hyperbola `x*y = a^2`. -/
noncomputable abbrev answer : ℝ → ℝ → ℝ → Prop :=
  fun a r θ => r ^ 2 = 2 * a ^ 2 * Real.sin (2 * θ)

/-- Feet of the perpendiculars from the origin (the center) to the tangent lines of
`x*y = a^2`. The tangent at `(h, k)` (with `h*k = a^2`) is `k*x + h*y = 2*h*k`. Its direction
vector is `(h, -k)`. The foot `p` lies on the tangent, and `p` is orthogonal to the
direction vector. -/
def footLocus (a : ℝ) : Set (ℝ × ℝ) :=
  {p | ∃ h k : ℝ, h * k = a ^ 2 ∧
      k * p.1 + h * p.2 = 2 * h * k ∧
      h * p.1 - k * p.2 = 0}

/-- The locus is the set of points other than the pole that have polar coordinates
`(r, θ)` satisfying the key relation. -/
theorem statement (a : ℝ) (ha : a ≠ 0) :
    footLocus a =
      {p : ℝ × ℝ | p ≠ (0, 0) ∧
        ∃ r θ : ℝ, p = (r * Real.cos θ, r * Real.sin θ) ∧ answer a r θ} := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ a : ℝ, a ≠ 0 := ⟨1, one_ne_zero⟩

end PA
