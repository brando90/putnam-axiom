import Mathlib

namespace PA

-- @@core

noncomputable abbrev answer : ℕ := 0

/-- Universal integral solvability and the least nonnegative
parameter admitting integral solutions. -/
theorem statement :
    (∀ a : ℤ, ∃ x y : ℤ, x ^ 2 - y ^ 2 = a ^ 3) ∧
    IsLeast {a : ℕ | ∃ x y : ℤ, x ^ 2 - y ^ 2 = (a : ℤ) ^ 3} answer := by
  sorry

-- @@nonvac

-- There are no hypotheses to witness.
example : True := trivial

end PA
