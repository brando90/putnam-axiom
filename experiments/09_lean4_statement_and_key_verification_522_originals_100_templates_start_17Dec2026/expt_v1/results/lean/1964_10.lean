import Mathlib

namespace PA

-- @@core

/-- The unit sphere in ℝ³ (coordinates `x 0, x 1, x 2`, product topology = Euclidean topology). -/
def sphere : Set (Fin 3 → ℝ) := {x | x 0 ^ 2 + x 1 ^ 2 + x 2 ^ 2 = 1}

/-- The great circle with normal vector `v`. -/
def greatCircle (v : Fin 3 → ℝ) : Set (Fin 3 → ℝ) :=
  {x | x ∈ sphere ∧ v 0 * x 0 + v 1 * x 1 + v 2 * x 2 = 0}

/-- The complement in the sphere of the union of the great circles `v i`. -/
def regions {n : ℕ} (v : Fin n → Fin 3 → ℝ) : Set (Fin 3 → ℝ) :=
  {x | x ∈ sphere ∧ ∀ i, x ∉ greatCircle (v i)}

noncomputable abbrev answer : ℕ → ℕ := fun n => n ^ 2 - n + 2

theorem statement (n : ℕ) (hn : 1 ≤ n) (v : Fin n → Fin 3 → ℝ)
    (hv : ∀ i, v i ≠ 0)
    (hdist : ∀ i j, i ≠ j → greatCircle (v i) ≠ greatCircle (v j))
    (hno3 : ∀ i j k, i ≠ j → j ≠ k → i ≠ k →
      greatCircle (v i) ∩ greatCircle (v j) ∩ greatCircle (v k) = ∅) :
    Nat.card (ConnectedComponents (regions v)) = answer n := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ (n : ℕ) (_ : 1 ≤ n) (v : Fin n → Fin 3 → ℝ),
    (∀ i, v i ≠ 0) ∧
    (∀ i j, i ≠ j → greatCircle (v i) ≠ greatCircle (v j)) ∧
    (∀ i j k, i ≠ j → j ≠ k → i ≠ k →
      greatCircle (v i) ∩ greatCircle (v j) ∩ greatCircle (v k) = ∅) := by
  refine ⟨1, le_refl 1, fun _ => ![1, 0, 0], ?_, ?_, ?_⟩
  · intro i h
    have := congrFun h 0
    simp at this
  · intro i j hij
    exact absurd (Subsingleton.elim i j) hij
  · intro i j k hij
    exact absurd (Subsingleton.elim i j) hij

end PA
