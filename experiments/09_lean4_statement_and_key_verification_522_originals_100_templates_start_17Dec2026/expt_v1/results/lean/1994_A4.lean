import Mathlib

open Matrix

namespace PA

-- @@core
noncomputable abbrev answer : ℤ := 1

theorem statement :
    IsGreatest
      {d : ℤ | ∃ A B : Matrix (Fin 2) (Fin 2) ℤ,
        (∀ k : ℕ, k ≤ 4 → ∃ C : Matrix (Fin 2) (Fin 2) ℤ,
          (A + (k : ℤ) • B) * C = 1 ∧ C * (A + (k : ℤ) • B) = 1) ∧
        d = (A + (5 : ℤ) • B).det}
      answer := by sorry

-- @@nonvac
theorem nonvacuity : ∃ A B : Matrix (Fin 2) (Fin 2) ℤ,
    ∀ k : ℕ, k ≤ 4 → ∃ C : Matrix (Fin 2) (Fin 2) ℤ,
      (A + (k : ℤ) • B) * C = 1 ∧ C * (A + (k : ℤ) • B) = 1 :=
  ⟨1, 0, fun _ _ => ⟨1, by simp, by simp⟩⟩

end PA
