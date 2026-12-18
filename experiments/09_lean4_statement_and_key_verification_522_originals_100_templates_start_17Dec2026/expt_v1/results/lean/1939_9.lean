import Mathlib

open Real MeasureTheory

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := (4 * Real.exp 2 + 1) * Real.pi / (4 * Real.exp 2)

theorem statement :
    (∫ x in Set.Ioo (1:ℝ) 3, 1 / Real.sqrt ((x - 1) * (3 - x)))
      + (∫ x in Set.Ioi (1:ℝ), 1 / (Real.exp (x + 1) + Real.exp (3 - x))) = answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
