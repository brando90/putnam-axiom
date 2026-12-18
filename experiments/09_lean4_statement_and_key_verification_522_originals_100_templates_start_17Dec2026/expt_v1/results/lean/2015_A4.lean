import Mathlib

namespace PA

-- @@core
def S (x : ℝ) : Set ℕ :=
  {n | 0 < n ∧ Even (Int.floor ((n : ℝ) * x))}

noncomputable def f (x : ℝ) : ℝ :=
  ∑' n : S x, 1 / (2 : ℝ) ^ (n : ℕ)

noncomputable abbrev answer : ℝ := 4 / 7

theorem statement :
    IsGreatest {L : ℝ | ∀ x ∈ Set.Ico (0 : ℝ) 1, L ≤ f x} answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
