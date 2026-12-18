import Mathlib

open MeasureTheory

namespace PA

-- @@core

/-- Unit sphere in ℝ³. -/
abbrev S2 := Metric.sphere (0 : EuclideanSpace ℝ (Fin 3)) 1

/-- Surface (area) measure on the unit sphere, induced from Lebesgue measure on ℝ³. -/
noncomputable abbrev σ : Measure S2 := (volume : Measure (EuclideanSpace ℝ (Fin 3))).toSphere

noncomputable abbrev answer : ℝ := 4 / 3

/-- The average Euclidean (chord) distance between two independent uniformly
distributed points on the unit sphere equals `answer`. -/
theorem statement :
    (∫ p : S2, ∫ q : S2, dist p q ∂σ ∂σ) / ((σ Set.univ).toReal) ^ 2 = answer := by
  sorry

-- @@nonvac

example : True := trivial

end PA
