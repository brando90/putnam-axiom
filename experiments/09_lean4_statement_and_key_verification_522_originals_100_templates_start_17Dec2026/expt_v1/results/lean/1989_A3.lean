import Mathlib

open Complex

namespace PA

-- @@core
/-- Stored reference key: |z| = 1. -/
noncomputable abbrev answer : ℝ := 1

/-- The set of moduli of all complex roots of 11z^10 + 10 i z^9 + 10 i z - 11 = 0
is exactly {answer}. Roots exist because the polynomial has degree 10, so this
set equality also implies that the value is actually attained. -/
theorem statement :
    {r : ℝ | ∃ z : ℂ, 11 * z ^ 10 + 10 * Complex.I * z ^ 9 + 10 * Complex.I * z - 11 = 0
        ∧ ‖z‖ = r} = {answer} := by
  sorry

-- @@nonvac
-- `statement` has no hypotheses: it is a set equality with no free inputs.
example : True := trivial

end PA
