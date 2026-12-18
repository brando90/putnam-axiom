import Mathlib

open Real

namespace PA

-- @@core
/-- Reference key: √3. -/
noncomputable abbrev answer : ℝ := Real.sqrt 3

/-- `c` is a valid lower bound if, for every 6 distinct points in the Euclidean plane,
some pairwise distance is at least `c` times some positive pairwise distance.
For `c ≥ 0` this is equivalent to (longest distance)/(shortest distance) ≥ c. -/
def ValidBound (c : ℝ) : Prop :=
  ∀ p : Fin 6 → EuclideanSpace ℝ (Fin 2), Function.Injective p →
    ∃ i j k l : Fin 6, k ≠ l ∧ c * dist (p k) (p l) ≤ dist (p i) (p j)

/-- The bound obtained from the 120° fact: for any 6 distinct points in the plane,
(longest distance)/(shortest distance) ≥ √3. -/
theorem statement : ValidBound answer := by sorry

-- @@nonvac
theorem nonvacuity : ∃ p : Fin 6 → EuclideanSpace ℝ (Fin 2), Function.Injective p := by
  refine ⟨fun i => EuclideanSpace.single 0 ((i : ℕ) : ℝ), ?_⟩
  intro i j h
  have h2 := congrArg (fun v : EuclideanSpace ℝ (Fin 2) => v 0) h
  simp at h2
  exact Fin.ext h2

end PA
