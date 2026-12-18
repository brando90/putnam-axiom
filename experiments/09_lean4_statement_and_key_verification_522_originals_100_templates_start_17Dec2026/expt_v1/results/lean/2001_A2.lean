import Mathlib

open Finset

namespace PA

-- @@core

/-- Probability that coin `k` (for `1 ≤ k`) falls heads. -/
noncomputable def pHead (k : ℕ) : ℝ := 1 / (2 * (k : ℝ) + 1)

/-- Probability that the set of coins showing heads is exactly `S ⊆ {1,…,n}`
(the coins are tossed independently). -/
noncomputable def probHeadsSet (n : ℕ) (S : Finset ℕ) : ℝ :=
  (∏ k ∈ S, pHead k) * ∏ k ∈ (Finset.Icc 1 n) \ S, (1 - pHead k)

/-- Probability that the number of heads among coins `C_1, …, C_n` is odd. -/
noncomputable def probOdd (n : ℕ) : ℝ :=
  (((Finset.Icc 1 n).powerset).filter (fun S => Odd S.card)).sum
    (fun S => probHeadsSet n S)

noncomputable abbrev answer : ℕ → ℝ := fun n => (n : ℝ) / (2 * (n : ℝ) + 1)

theorem statement : ∀ n : ℕ, 1 ≤ n → probOdd n = answer n := by sorry

-- @@nonvac

theorem nonvacuity : ∃ n : ℕ, 1 ≤ n := ⟨1, le_refl 1⟩

end PA
