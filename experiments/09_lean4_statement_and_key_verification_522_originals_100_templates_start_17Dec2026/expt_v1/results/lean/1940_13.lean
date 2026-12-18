import Mathlib

namespace PA

-- @@core

/-- Rational triples (a, b, c) such that a, b, c (with multiplicity) are the roots of
x^3 + a x^2 + b x + c, i.e. x^3 + a x^2 + b x + c = (x - a)(x - b)(x - c). -/
def S : Set (ℚ × ℚ × ℚ) :=
  {p | ∀ x : ℚ, x ^ 3 + p.1 * x ^ 2 + p.2.1 * x + p.2.2 = (x - p.1) * (x - p.2.1) * (x - p.2.2)}

noncomputable abbrev answer : ℚ × ℚ × ℚ := (2, -3, -1)

theorem statement : S.Finite ∧ (∑ᶠ p ∈ S, p) = answer := by sorry

-- @@nonvac

example : True := trivial

end PA
