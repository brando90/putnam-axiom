import Mathlib

open Finset

namespace PA

-- @@core
noncomputable abbrev answer : ℕ := 1240

/-- The set of positive integers `n` such that 5 does not divide the reduced
denominator of the harmonic number `H_n = ∑_{m=1}^n 1/m`. -/
def S : Set ℕ :=
  {n : ℕ | 0 < n ∧ ¬ (5 ∣ (∑ m ∈ Finset.Icc 1 n, (1 : ℚ) / (m : ℚ)).den)}

theorem statement : S.Finite ∧ (∑ᶠ n ∈ S, n) = answer := by sorry

-- @@nonvac
example : True := trivial

end PA
