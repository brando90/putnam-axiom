import Mathlib

namespace PA

-- @@core
abbrev Point := Fin 3 → ℤ

def normSq (p : Point) : ℤ := ∑ k, p k ^ 2

def distSq (p q : Point) : ℤ := ∑ k, (p k - q k) ^ 2

def HasIntegerTetrahedron (N : ℕ) : Prop :=
  ∃ v : Fin 4 → Point, ∃ d : ℤ,
    0 < d ∧
    (∀ i, normSq (v i) = (N : ℤ)) ∧
    (∀ i j, i ≠ j → distSq (v i) (v j) = d)

noncomputable abbrev answer : ℕ := 3

theorem statement :
    IsLeast {N : ℕ | 0 < N ∧ HasIntegerTetrahedron N} answer := by
  sorry

-- @@nonvac
example : True := trivial

theorem nonvacuity : ∃ N : ℕ, 0 < N ∧ HasIntegerTetrahedron N := by
  refine ⟨3, by decide, ?_⟩
  refine ⟨![![1, 1, 1], ![1, -1, -1], ![-1, 1, -1], ![-1, -1, 1]],
    8, by decide, ?_, ?_⟩ <;> decide

end PA
