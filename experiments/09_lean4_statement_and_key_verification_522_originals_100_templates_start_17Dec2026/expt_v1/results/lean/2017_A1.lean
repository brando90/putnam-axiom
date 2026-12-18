import Mathlib

namespace PA

-- @@core
def Admissible (T : Set ℕ) : Prop :=
  (∀ n ∈ T, 0 < n) ∧
  2 ∈ T ∧
  (∀ n : ℕ, 0 < n → n ^ 2 ∈ T → n ∈ T) ∧
  (∀ n : ℕ, n ∈ T → (n + 5) ^ 2 ∈ T)

def S : Set ℕ :=
  {n | ∀ T : Set ℕ, Admissible T → n ∈ T}

def FirstMissing (k : ℕ) (A : Finset ℕ) : Prop :=
  A.card = k ∧
  (∀ n ∈ A, 0 < n ∧ n ∉ S) ∧
  (∀ n ∈ A, ∀ m : ℕ, 0 < m → m < n → m ∉ S → m ∈ A)

noncomputable abbrev answer (k : ℕ) : ℚ :=
  (5 * (k : ℚ) ^ 2 - 5 * (k : ℚ) + 2) / 2

theorem statement (k : ℕ) (hk : 0 < k) :
    {s : ℚ | ∃ A : Finset ℕ,
      FirstMissing k A ∧ (∑ n ∈ A, (n : ℚ)) = s} = {answer k} := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ k : ℕ, 0 < k := by
  exact ⟨1, by norm_num⟩

end PA
