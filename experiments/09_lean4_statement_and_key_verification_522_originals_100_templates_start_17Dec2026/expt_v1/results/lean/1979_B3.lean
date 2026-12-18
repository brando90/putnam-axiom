import Mathlib

open Polynomial

namespace PA

-- @@core
/-- Stored key `(m - 1)/2` as a function of `m = |F|` (exact division since `m` is odd). -/
noncomputable abbrev answer : ℕ → ℕ := fun m => (m - 1) / 2

theorem statement (F : Type*) [Field F] [Fintype F]
    (hodd : Odd (Fintype.card F)) (b c : F)
    (hp : Irreducible (X ^ 2 + C b * X + C c : F[X])) :
    Set.ncard {k : F | Irreducible (X ^ 2 + C b * X + C c + C k : F[X])}
      = answer (Fintype.card F) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (F : Type) (_ : Field F) (_ : Fintype F),
    Odd (Fintype.card F) ∧ ∃ b c : F, Irreducible (X ^ 2 + C b * X + C c : F[X]) := by
  refine ⟨ZMod 3, inferInstance, inferInstance, ?_, 0, 1, ?_⟩
  · rw [ZMod.card]; decide
  · have hdeg : (X ^ 2 + C (0 : ZMod 3) * X + C 1 : (ZMod 3)[X]).natDegree = 2 := by
      simp only [map_zero, zero_mul, add_zero, map_one]
      compute_degree!
    apply Polynomial.irreducible_of_degree_le_three_of_not_isRoot
    · rw [hdeg]; decide
    · intro x
      simp only [IsRoot, eval_add, eval_pow, eval_X, eval_mul, eval_C]
      fin_cases x <;> decide

end PA
