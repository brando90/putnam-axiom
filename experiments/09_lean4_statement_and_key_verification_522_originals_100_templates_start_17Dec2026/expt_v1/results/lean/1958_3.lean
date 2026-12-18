import Mathlib

open MeasureTheory
open scoped BigOperators

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := Real.exp 1

-- First crossing on draw n + 1; nonnegative draws make the
-- immediately preceding partial sum sufficient.
def firstCrossing (n : ℕ) : Set (Fin (n + 1) → ℝ) :=
  {x | (∀ i, x i ∈ Set.Icc (0 : ℝ) 1) ∧
    (∑ i : Fin n, x i.castSucc) ≤ 1 ∧
    1 < ∑ i : Fin (n + 1), x i}

-- Unit-cube volume is the joint probability for independent uniform draws.
noncomputable def crossingProbability (n : ℕ) : ℝ :=
  (volume (firstCrossing n)).toReal

theorem statement :
    HasSum crossingProbability 1 ∧
    HasSum (fun n : ℕ => (n + 1 : ℝ) * crossingProbability n) answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
