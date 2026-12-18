import Mathlib

open MeasureTheory

namespace PA

-- @@core
/-- The answer as a function of the three given probabilities
`a = P(x = 70)`, `b = P(y = 70)`, `c = P(max(x,y) = 70)`. -/
noncomputable abbrev answer (a b c : ℝ) : ℝ := a + b - c

theorem statement {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) [IsProbabilityMeasure μ]
    (x y : Ω → ℝ) (hx : Measurable x) (hy : Measurable y) :
    (μ {ω | min (x ω) (y ω) = 70}).toReal =
      answer (μ {ω | x ω = 70}).toReal (μ {ω | y ω = 70}).toReal
        (μ {ω | max (x ω) (y ω) = 70}).toReal := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (Ω : Type) (_ : MeasurableSpace Ω) (μ : Measure Ω)
    (_ : IsProbabilityMeasure μ) (x y : Ω → ℝ), Measurable x ∧ Measurable y :=
  ⟨Unit, inferInstance, Measure.dirac (), inferInstance, fun _ => 70, fun _ => 70,
    measurable_const, measurable_const⟩

end PA
