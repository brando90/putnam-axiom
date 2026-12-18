import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 1 / 2

noncomputable def seriesTerm (n : ℕ) (x : ℝ) : ℝ :=
  Real.rpow
    ((1 / ((n : ℝ) + 1)) * (Real.sin (1 / ((n : ℝ) + 1)))⁻¹ - 1) x

theorem statement :
    IsGLB {x : ℝ | Summable (fun n : ℕ => seriesTerm n x)} answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
