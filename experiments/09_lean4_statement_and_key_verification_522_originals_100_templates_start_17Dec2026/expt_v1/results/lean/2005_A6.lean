import Mathlib

open MeasureTheory Real EuclideanGeometry

namespace PA

-- @@core

/-- The point on the unit circle at fraction `t` of a full turn. -/
noncomputable def circlePt (t : ℝ) : ℂ := Complex.exp (2 * (Real.pi : ℂ) * (t : ℂ) * Complex.I)

/-- The vertex angle of the inscribed convex polygon at `P i` is acute.  For points in convex
position the vertex angle at `P i` is the largest angle `∠ P j (P i) P k` over other
vertices `j, k`, so it is acute iff every such angle is `< π/2`. -/
def AcuteAt {n : ℕ} (θ : Fin n → ℝ) (i : Fin n) : Prop :=
  ∀ j k : Fin n, j ≠ i → k ≠ i →
    ∠ (circlePt (θ j)) (circlePt (θ i)) (circlePt (θ k)) < Real.pi / 2

/-- Configurations (positions as fractions of the circle, uniform on `[0,1]^n`) with at least
one acute vertex angle. -/
def acuteSet (n : ℕ) : Set (Fin n → ℝ) :=
  {θ | (∀ i, θ i ∈ Set.Icc (0 : ℝ) 1) ∧ ∃ i, AcuteAt θ i}

noncomputable abbrev answer : ℕ → ℝ := fun n => (n : ℝ) * ((n : ℝ) - 2) * (2 : ℝ) ^ (-(n : ℤ) + 1)

theorem statement (n : ℕ) (hn : 4 ≤ n) :
    (volume (acuteSet n)).toReal = answer n := by sorry

-- @@nonvac

theorem nonvacuity : ∃ n : ℕ, 4 ≤ n := ⟨4, le_refl 4⟩

end PA
