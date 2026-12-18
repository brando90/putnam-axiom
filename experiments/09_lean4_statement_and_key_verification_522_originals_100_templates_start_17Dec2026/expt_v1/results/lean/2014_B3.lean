import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℕ := 2

def HasEnoughPrimes {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℚ) : Prop :=
  ∃ s : Finset ℕ, m + n ≤ s.card ∧
    ∀ p ∈ s, Nat.Prime p ∧ ∃ i j, |A i j| = (p : ℚ)

theorem statement :
    IsLeast {r : ℕ | ∃ m n : ℕ, 0 < m ∧ 0 < n ∧
      ∃ A : Matrix (Fin m) (Fin n) ℚ,
        HasEnoughPrimes A ∧ A.rank = r} answer := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ m n : ℕ, 0 < m ∧ 0 < n ∧
      ∃ A : Matrix (Fin m) (Fin n) ℚ, HasEnoughPrimes A := by
  refine ⟨2, 2, by norm_num, by norm_num,
    !![(2 : ℚ), 3; 5, 7], ?_⟩
  refine ⟨{2, 3, 5, 7}, by norm_num, ?_⟩
  intro p hp
  simp only [Finset.mem_insert, Finset.mem_singleton] at hp
  rcases hp with rfl | rfl | rfl | rfl
  · exact ⟨by norm_num, 0, 0, by norm_num⟩
  · exact ⟨by norm_num, 0, 1, by norm_num⟩
  · exact ⟨by norm_num, 1, 0, by norm_num⟩
  · exact ⟨by norm_num, 1, 1, by norm_num⟩

end PA
