import Mathlib

namespace PA

-- @@core
/-- Parabola with focus `(f1, f2)` and directrix `a*x + b*y + c = 0`:
points equidistant (squared distances) from focus and directrix. -/
noncomputable def parab (f1 f2 a b c : ℝ) : Set (ℝ × ℝ) :=
  {p | (p.1 - f1) ^ 2 + (p.2 - f2) ^ 2 = (a * p.1 + b * p.2 + c) ^ 2 / (a ^ 2 + b ^ 2)}

/-- Axis: line through the focus perpendicular to the directrix. -/
def axisLine (f1 f2 a b : ℝ) : Set (ℝ × ℝ) :=
  {p | ∃ t : ℝ, p = (f1 + t * a, f2 + t * b)}

/-- (parabola equation LHS, axis equation LHS), each meaning `... = 0`. -/
noncomputable abbrev answer : (ℝ → ℝ → ℝ) × (ℝ → ℝ → ℝ) :=
  (fun x y => 4 * x ^ 2 - 4 * x * y + y ^ 2 - 8 * x - 4 * y + 4,
   fun x y => 2 * x - y - 6 / 5)

/-- A parabola touches the x-axis at (1,0) and the y-axis at (0,2)
(the axis line is a supporting line through the point, i.e. tangent)
iff it is the answer curve and its axis is the answer line. -/
theorem statement :
    ∀ f1 f2 a b c : ℝ, (a, b) ≠ (0, 0) → a * f1 + b * f2 + c ≠ 0 →
      (((1, 0) ∈ parab f1 f2 a b c ∧
        ((∀ p ∈ parab f1 f2 a b c, 0 ≤ p.2) ∨ (∀ p ∈ parab f1 f2 a b c, p.2 ≤ 0)) ∧
        (0, 2) ∈ parab f1 f2 a b c ∧
        ((∀ p ∈ parab f1 f2 a b c, 0 ≤ p.1) ∨ (∀ p ∈ parab f1 f2 a b c, p.1 ≤ 0))) ↔
       (parab f1 f2 a b c = {p | answer.1 p.1 p.2 = 0} ∧
        axisLine f1 f2 a b = {p | answer.2 p.1 p.2 = 0})) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ f1 f2 a b c : ℝ, (a, b) ≠ (0, 0) ∧ a * f1 + b * f2 + c ≠ 0 :=
  ⟨0, 0, 1, 0, 1, by simp, by norm_num⟩

end PA
