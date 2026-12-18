import Mathlib

open Finset

namespace PA

-- @@core

/-- The set of positive integers n for which there is an n×n integer matrix whose rows
each have an even dot product with themselves, and in which any two different rows
have an odd dot product. -/
def S : Set ℕ :=
  {n : ℕ | 0 < n ∧ ∃ M : Matrix (Fin n) (Fin n) ℤ,
    (∀ i : Fin n, Even (∑ l : Fin n, M i l * M i l)) ∧
    (∀ i j : Fin n, i ≠ j → Odd (∑ l : Fin n, M i l * M j l))}

noncomputable abbrev answer : ℕ → ℕ := fun k => k ^ 2

/-- The sum of the first k elements of S, listed in increasing order, equals `answer k`. -/
theorem statement (k : ℕ) :
    (∑ i ∈ Finset.range k, Nat.nth (fun n => n ∈ S) i) = answer k := by
  sorry

-- @@nonvac

example : True := trivial

end PA
