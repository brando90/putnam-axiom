import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 4 / 3

noncomputable def term (j k : ℕ) : ℝ :=
  (2 : ℝ) ^ (-((3 * k + j + (k + j) ^ 2 : ℕ) : ℤ))

theorem statement :
    (∀ j : ℕ, Summable (fun k : ℕ => term j k)) ∧
    HasSum (fun j : ℕ => ∑' k : ℕ, term j k) answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
