import Mathlib
open MeasureTheory Set
open scoped ENNReal

namespace PA

-- @@core
abbrev Space := EuclideanSpace ℝ (Fin 3)

abbrev Sphere := {x : Space // x ∈ Metric.sphere (0 : Space) 1}

noncomputable def surfaceMeasure : Measure Sphere :=
  (volume : Measure Space).toSphere

noncomputable def uniformSphere : Measure Sphere :=
  (surfaceMeasure Set.univ)⁻¹ • surfaceMeasure

noncomputable def sampleMeasure : Measure (Fin 4 → Sphere) :=
  Measure.pi (fun _ : Fin 4 => uniformSphere)

noncomputable abbrev answer : ℝ≥0∞ := 1 / 8

theorem statement :
    sampleMeasure {p | (0 : Space) ∈
      interior (convexHull ℝ (Set.range (fun i : Fin 4 => (p i).val)))} =
      answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
