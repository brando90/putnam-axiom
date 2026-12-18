import Mathlib

open MeasureTheory

namespace PA

-- @@core
noncomputable def outerArcLength (D : Set (EuclideanSpace ℝ (Fin 2)))
    (δ : ℝ) (p : EuclideanSpace ℝ (Fin 2)) : ℝ :=
  ENNReal.toReal (MeasureTheory.Measure.hausdorffMeasure 1 (Metric.sphere p δ \ D))

noncomputable abbrev answer : ℝ → ℝ := fun r => 4 * Real.pi * r

theorem statement
    (r : ℝ) (hr : 0 < r)
    (c : EuclideanSpace ℝ (Fin 2))
    (D : Set (EuclideanSpace ℝ (Fin 2)))
    (hD : Metric.ball c r ⊆ D ∧ D ⊆ Metric.closedBall c r) :
    Filter.Tendsto
      (fun δ : ℝ => (1 / δ ^ 2) * (∫ p in D, outerArcLength D δ p))
      (nhdsWithin 0 (Set.Ioi 0))
      (nhds (answer r)) := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ (r : ℝ) (c : EuclideanSpace ℝ (Fin 2)) (D : Set (EuclideanSpace ℝ (Fin 2))),
      0 < r ∧ Metric.ball c r ⊆ D ∧ D ⊆ Metric.closedBall c r := by
  refine ⟨1, ⟨0, ⟨Metric.closedBall 0 1, ⟨zero_lt_one, ⟨?_, ?_⟩⟩⟩⟩⟩
  · intro x hx
    exact le_of_lt hx
  · intro x hx
    exact hx

end PA
