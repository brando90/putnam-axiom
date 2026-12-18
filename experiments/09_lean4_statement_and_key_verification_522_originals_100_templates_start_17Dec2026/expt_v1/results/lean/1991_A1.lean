import Mathlib

open Set MeasureTheory

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 7 * Real.pi / 2 + 6

-- Clockwise rotation through t radians about (c, 0).
noncomputable def rotate (c : ℝ) (p : ℝ × ℝ) (t : ℝ) : ℝ × ℝ :=
  (c + (p.1 - c) * Real.cos t + p.2 * Real.sin t,
   -(p.1 - c) * Real.sin t + p.2 * Real.cos t)

noncomputable def p0 : ℝ × ℝ := (1, 1)
noncomputable def p1 : ℝ × ℝ := rotate 2 p0 (Real.pi / 2)
noncomputable def p2 : ℝ × ℝ := rotate 5 p1 (Real.pi / 2)
noncomputable def p3 : ℝ × ℝ := rotate 7 p2 (Real.pi / 2)

noncomputable def trace : Set (ℝ × ℝ) :=
  (rotate 2 p0 '' Icc 0 (Real.pi / 2)) ∪
  (rotate 5 p1 '' Icc 0 (Real.pi / 2)) ∪
  (rotate 7 p2 '' Icc 0 (Real.pi / 2)) ∪
  (rotate 10 p3 '' Icc 0 (Real.pi / 2))

def region : Set (ℝ × ℝ) :=
  {p | 0 ≤ p.2 ∧ ∃ q ∈ trace, p.1 = q.1 ∧ p.2 ≤ q.2}

theorem statement :
    volume region < ⊤ ∧ (volume region).toReal = answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
