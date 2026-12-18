import Mathlib

open scoped BigOperators

namespace PA

-- @@core
noncomputable def f (N : ℕ) (x : ℝ) : ℝ :=
  ∑ n ∈ Finset.range (N + 1),
    (((N : ℝ) + (1 : ℝ) / 2 - (n : ℝ)) /
      (((N : ℝ) + 1) * (2 * (n : ℝ) + 1))) *
      Real.sin ((2 * (n : ℝ) + 1) * x)

noncomputable abbrev answer : ℝ := Real.pi / 4

theorem statement :
    IsLeast {M : ℝ | ∀ N : ℕ, 0 < N → ∀ x : ℝ, f N x ≤ M} answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
