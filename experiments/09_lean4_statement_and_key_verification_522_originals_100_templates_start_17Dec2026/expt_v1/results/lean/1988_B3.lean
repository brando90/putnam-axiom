import Mathlib

namespace PA

-- @@core
noncomputable def r (n : ℕ) : ℝ :=
  sInf {x : ℝ | ∃ c d : ℕ, c + d = n ∧
    x = |(c : ℝ) - (d : ℝ) * Real.sqrt 3|}

noncomputable abbrev answer : ℝ := (1 + Real.sqrt 3) / 2

theorem statement :
    IsLeast {g : ℝ | 0 < g ∧ ∀ n : ℕ, 0 < n → r n ≤ g} answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
