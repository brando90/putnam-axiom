import Mathlib

open Real

namespace PA

-- @@core
noncomputable abbrev answer : ℝ × ℝ := (Real.exp 1, Real.exp 1)

/-- The graph of `x^y = y^x` in the open first quadrant. -/
def graph : Set (ℝ × ℝ) :=
  {p | 0 < p.1 ∧ 0 < p.2 ∧ p.1 ^ p.2 = p.2 ^ p.1}

/-- The curve: the graph with the line `y = x` removed (its closure adds back the crossing). -/
def curve : Set (ℝ × ℝ) := graph \ {p | p.1 = p.2}

theorem statement :
    {p : ℝ × ℝ | p ∈ graph ∧ p.1 = p.2 ∧ p ∈ closure curve} = {answer} := by
  sorry

-- @@nonvac
example : True := trivial

end PA
