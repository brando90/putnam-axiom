import Mathlib

namespace PA

-- @@core
abbrev Dom : Prop := True

noncomputable abbrev answer : ℕ := 3

def HasInscribedRegularTetrahedron (N : ℕ) : Prop :=
  ∃ (x y z : Fin 4 → ℤ),
    (∀ i : Fin 4, (x i : ℝ) ^ 2 + (y i : ℝ) ^ 2 + (z i : ℝ) ^ 2 = (N : ℝ)) ∧
    ∃ s : ℝ, 0 < s ∧
      ∀ (i j : Fin 4), i ≠ j →
        Real.sqrt (((x i : ℝ) - (x j : ℝ)) ^ 2 +
          ((y i : ℝ) - (y j : ℝ)) ^ 2 +
          ((z i : ℝ) - (z j : ℝ)) ^ 2) = s

theorem statement (h : Dom) :
    IsLeast {N : ℕ | 0 < N ∧ HasInscribedRegularTetrahedron N} answer := by
  sorry

-- @@nonvac
theorem nonvacuity : Dom := trivial

end PA
