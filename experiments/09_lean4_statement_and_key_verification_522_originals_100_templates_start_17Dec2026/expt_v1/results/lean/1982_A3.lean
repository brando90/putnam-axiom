import Mathlib

open MeasureTheory Set

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := Real.pi / 2 * Real.log Real.pi

noncomputable def integrand (x : ℝ) : ℝ :=
  (Real.arctan (Real.pi * x) - Real.arctan x) / x

theorem statement :
    IntegrableOn integrand (Ioi (0 : ℝ)) ∧
      (∫ x in Ioi (0 : ℝ), integrand x) = answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
