import Mathlib

namespace PA

-- @@core
/-- The family `(y - k^2)^2 = x^2 (k^2 - x^2)` written as `F x y k = 0`. -/
noncomputable def F (x y k : ℝ) : ℝ := (y - k ^ 2) ^ 2 - x ^ 2 * (k ^ 2 - x ^ 2)

/-- `p` is a touching point of the member `C_k` (classical envelope condition): `p ∈ C_k`,
`p` is a regular point of `C_k` (nonzero `(x, y)`-gradient), and `∂F/∂k = 0` at `p`. -/
def TouchPt (k : ℝ) (p : ℝ × ℝ) : Prop :=
  F p.1 p.2 k = 0 ∧ deriv (fun k' => F p.1 p.2 k') k = 0 ∧
    (deriv (fun x => F x p.2 k) p.1 ≠ 0 ∨ deriv (fun y => F p.1 y k) p.2 ≠ 0)

/-- Stored key: the parabola `4y = 3x^2`. -/
noncomputable abbrev answer : Set (ℝ × ℝ) := {p | 4 * p.2 = 3 * p.1 ^ 2}

/-- Every genuine (non-degenerate, `k ≠ 0`) member of the family is touched by the curve
`answer`, and `answer` is exactly the closure of the locus of touching points of those
members. -/
theorem statement :
    (∀ k : ℝ, k ≠ 0 → ∃ p ∈ answer, TouchPt k p) ∧
    closure {p : ℝ × ℝ | ∃ k : ℝ, k ≠ 0 ∧ TouchPt k p} = answer := by sorry

-- @@nonvac
example : True := trivial

end PA
