import Mathlib

open MeasureTheory Real

namespace PA

-- @@core
/-- Hypervolume of the open 4-ball of radius `r`. -/
noncomputable abbrev answer (r : ℝ) : ℝ := Real.pi ^ 2 * r ^ 4 / 2

/-- The Lebesgue hypervolume of the interior `x^2 + y^2 + z^2 + t^2 < r^2` in `ℝ^4`
(modelled as `Fin 4 → ℝ` with its product Lebesgue measure) equals `π^2 r^4 / 2`. -/
theorem statement (r : ℝ) (hr : 0 < r) :
    volume {p : Fin 4 → ℝ | (p 0) ^ 2 + (p 1) ^ 2 + (p 2) ^ 2 + (p 3) ^ 2 < r ^ 2}
      = ENNReal.ofReal (answer r) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ r : ℝ, 0 < r := ⟨1, one_pos⟩

end PA
