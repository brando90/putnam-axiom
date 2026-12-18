import Mathlib

open MeasureTheory

namespace PA

-- @@core

/-- All template parameters (the variable letters `x`, `y`) only rename variables, so the domain is trivial. -/
def Dom : Prop := True

/-- The template's key, `(5 - π)/4`. -/
noncomputable abbrev answer : ℝ := (5 - Real.pi) / 4

/-- The probability that the nearest integer to `x/y` is even, for `(x, y)` uniform on `(0,1)²`.
The unit square has Lebesgue measure 1, so this probability equals the Lebesgue measure of the event.
Lean's `round` breaks ties by rounding half up. Ties happen only when `x/y` is half an odd integer,
a null set, so the tie rule does not change the measure. -/
theorem statement (h : Dom) :
    (volume {p : ℝ × ℝ | p.1 ∈ Set.Ioo (0:ℝ) 1 ∧ p.2 ∈ Set.Ioo (0:ℝ) 1 ∧
        Even (round (p.1 / p.2))}).toReal = answer := by
  sorry

-- @@nonvac
example : True := trivial
