import Mathlib

open Set

namespace PA

-- @@core

/-- Reference key: m n (m-1)(n-1)/4, as a rational. -/
noncomputable abbrev answer (m n : ℕ) : ℚ :=
  ((m : ℚ) * n * ((m : ℚ) - 1) * ((n : ℚ) - 1)) / 4

/-- The segment joining the `i`-th point `(a i, 0)` of the X-axis to the `j`-th point
`(0, b j)` of the Y-axis, with its endpoints removed. -/
def seg {m n : ℕ} (a : Fin m → ℝ) (b : Fin n → ℝ) (s : Fin m × Fin n) : Set (ℝ × ℝ) :=
  openSegment ℝ ((a s.1, 0) : ℝ × ℝ) ((0, b s.2) : ℝ × ℝ)

/-- Intersection points (exclusive of endpoints) of two distinct segments. -/
def crossings {m n : ℕ} (a : Fin m → ℝ) (b : Fin n → ℝ) : Set (ℝ × ℝ) :=
  {p | ∃ s t : Fin m × Fin n, s ≠ t ∧ p ∈ seg a b s ∧ p ∈ seg a b t}

theorem statement (m n : ℕ) (a : Fin m → ℝ) (b : Fin n → ℝ)
    (ha : Function.Injective a) (hb : Function.Injective b)
    (ha0 : ∀ i, 0 < a i) (hb0 : ∀ j, 0 < b j)
    (hconc : ∀ (p : ℝ × ℝ) (s t u : Fin m × Fin n), s ≠ t → s ≠ u → t ≠ u →
      ¬ (p ∈ seg a b s ∧ p ∈ seg a b t ∧ p ∈ seg a b u)) :
    (crossings a b).Finite ∧ ((crossings a b).ncard : ℚ) = answer m n := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ (m n : ℕ) (a : Fin m → ℝ) (b : Fin n → ℝ),
    Function.Injective a ∧ Function.Injective b ∧
    (∀ i, 0 < a i) ∧ (∀ j, 0 < b j) ∧
    (∀ (p : ℝ × ℝ) (s t u : Fin m × Fin n), s ≠ t → s ≠ u → t ≠ u →
      ¬ (p ∈ seg a b s ∧ p ∈ seg a b t ∧ p ∈ seg a b u)) := by
  refine ⟨1, 1, fun _ => 1, fun _ => 1, ?_, ?_, ?_, ?_, ?_⟩
  · intro x y _; exact Subsingleton.elim x y
  · intro x y _; exact Subsingleton.elim x y
  · intro _; norm_num
  · intro _; norm_num
  · intro p s t u hst _ _ _
    exact hst (Subsingleton.elim s t)

end PA
