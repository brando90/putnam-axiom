import Mathlib
open Filter
namespace PA
-- @@core
/-- The sequence √7, √(7-√7), √(7-√(7+√7)), √(7-√(7+√(7-√7))), …
    Its nesting pattern (outer sign `-`, then `+`, alternating, innermost √7)
    is equivalent to x₀ = √7, x₁ = √(7-√7), x_{n+2} = √(7 - √(7 + x_n)). -/
noncomputable def x : ℕ → ℝ
  | 0 => Real.sqrt 7
  | 1 => Real.sqrt (7 - Real.sqrt 7)
  | (n + 2) => Real.sqrt (7 - Real.sqrt (7 + x n))

noncomputable abbrev answer : ℝ := 2

theorem statement : Tendsto x atTop (nhds answer) := by sorry
-- @@nonvac
example : True := trivial
end PA
