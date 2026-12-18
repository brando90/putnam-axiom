import Mathlib

open MeasureTheory

namespace PA

-- @@core

def target : Set (ℝ × ℝ) :=
  {p | -1 ≤ p.1 ∧ p.1 ≤ 1 ∧ -1 ≤ p.2 ∧ p.2 ≤ 1}

def favorable : Set (ℝ × ℝ) :=
  {p | p ∈ target ∧
    Real.sqrt (p.1 ^ 2 + p.2 ^ 2) < 1 - p.1 ∧
    Real.sqrt (p.1 ^ 2 + p.2 ^ 2) < 1 + p.1 ∧
    Real.sqrt (p.1 ^ 2 + p.2 ^ 2) < 1 - p.2 ∧
    Real.sqrt (p.1 ^ 2 + p.2 ^ 2) < 1 + p.2}

noncomputable abbrev answer : ℝ := (4 * Real.sqrt 2 - 5) / 3

theorem statement :
    (volume favorable).toReal / (volume target).toReal = answer := by
  sorry

-- @@nonvac

example : True := trivial

end PA
