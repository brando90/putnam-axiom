import Mathlib

namespace PA

-- @@core
noncomputable def nearest (n : ℕ) : ℤ :=
  round (Real.sqrt (n : ℝ))

noncomputable abbrev answer : ℝ := 3

theorem statement :
    HasSum (fun m : ℕ =>
      ((2 : ℝ) ^ nearest (m + 1) + (2 : ℝ) ^ (-nearest (m + 1))) /
        (2 : ℝ) ^ (m + 1)) answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
