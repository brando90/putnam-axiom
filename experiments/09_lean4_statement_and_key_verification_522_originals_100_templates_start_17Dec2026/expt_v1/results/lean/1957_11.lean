import Mathlib

namespace PA

-- @@core
def ARepr (n : ℕ) : Set (List ℕ) :=
  {xs | xs.sum = n ∧ ∀ k ∈ xs, k = 1 ∨ k = 2}

def BRepr (n : ℕ) : Set (List ℕ) :=
  {xs | xs.sum = n ∧ ∀ k ∈ xs, 1 < k}

noncomputable def a (n : ℕ) : ℕ := Nat.card (ARepr n)
noncomputable def b (n : ℕ) : ℕ := Nat.card (BRepr n)

-- The stored expression for b(n + 2) is a(n).
noncomputable abbrev answer : ℕ → ℕ := fun n => a n

theorem statement (n : ℕ) (hn : 0 < n) :
    b (n + 2) = answer n := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, 0 < n := by
  exact ⟨1, by decide⟩

end PA
