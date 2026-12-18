import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℕ := 508536

/-- The positive integers `N` divisible by 2020, with at most 2020 decimal digits,
whose decimal digits are a block of ones followed by a block of zeros.
`Nat.digits 10 N` lists digits least-significant first, so the zeros come first. -/
def S : Set ℕ :=
  {N : ℕ | 0 < N ∧ 2020 ∣ N ∧ (Nat.digits 10 N).length ≤ 2020 ∧
    ∃ a b : ℕ, Nat.digits 10 N = List.replicate b 0 ++ List.replicate a 1}

theorem statement : S.Finite ∧ S.ncard = answer := by sorry

-- @@nonvac
example : True := trivial

end PA
