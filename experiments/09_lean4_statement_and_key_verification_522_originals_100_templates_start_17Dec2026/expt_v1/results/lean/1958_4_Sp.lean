import Mathlib

namespace PA

-- @@core
def ValidAssignment (A B C D : ℕ) : Prop :=
  0 < A ∧ 0 < B ∧ 0 < C ∧ 0 < D ∧
  A + A > A + B ∧
  A + B > A + C ∧
  A + C > B + B ∧
  B + B > B + C ∧
  B + C > A + D ∧
  A + D > C + C ∧
  C + C > B + D ∧
  B + D > C + D ∧
  C + D > D + D

noncomputable abbrev answer : ℕ := 23

theorem statement :
    IsLeast {s : ℕ | ∃ A B C D : ℕ,
      ValidAssignment A B C D ∧ s = A + B + C + D} answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ A B C D : ℕ, ValidAssignment A B C D := by
  refine ⟨10, 7, 5, 1, ?_⟩
  norm_num [ValidAssignment]

end PA
