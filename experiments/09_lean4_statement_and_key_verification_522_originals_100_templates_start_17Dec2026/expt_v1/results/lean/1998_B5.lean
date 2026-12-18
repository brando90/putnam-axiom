import Mathlib

open scoped BigOperators

namespace PA

-- @@core
def N : ℕ := ∑ k ∈ Finset.range 1998, 10 ^ k

noncomputable abbrev answer : ℕ := 1

theorem statement :
    Nat.floor ((10 : ℝ) ^ 1000 * Real.sqrt (N : ℝ)) % 10 = answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
