import Mathlib

open MeasureTheory

namespace PA

-- @@core
def Dom : Prop := True

def region : Set (ℝ × ℝ) :=
  {p : ℝ × ℝ | ∀ t : ℝ, 0 ≤ t → t ≤ 1 → |p.1 + p.2 * t + t ^ 2| ≤ 1}

noncomputable abbrev answer : ℝ := 23 / 6

theorem statement (h : Dom) : volume region = ENNReal.ofReal answer := by
  sorry

-- @@nonvac
theorem nonvacuity : Dom := trivial

end PA
