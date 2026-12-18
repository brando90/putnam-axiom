import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℕ → ℕ := fun k => 4 ^ k

theorem statement (k : ℕ) :
    (∑ j ∈ Finset.range (k + 1), 2 ^ (k - j) * Nat.choose (k + j) j) =
      answer k := by
  sorry

-- @@nonvac
example : True := trivial

end PA
