import Mathlib

open scoped BigOperators

namespace PA

-- @@core
def d (n : ℕ) : ℕ := (Nat.digits 2 n).sum

def S : ℤ :=
  ∑ k ∈ Finset.Icc (1 : ℕ) 2020, (-1 : ℤ) ^ d k * (k : ℤ) ^ 3

noncomputable abbrev answer : ℤ := 1990

theorem statement : S % 2020 = answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
