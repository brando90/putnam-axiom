import Mathlib

open scoped BigOperators

namespace PA

-- @@core
abbrev Expansion := Σ k : ℕ, Fin (k + 1) → Fin 11

def IsOverExpansion (N : ℕ) (e : Expansion) : Prop :=
  (e.2 (Fin.last e.1)).val ≠ 0 ∧
    (∑ i : Fin (e.1 + 1), (e.2 i).val * 10 ^ i.val) = N

def qualifying : Set ℕ :=
  {N | 0 < N ∧ N < 150 ∧ ∃! e : Expansion, IsOverExpansion N e}

noncomputable abbrev answer : ℕ := 9180

theorem statement :
    qualifying.Finite ∧ (∑ᶠ n : qualifying, (n : ℕ)) = answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
