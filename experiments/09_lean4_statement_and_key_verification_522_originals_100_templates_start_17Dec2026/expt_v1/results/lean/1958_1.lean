import Mathlib

open scoped BigOperators

namespace PA

-- @@core
noncomputable abbrev answer : ℕ∞ := 1

def admissible (n : ℕ) (a : Fin (n + 1) → ℝ) : Prop :=
  (∑ i : Fin (n + 1), a i / ((i : ℕ) + 1 : ℝ)) = 0

def realRoots (n : ℕ) (a : Fin (n + 1) → ℝ) : Set ℝ :=
  {x | (∑ i : Fin (n + 1), a i * x ^ (i : ℕ)) = 0}

theorem statement :
    IsLeast {k : ℕ∞ | ∃ (n : ℕ) (a : Fin (n + 1) → ℝ),
      admissible n a ∧ (realRoots n a).encard = k} answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (n : ℕ) (a : Fin (n + 1) → ℝ),
    admissible n a := by
  refine ⟨1, ![-1, 2], ?_⟩
  change (∑ i : Fin 2, (![-1, 2] : Fin 2 → ℝ) i /
    ((i : ℕ) + 1 : ℝ)) = 0
  norm_num [Fin.sum_univ_two]

end PA
