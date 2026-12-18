import Mathlib
open MeasureTheory
namespace PA
-- @@core
/-- The part of the larger cylinder `x²+z²=R²` lying inside the smaller solid cylinder `x²+y²≤r²`. -/
def surf (r R : ℝ) : Set (EuclideanSpace ℝ (Fin 3)) :=
  {p | p 0 ^ 2 + p 2 ^ 2 = R ^ 2 ∧ p 0 ^ 2 + p 1 ^ 2 ≤ r ^ 2}

noncomputable abbrev answer (r R : ℝ) : ℝ :=
  8 * r ^ 2 * ∫ v in (0:ℝ)..1,
    (1 - v ^ 2) / Real.sqrt ((1 - v ^ 2) * (1 - (r / R) ^ 2 * v ^ 2))

/-- Surface area = (π/4) · (unnormalized) 2-dimensional Hausdorff measure in Euclidean ℝ³. -/
theorem statement (r R : ℝ) (hr : 0 < r) (hrR : r ≤ R) :
    Real.pi / 4 * (μH[2] (surf r R)).toReal = answer r R := by sorry
-- @@nonvac
theorem nonvacuity : ∃ r R : ℝ, 0 < r ∧ r ≤ R := ⟨1, 1, one_pos, le_rfl⟩
end PA
