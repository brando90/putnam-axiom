import Mathlib

open Polynomial

namespace PA

-- @@core
/-- Every template parameter (`j`, `p`) only renames a variable letter, so the template has no Lean parameters. -/
def Dom : Prop := True

noncomputable abbrev answer : ℕ := 8

/-- The smallest positive integer `j` such that for every integer-coefficient polynomial `p`
and every integer `k`, the value `p^{(j)}(k)` is divisible by 2016. -/
theorem statement (h : Dom) :
    IsLeast {j : ℕ | 0 < j ∧ ∀ p : Polynomial ℤ, ∀ k : ℤ,
      (2016 : ℤ) ∣ (Polynomial.derivative^[j] p).eval k} answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
