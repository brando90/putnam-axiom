import Mathlib

namespace PA

-- @@core
abbrev Point := ℝ × ℝ

def OnCurve (p : Point) : Prop :=
  p.1 ^ 3 + 3 * p.1 * p.2 + p.2 ^ 3 = 1

def squaredDistance (p q : Point) : ℝ :=
  (p.1 - q.1) ^ 2 + (p.2 - q.2) ^ 2

def TriangleVertices (a b c : Point) : Prop :=
  a ≠ b ∧ a ≠ c ∧ b ≠ c ∧
  OnCurve a ∧ OnCurve b ∧ OnCurve c ∧
  squaredDistance a b = squaredDistance b c ∧
  squaredDistance b c = squaredDistance c a

def TriangleSet (s : Set Point) : Prop :=
  ∃ a b c : Point, TriangleVertices a b c ∧ s = {a, b, c}

noncomputable def triangleArea (a b c : Point) : ℝ :=
  |(b.1 - a.1) * (c.2 - a.2) -
    (b.2 - a.2) * (c.1 - a.1)| / 2

noncomputable abbrev answer : ℝ := 3 * Real.sqrt 3 / 2

theorem statement :
    (∃! s : Set Point, TriangleSet s) ∧
    (∀ a b c : Point, TriangleVertices a b c →
      triangleArea a b c = answer) := by
  sorry

-- @@nonvac
example : True := trivial

end PA
