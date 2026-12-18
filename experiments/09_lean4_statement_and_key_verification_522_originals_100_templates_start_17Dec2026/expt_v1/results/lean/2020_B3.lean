import Mathlib
open MeasureTheory
open scoped ENNReal

namespace PA
-- @@core
noncomputable abbrev answer (δ : ℝ) : ℝ := 1 - Real.log δ

-- Lebesgue measure restricted to [0,1] has total mass one.
noncomputable def unitUniform : Measure ℝ :=
  volume.restrict (Set.Icc 0 1)

instance : IsProbabilityMeasure unitUniform := by
  constructor
  simp [unitUniform, Real.volume_Icc]

-- Coordinates are independent uniform draws on [0,1].
noncomputable def pathMeasure : Measure (ℕ → ℝ) :=
  Measure.infinitePi (fun _ : ℕ => unitUniform)

-- Scaling the fresh uniform draw gives the required conditional distribution.
def x (ω : ℕ → ℝ) : ℕ → ℝ
  | 0 => 1
  | n + 1 => x ω n * ω n

-- A path that never crosses the threshold has hitting time infinity.
noncomputable def Z (δ : ℝ) (ω : ℕ → ℝ) : ℝ≥0∞ :=
  sInf {t : ℝ≥0∞ | ∃ n : ℕ, t = (n : ℝ≥0∞) ∧ x ω n < δ}

theorem statement (δ : ℝ) (hδ0 : 0 < δ) (hδ1 : δ < 1) :
    (∫⁻ ω, Z δ ω ∂pathMeasure) = ENNReal.ofReal (answer δ) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ δ : ℝ, 0 < δ ∧ δ < 1 := by
  refine ⟨1 / 2, ?_⟩
  norm_num

end PA
