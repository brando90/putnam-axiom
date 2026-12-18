import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := Real.sqrt 7

-- In a rotating frame the tips are (4, 0) and (3 cos t, 3 sin t).
-- Time is scaled so that the relative angular speed is one.
noncomputable def tipDistance (t : ℝ) : ℝ :=
  Real.sqrt ((3 * Real.cos t - 4) ^ 2 + (3 * Real.sin t) ^ 2)

theorem statement :
    {d : ℝ | ∃ t : ℝ, d = tipDistance t ∧
      ∀ s : ℝ, deriv tipDistance s ≤ deriv tipDistance t} =
    {answer} := by
  sorry

-- @@nonvac
example : True := trivial

end PA
