import Mathlib

open scoped BigOperators

namespace PA

-- @@core

-- a n is the (n + 1)st term; successive 2's are a m + 1 places apart.
def SelfGenerating (a : ℕ → ℕ) : Prop :=
  (∀ n, a n = 2 ∨ a n = 3) ∧
  (∀ n, a n = 2 ↔
    ∃ m : ℕ, n = ∑ i ∈ Finset.range m, (a i + 1))

noncomputable abbrev answer : ℝ := 2 + Real.sqrt 3

theorem statement :
    {r : ℝ | ∃ a : ℕ → ℕ, SelfGenerating a ∧
      ∀ n : ℕ, a n = 2 ↔
        ∃ m : ℕ, (n : ℤ) = ⌊r * (m : ℝ)⌋} = {answer} := by
  sorry

-- @@nonvac

-- No outer hypotheses: sequence existence is part of the asserted conclusion.
example : True := trivial

end PA
