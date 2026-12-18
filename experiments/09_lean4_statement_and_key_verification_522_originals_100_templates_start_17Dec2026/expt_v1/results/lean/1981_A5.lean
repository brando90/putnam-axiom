import Mathlib

open Polynomial

namespace PA

-- @@core
noncomputable def Q (P : Polynomial ℝ) : Polynomial ℝ :=
  (X ^ 2 + 1) * P * derivative P +
    X * (P ^ 2 + (derivative P) ^ 2)

def rootsAboveOne (P : Polynomial ℝ) : Set ℝ :=
  {x | 1 < x ∧ P.eval x = 0}

def realRoots (P : Polynomial ℝ) : Set ℝ :=
  {x | P.eval x = 0}

noncomputable abbrev answer (n : ℕ) : ℕ := 2 * n - 1

-- Standard reading: n is positive; roots are counted without multiplicity.
theorem statement (n : ℕ) (hn : 0 < n) :
    IsLeast
      {m : ℕ | ∃ P : Polynomial ℝ,
        (rootsAboveOne P).encard = (n : ℕ∞) ∧
        (realRoots (Q P)).encard = (m : ℕ∞)}
      (answer n) := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ (n : ℕ) (P : Polynomial ℝ),
      0 < n ∧ (rootsAboveOne P).encard = (n : ℕ∞) := by
  refine ⟨1, X - C 2, by norm_num, ?_⟩
  have h : rootsAboveOne (X - C (2 : ℝ)) = {2} := by
    ext x
    simp only [rootsAboveOne, Set.mem_setOf_eq, eval_sub, eval_X,
      eval_C, sub_eq_zero, Set.mem_singleton_iff]
    constructor
    · exact And.right
    · intro hx
      subst x
      norm_num
  rw [h]
  simp

end PA
