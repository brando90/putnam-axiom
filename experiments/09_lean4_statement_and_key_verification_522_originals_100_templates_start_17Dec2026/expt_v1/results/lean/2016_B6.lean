import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 1

noncomputable def innerTerm (k n : ℕ) : ℝ :=
  1 / (((k : ℝ) + 1) * (2 : ℝ) ^ n + 1)

theorem statement :
    (∀ k : ℕ, Summable (innerTerm k)) ∧
    HasSum (fun k : ℕ =>
      ((-1 : ℝ) ^ k / ((k : ℝ) + 1)) *
        (∑' n : ℕ, innerTerm k n)) answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
