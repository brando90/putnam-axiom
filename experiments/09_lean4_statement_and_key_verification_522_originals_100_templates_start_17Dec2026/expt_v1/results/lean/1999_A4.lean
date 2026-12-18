import Mathlib

open scoped BigOperators

namespace PA

-- @@core
/-- The summand, with m n ≥ 1 encoded as m+1, n+1 for m n : ℕ. -/
noncomputable def term (m n : ℕ) : ℝ :=
  ((m + 1 : ℝ) ^ 2 * (n + 1 : ℝ)) /
    ((3 : ℝ) ^ (m + 1) * ((n + 1 : ℝ) * (3 : ℝ) ^ (m + 1) + (m + 1 : ℝ) * (3 : ℝ) ^ (n + 1)))

noncomputable abbrev answer : ℝ := 9 / 32

theorem statement :
    Summable (fun p : ℕ × ℕ => term p.1 p.2) ∧
    (∑' m : ℕ, ∑' n : ℕ, term m n) = answer := by sorry

-- @@nonvac
example : True := trivial

end PA
