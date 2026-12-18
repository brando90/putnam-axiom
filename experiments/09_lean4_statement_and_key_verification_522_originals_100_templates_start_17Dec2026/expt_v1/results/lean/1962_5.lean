import Mathlib

open Finset

namespace PA

-- @@core
noncomputable abbrev answer : ℕ → ℝ := fun n => (n : ℝ) * ((n : ℝ) + 1) * (2 : ℝ) ^ ((n : ℤ) - 2)

theorem statement : ∀ n : ℕ,
    (∑ k ∈ Finset.Icc 1 n, ((n.choose k : ℕ) : ℝ) * ((k : ℝ) ^ 2)) = answer n := by
  sorry

-- @@nonvac
example : True := trivial

end PA
