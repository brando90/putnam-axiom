import Mathlib

namespace PA

-- @@core
noncomputable def x : ℕ → ℤ
  | 0 => 1
  | n + 1 => 3 * x n + Int.floor ((x n : ℝ) * Real.sqrt 5)

noncomputable abbrev answer : ℝ :=
  (2 : ℝ) ^ 2006 / Real.sqrt 5 *
    (((1 + Real.sqrt 5) / 2) ^ (4017 : ℕ) +
      ((1 + Real.sqrt 5) / 2) ^ (-4017 : ℤ))

theorem statement : (x 2007 : ℝ) = answer := by sorry

-- @@nonvac
example : True := trivial

end PA
