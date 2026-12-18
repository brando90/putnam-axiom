import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 7 / 4

noncomputable def summand (n m : ℕ) : ℝ :=
  1 / (((m : ℝ) + 1) ^ 2 * ((n : ℝ) + 1) +
    ((m : ℝ) + 1) * ((n : ℝ) + 1) ^ 2 +
    2 * ((m : ℝ) + 1) * ((n : ℝ) + 1))

theorem statement :
    (∀ n : ℕ, Summable (fun m : ℕ => summand n m)) ∧
    HasSum (fun n : ℕ => ∑' m : ℕ, summand n m) answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
