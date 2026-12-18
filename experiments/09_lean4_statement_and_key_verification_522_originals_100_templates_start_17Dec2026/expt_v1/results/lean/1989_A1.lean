import Mathlib

open scoped BigOperators

namespace PA

-- @@core
/-- The decimal integer with k zeros and k + 1 alternating ones. -/
def alternatingNumber (k : ℕ) : ℕ :=
  ∑ i ∈ Finset.range (k + 1), 10 ^ (2 * i)

def qualifyingPrimes : Set ℕ :=
  {p | Nat.Prime p ∧ ∃ k : ℕ, p = alternatingNumber k}

noncomputable abbrev answer : ℕ := 1

theorem statement :
    qualifyingPrimes.Finite ∧ qualifyingPrimes.ncard = answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
