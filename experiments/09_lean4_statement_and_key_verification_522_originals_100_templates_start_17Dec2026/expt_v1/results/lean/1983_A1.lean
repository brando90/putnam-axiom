import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℕ := 2301

def qualifying : Set ℕ :=
  {n | 0 < n ∧ (n ∣ 10 ^ 40 ∨ n ∣ 20 ^ 30)}

theorem statement : qualifying.Finite ∧ qualifying.ncard = answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
