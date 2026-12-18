import Mathlib

namespace PA

-- NOTES: Standard mechanics reading: physical parameters satisfy a > 0, ω > 0, g > 0;
-- the roadway is horizontal at y = 0; a point on the tire rim of the rolling wheel
-- follows the cycloid (tireX, tireY); detachment at time t₀ launches a free point
-- projectile under uniform downward gravity g for elapsed flight time τ ≥ 0.

-- @@core
noncomputable def tireX (a ω t : ℝ) : ℝ :=
  a * ω * t - a * Real.sin (ω * t)

noncomputable def tireY (a ω t : ℝ) : ℝ :=
  a * (1 - Real.cos (ω * t))

noncomputable def projectilePos (a ω g t₀ τ : ℝ) : ℝ × ℝ :=
  (tireX a ω t₀ + deriv (tireX a ω) t₀ * τ,
   tireY a ω t₀ + deriv (tireY a ω) t₀ * τ - (1 / 2 : ℝ) * g * τ ^ 2)

noncomputable abbrev answer : ℝ → ℝ → ℝ → ℝ :=
  fun a ω g => (1 / (2 * g)) * (a * ω + g * ω⁻¹) ^ 2

theorem statement
    (a ω g : ℝ)
    (ha : 0 < a)
    (hω : 0 < ω)
    (hg : 0 < g)
    (h : a * ω ^ 2 > g) :
    IsGreatest
      {y : ℝ | ∃ t₀ τ : ℝ, 0 ≤ τ ∧ y = (projectilePos a ω g t₀ τ).2}
      (answer a ω g) := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ a ω g : ℝ, 0 < a ∧ 0 < ω ∧ 0 < g ∧ a * ω ^ 2 > g :=
  ⟨(2 : ℝ), (2 : ℝ), (1 : ℝ), by norm_num, by norm_num, by norm_num, by norm_num⟩

end PA
