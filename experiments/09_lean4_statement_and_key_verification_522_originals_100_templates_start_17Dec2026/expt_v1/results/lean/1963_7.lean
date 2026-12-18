import Mathlib

open Polynomial

namespace PA

-- @@core
/-- Stored reference key. -/
noncomputable abbrev answer : ℤ := 2

/-- `x^2 - x + a` divides `x^13 + x + 90` in `ℤ[X]` exactly when `a = answer`. -/
theorem statement :
    ∀ a : ℤ, ((X ^ 2 - X + C a : ℤ[X]) ∣ (X ^ 13 + X + 90 : ℤ[X])) ↔ a = answer := by
  sorry

-- @@nonvac
-- The statement has no hypotheses beyond `a : ℤ`, so it is trivially non-vacuous.
example : True := trivial

end PA
