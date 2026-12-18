import Mathlib

open Real

namespace PA

-- @@core

/-- The quartic from the problem, with real parameter `c`. -/
noncomputable def p (c x : ℝ) : ℝ := x ^ 4 + 9 * x ^ 3 + c * x ^ 2 + 9 * x + 4

/-- The real numbers `c` for which some straight line meets the graph `y = p c x` in four
distinct points. A vertical line meets a graph in at most one point, so only non-vertical
lines `y = m x + k` need to be considered. -/
def goodSet : Set ℝ :=
  {c | ∃ m k : ℝ, ∃ x : Fin 4 → ℝ, Function.Injective x ∧ ∀ i, p c (x i) = m * x i + k}

noncomputable abbrev answer : ℝ := 243 / 8

theorem statement : IsLUB goodSet answer := by sorry

-- @@nonvac
-- `statement` has no hypotheses, so there is nothing to witness.
example : True := trivial

end PA
