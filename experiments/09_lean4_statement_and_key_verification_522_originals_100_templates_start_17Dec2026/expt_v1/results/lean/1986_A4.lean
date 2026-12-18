import Mathlib

open Finset

namespace PA

-- @@core

/-- The stored key: f(n) = 4^n + 2·3^n − 4·2^n + 1. -/
noncomputable abbrev answer : ℕ → ℤ := fun n => 4 ^ n + 2 * 3 ^ n - 4 * 2 ^ n + 1

/-- Matrices with entries in {-1,0,1} all of whose transversals have the same sum.
A transversal is given by a permutation σ, picking entry (i, σ i) in each row i. -/
def GoodMatrices (n : ℕ) : Set (Fin n → Fin n → ℤ) :=
  {A | (∀ i j, A i j ∈ ({-1, 0, 1} : Set ℤ)) ∧
       ∀ σ τ : Equiv.Perm (Fin n), (∑ i, A i (σ i)) = ∑ i, A i (τ i)}

theorem statement : ∀ n : ℕ, 1 ≤ n → ((Nat.card (GoodMatrices n) : ℕ) : ℤ) = answer n := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ n : ℕ, 1 ≤ n := ⟨1, le_refl 1⟩

end PA
