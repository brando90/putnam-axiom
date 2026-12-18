import Mathlib

open scoped BigOperators

namespace PA

-- @@core
noncomputable abbrev answer (n : ℕ) : ℕ := ⌈(n : ℝ) / 2⌉₊

-- Index i represents the number i.val + 1; b i is its box.
def CanPack (n k : ℕ) : Prop :=
  0 < k ∧ ∃ b : Fin n → Fin k,
    Function.Surjective b ∧
    ∃ s : ℕ, ∀ j : Fin k,
      (∑ i : Fin n, if b i = j then i.val + 1 else 0) = s

theorem statement (n : ℕ) (hn : 0 < n) :
    IsGreatest {k : ℕ | CanPack n k} (answer n) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, 0 < n := by
  exact ⟨1, Nat.zero_lt_one⟩

end PA
