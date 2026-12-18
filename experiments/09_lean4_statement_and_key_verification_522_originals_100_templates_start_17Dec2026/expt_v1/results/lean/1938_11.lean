import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ → ℝ := fun m => 3 * Real.sqrt 3 * |m|

def parabola (m : ℝ) : Set (ℝ × ℝ) :=
  {p | p.2 ^ 2 = 2 * m * p.1}

def IsTangentVectorAt (S : Set (ℝ × ℝ)) (A w : ℝ × ℝ) : Prop :=
  ∃ γ : ℝ → ℝ × ℝ, (∀ t, γ t ∈ S) ∧ γ 0 = A ∧ HasDerivAt γ w 0

def IsNormalChordAt (S : Set (ℝ × ℝ)) (A B : ℝ × ℝ) : Prop :=
  A ∈ S ∧ B ∈ S ∧ A ≠ B ∧
    (∀ w : ℝ × ℝ, IsTangentVectorAt S A w → (B.1 - A.1) * w.1 + (B.2 - A.2) * w.2 = 0)

noncomputable def euclidDist (A B : ℝ × ℝ) : ℝ :=
  Real.sqrt ((B.1 - A.1) ^ 2 + (B.2 - A.2) ^ 2)

theorem statement (m : ℝ) (hm : m ≠ 0) :
    IsLeast
      {L : ℝ | ∃ A B : ℝ × ℝ,
        (IsNormalChordAt (parabola m) A B ∨ IsNormalChordAt (parabola m) B A) ∧
        L = euclidDist A B}
      (answer m) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ m : ℝ, m ≠ 0 :=
  ⟨1, one_ne_zero⟩

end PA
