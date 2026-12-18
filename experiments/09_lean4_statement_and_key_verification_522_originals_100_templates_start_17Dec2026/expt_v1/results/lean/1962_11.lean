import Mathlib

open Finset

namespace PA

-- @@core

/-- The sum (1/n)^n + (2/n)^n + ... + (n/n)^n. -/
noncomputable def S (n : ℕ) : ℝ := ∑ k ∈ Finset.Icc 1 n, ((k : ℝ) / n) ^ n

/-- Stored key: the sum of the lower bound (3n+1)/(2n+2) and the upper bound 2. -/
noncomputable abbrev answer : ℕ → ℝ := fun n => (7 * (n : ℝ) + 5) / (2 * (n : ℝ) + 2)

/-- Reading taken from the original Putnam 1962 problem: for every integer n > 1,
(3n+1)/(2n+2) < S n < 2. The key is meant to be the sum of these two bounds. Any weaker
bounds would also be valid, so the "bounds" are not uniquely determined (see JSON). -/
theorem statement :
    ∀ n : ℕ, 1 < n →
      ((3 * (n : ℝ) + 1) / (2 * (n : ℝ) + 2) < S n ∧ S n < 2) ∧
      answer n = (3 * (n : ℝ) + 1) / (2 * (n : ℝ) + 2) + 2 := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ n : ℕ, 1 < n := ⟨2, by norm_num⟩

end PA
