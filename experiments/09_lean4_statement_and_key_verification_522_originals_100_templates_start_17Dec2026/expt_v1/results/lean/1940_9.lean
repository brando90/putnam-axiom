import Mathlib

open Real

namespace PA

-- @@core

/-- Reference key, written as a condition on the launch angle α:
    sin α · log(sec α + tan α) = 1. -/
noncomputable abbrev answer : ℝ → Prop :=
  fun α => Real.sin α * Real.log (1 / Real.cos α + Real.tan α) = 1

/-- Launch speed v0 > 0 and gravity g > 0. The trajectory is x(t) = v0 t cos α and
    y(t) = v0 t sin α - g t²/2. It returns to its starting height at T = 2 v0 sin α / g.
    The path length is S(α) = ∫₀ᵀ √(x'(t)² + y'(t)²) dt. The statement says: for
    α ∈ [0, π/2], S attains its maximum over [0, π/2] at α exactly when the key's
    condition holds. -/
theorem statement (v0 g : ℝ) (hv : 0 < v0) (hg : 0 < g) :
    let S : ℝ → ℝ := fun α =>
      ∫ t in (0:ℝ)..(2 * v0 * Real.sin α / g),
        Real.sqrt ((deriv (fun s => v0 * s * Real.cos α) t) ^ 2
          + (deriv (fun s => v0 * s * Real.sin α - g * s ^ 2 / 2) t) ^ 2)
    ∀ α ∈ Set.Icc (0:ℝ) (Real.pi / 2),
      (IsMaxOn S (Set.Icc (0:ℝ) (Real.pi / 2)) α ↔ answer α) := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ v0 g : ℝ, 0 < v0 ∧ 0 < g :=
  ⟨1, 1, one_pos, one_pos⟩

end PA
