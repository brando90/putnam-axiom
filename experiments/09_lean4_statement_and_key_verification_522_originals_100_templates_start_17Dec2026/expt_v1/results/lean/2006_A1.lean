import Mathlib

open MeasureTheory

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 6 * Real.pi ^ 2

def region : Set (ℝ × ℝ × ℝ) :=
  {p | (p.1 ^ 2 + p.2.1 ^ 2 + p.2.2 ^ 2 + 8) ^ 2 ≤
    36 * (p.1 ^ 2 + p.2.1 ^ 2)}

theorem statement : volume region = ENNReal.ofReal answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
