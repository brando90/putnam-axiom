import Mathlib

open MeasureTheory

namespace PA

-- @@core
def V : Set (ℝ × ℝ) :=
  {p | |p.1| ≤ p.2 ∧ p.2 ≤ |p.1| + 3 ∧ p.2 ≤ 4}

noncomputable def area : ℝ := ∫ p in V, (1 : ℝ)

noncomputable abbrev answer : ℝ × ℝ := (0, 13 / 5)

theorem statement :
    0 < area ∧
      (((∫ p in V, p.1) / area, (∫ p in V, p.2) / area) = answer) := by
  sorry

-- @@nonvac
example : True := trivial

end PA
