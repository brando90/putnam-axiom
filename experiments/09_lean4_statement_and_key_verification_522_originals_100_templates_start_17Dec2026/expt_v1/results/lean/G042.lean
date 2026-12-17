import Mathlib

namespace PA

-- @@core
/-- Points of ℝ³. -/
abbrev E3 := EuclideanSpace ℝ (Fin 3)

/-- The unit sphere. -/
def S2 : Set E3 := Metric.sphere (0 : E3) 1

/-- Great-circle (shortest) distance on the unit sphere. -/
noncomputable def gdist (P Q : E3) : ℝ := Real.arccos (@inner ℝ _ _ P Q)

/-- The spherical ellipse with foci `A`, `B` and constant `c`. -/
def sphEllipse (A B : E3) (c : ℝ) : Set E3 :=
  {P | P ∈ S2 ∧ gdist P A + gdist P B = c}

/-- A real (non-degenerate) circle on the unit sphere: intersection with a plane
`⟪P, n⟫ = h` at distance `|h| < 1` from the center. -/
def IsSphCircle (C : Set E3) : Prop :=
  ∃ n : E3, ∃ h : ℝ, ‖n‖ = 1 ∧ |h| < 1 ∧ C = {P | P ∈ S2 ∧ (@inner ℝ _ _ P n) = h}

/-- All parameters (letters A, B, P) are rename-only. -/
def Dom : Prop := True

noncomputable abbrev answer : ℝ := Real.pi

/-- For distinct, non-antipodal foci on the unit sphere, the spherical ellipse with
constant `c` is a circle exactly when `c = answer`. -/
theorem statement (_hD : Dom) (A B : E3) (hA : A ∈ S2) (hB : B ∈ S2)
    (hAB : A ≠ B) (hAB' : A ≠ -B) :
    ∀ c : ℝ, IsSphCircle (sphEllipse A B c) ↔ c = answer := by
  sorry

-- @@nonvac
theorem nonvacuity : Dom ∧ ∃ A B : E3, A ∈ S2 ∧ B ∈ S2 ∧ A ≠ B ∧ A ≠ -B := by
  refine ⟨trivial, EuclideanSpace.single 0 1, EuclideanSpace.single 1 1, ?_, ?_, ?_, ?_⟩
  · simp [S2]
  · simp [S2]
  · intro h
    have := congrArg (fun v : E3 => v 0) h
    simp at this
  · intro h
    have := congrArg (fun v : E3 => v 0) h
    simp at this

end PA
