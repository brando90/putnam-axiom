import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 2

theorem statement :
    HasSum (fun n : ℕ =>
      (6 : ℝ) ^ (n + 1) /
        (((3 : ℝ) ^ (n + 1) - 2 ^ (n + 1)) *
          (3 ^ (n + 2) - 2 ^ (n + 2)))) answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
