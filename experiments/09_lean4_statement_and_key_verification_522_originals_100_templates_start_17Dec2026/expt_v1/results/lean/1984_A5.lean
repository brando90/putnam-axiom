import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ :=
  (Nat.factorial 1 : ℝ) * (Nat.factorial 9 : ℝ) *
    (Nat.factorial 8 : ℝ) * (Nat.factorial 4 : ℝ) / (Nat.factorial 25 : ℝ)

theorem statement :
    (∫ z in (0 : ℝ)..1, ∫ y in (0 : ℝ)..(1 - z),
      ∫ x in (0 : ℝ)..(1 - y - z),
        x ^ 1 * y ^ 9 * z ^ 8 * (1 - x - y - z) ^ 4) = answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
