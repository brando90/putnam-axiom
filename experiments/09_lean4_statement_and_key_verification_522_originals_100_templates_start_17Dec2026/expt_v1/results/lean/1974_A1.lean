import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℕ := 11

def Conspiratorial (S : Finset ℕ) : Prop :=
  ¬ ∃ a ∈ S, ∃ b ∈ S, ∃ c ∈ S,
    a ≠ b ∧ a ≠ c ∧ b ≠ c ∧
    Nat.Coprime a b ∧ Nat.Coprime a c ∧ Nat.Coprime b c

theorem statement :
    IsGreatest
      {n : ℕ | ∃ S : Finset ℕ,
        S ⊆ Finset.Icc 1 16 ∧ Conspiratorial S ∧ S.card = n}
      answer := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ S : Finset ℕ, S ⊆ Finset.Icc 1 16 ∧ Conspiratorial S := by
  refine ⟨∅, ?_⟩
  simp [Conspiratorial]

example : True := trivial

end PA
