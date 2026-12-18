import Mathlib

open MeasureTheory

namespace PA

-- @@core
noncomputable abbrev answer : ℝ :=
  (Real.sqrt Real.pi / Real.sqrt (1985 : ℝ)) * Real.exp (-3970)

noncomputable def integrand (t : ℝ) : ℝ :=
  t ^ (-(1 / 2 : ℝ)) * Real.exp (-(1985 : ℝ) * (t + t⁻¹))

theorem statement :
    IntegrableOn integrand (Set.Ioi (0 : ℝ)) ∧
      (∫ t in Set.Ioi (0 : ℝ), integrand t) = answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
