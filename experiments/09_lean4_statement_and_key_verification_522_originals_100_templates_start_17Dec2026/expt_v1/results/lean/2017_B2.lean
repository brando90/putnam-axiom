import Mathlib

open Finset

namespace PA

-- @@core
def consecutiveSum (a k : ℕ) : ℕ :=
  ∑ i ∈ Finset.range k, (a + i)

noncomputable abbrev answer : ℕ := 16

theorem statement :
    IsLeast {a : ℕ | 0 < a ∧ ∃ N : ℕ,
      0 < N ∧ N = consecutiveSum a 2017 ∧
      ∀ k : ℕ, 1 < k →
        (∃ b : ℕ, 0 < b ∧ N = consecutiveSum b k) → k = 2017}
      answer := by
  sorry

-- @@nonvac
-- There are no external hypotheses; admissibility is inside the minimized set.
example : True := trivial

end PA
