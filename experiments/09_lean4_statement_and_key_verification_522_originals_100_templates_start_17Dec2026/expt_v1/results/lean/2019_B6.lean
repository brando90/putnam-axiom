import Mathlib

open scoped BigOperators

namespace PA

-- @@core
def Neighbors {n : ℕ} (p q : Fin n → ℤ) : Prop :=
  ∃ i : Fin n, (q i = p i + 1 ∨ q i = p i - 1) ∧
    ∀ j : Fin n, j ≠ i → q j = p j

def Admissible (n : ℕ) : Prop :=
  1 ≤ n ∧ ∃ S : Set (Fin n → ℤ),
    (∀ p ∈ S, ∀ q, Neighbors p q → q ∉ S) ∧
    (∀ p, p ∉ S → ∃! q, Neighbors p q ∧ q ∈ S)

def FirstDimensions (k : ℕ) (A : Finset ℕ) : Prop :=
  A.card = k ∧
  (∀ n ∈ A, Admissible n) ∧
  (∀ n ∈ A, ∀ m : ℕ, Admissible m → m < n → m ∈ A)

noncomputable abbrev answer (k : ℕ) : ℕ := k * (k + 1) / 2

theorem statement (k : ℕ) (hk : 0 < k) :
    {t : ℕ | ∃ A : Finset ℕ, FirstDimensions k A ∧
      (∑ n ∈ A, n) = t} = {answer k} := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ k : ℕ, 0 < k := by
  exact ⟨1, by decide⟩

end PA
