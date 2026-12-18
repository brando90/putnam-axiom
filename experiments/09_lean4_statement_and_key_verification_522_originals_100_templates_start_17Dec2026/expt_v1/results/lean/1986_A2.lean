import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℤ := 3

theorem statement :
    (⌊(10 : ℝ) ^ 20000 / ((10 : ℝ) ^ 100 + 3)⌋ : ℤ) % 10 = answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
