import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℕ := 9999

def qualifying : Set ℕ :=
  {n | 0 < n ∧
    {k : ℕ | |(n : ℤ) - (k : ℤ) ^ 2| ≤ 250}.ncard = 15}

theorem statement :
    qualifying.Finite ∧ (∑ᶠ n : qualifying, (n : ℕ)) = answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
