import Mathlib

namespace PA

-- @@core
/-- All template parameters (a, b, c) are variable-letter renames only, so the
template has no Lean parameters. -/
def Dom : Prop := True

noncomputable abbrev answer : ℤ := 5

/-- The set of positive integers `a` for which some integers `b, c` make
`a x^2 - b x + c` have two distinct real zeros in the open interval (0,1). -/
def goodA : Set ℤ :=
  {a : ℤ | 0 < a ∧ ∃ b c : ℤ, ∃ r s : ℝ, r ≠ s ∧ 0 < r ∧ r < 1 ∧ 0 < s ∧ s < 1 ∧
    (a : ℝ) * r ^ 2 - (b : ℝ) * r + (c : ℝ) = 0 ∧
    (a : ℝ) * s ^ 2 - (b : ℝ) * s + (c : ℝ) = 0}

theorem statement (h : Dom) : IsLeast goodA answer := by sorry

-- @@nonvac
-- The statement has no hypotheses besides `Dom`, which is `True`.
theorem nonvacuity : Dom := trivial
