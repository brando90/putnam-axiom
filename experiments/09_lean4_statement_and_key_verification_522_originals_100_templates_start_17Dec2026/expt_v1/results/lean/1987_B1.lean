import Mathlib

open Real

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 1

theorem statement :
    (∫ x in (2:ℝ)..4,
      Real.sqrt (Real.log (9 - x)) /
        (Real.sqrt (Real.log (9 - x)) + Real.sqrt (Real.log (x + 3)))) = answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
