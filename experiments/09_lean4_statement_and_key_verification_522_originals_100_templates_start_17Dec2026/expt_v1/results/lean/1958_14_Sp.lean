import Mathlib
open scoped BigOperators

namespace PA

-- @@core
noncomputable abbrev answer (n : ℕ) : ℚ :=
  ∑ k ∈ Finset.Icc 1 n, (1 : ℚ) / (k : ℚ)

-- Position i represents i.val + 1, with entry (σ i).val + 1.
def IsBig {n : ℕ} (σ : Equiv.Perm (Fin n)) (i : Fin n) : Prop :=
  ∀ j : Fin n, i < j → (σ j).val + 1 < (σ i).val + 1

noncomputable def bigCount {n : ℕ} (σ : Equiv.Perm (Fin n)) : ℕ := by
  classical
  exact (Finset.univ.filter (IsBig σ)).card

noncomputable def meanBigCount (n : ℕ) : ℚ :=
  (∑ σ : Equiv.Perm (Fin n), (bigCount σ : ℚ)) /
    (Fintype.card (Equiv.Perm (Fin n)) : ℚ)

theorem statement (n : ℕ) (_hn : 0 < n) :
    meanBigCount n = answer n := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, 0 < n := by
  exact ⟨1, Nat.zero_lt_one⟩

end PA
