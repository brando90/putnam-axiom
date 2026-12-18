import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℕ := 3

noncomputable def f (x : ℝ) : ℝ := (2 : ℝ) ^ x - 1 - x ^ 2

theorem statement :
    {x : ℝ | f x = 0}.Finite ∧ {x : ℝ | f x = 0}.ncard = answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
