import Mathlib

open Set MeasureTheory

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := (5 - Real.pi) / 4

noncomputable def unitUniform : Measure ℝ :=
  volume.restrict (Ioo (0 : ℝ) 1)

def evenNearest : Set (ℝ × ℝ) :=
  {p | ∃ k : ℤ, Even k ∧ |p.1 / p.2 - (k : ℝ)| < (1 : ℝ) / 2}

theorem statement :
    ((unitUniform.prod unitUniform) evenNearest).toReal = answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
