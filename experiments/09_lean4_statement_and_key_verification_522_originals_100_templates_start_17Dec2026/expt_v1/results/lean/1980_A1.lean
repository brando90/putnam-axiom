import Mathlib
open Polynomial

namespace PA

-- @@core
/-- The parabola y = x^2 + b x + c. -/
noncomputable def f (b c : ℝ) (x : ℝ) : ℝ := x ^ 2 + b * x + c

/-- Point (x, y) lies on the tangent to the parabola at abscissa t. -/
def onTangent (b c t x y : ℝ) : Prop := y = f b c t + deriv (f b c) t * (x - t)

/-- p passes through every intersection point I_j (j = 1..9) of consecutive tangents. -/
def passesAll (b c : ℝ) (p : Polynomial ℝ) : Prop :=
  ∀ j : ℕ, 1 ≤ j → j ≤ 9 → ∀ x y : ℝ,
    onTangent b c j x y → onTangent b c ((j : ℝ) + 1) x y → p.eval x = y

noncomputable abbrev answer (b c : ℝ) : Polynomial ℝ := X ^ 2 + C b * X + C (c - 1 / 4)

theorem statement (b c : ℝ) (p : Polynomial ℝ) :
    (passesAll b c p ∧ ∀ q : Polynomial ℝ, passesAll b c q → p.natDegree ≤ q.natDegree) ↔
      p = answer b c := by sorry

-- @@nonvac
-- statement has no hypotheses beyond arbitrary reals b, c and a polynomial p
example : True := trivial

end PA
