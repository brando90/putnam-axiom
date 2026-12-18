import Mathlib

open scoped BigOperators

namespace PA

-- @@core
noncomputable abbrev answer (n : ℕ) : ℝ := (Nat.factorial n : ℝ)

theorem statement (n : ℕ) (x : ℝ) :
    (∑ k ∈ Finset.range (n + 1),
      (-1 : ℝ) ^ k * (Nat.choose n k : ℝ) * (x - (k : ℝ)) ^ n) =
      answer n := by
  sorry

-- @@nonvac
example : True := trivial

end PA
