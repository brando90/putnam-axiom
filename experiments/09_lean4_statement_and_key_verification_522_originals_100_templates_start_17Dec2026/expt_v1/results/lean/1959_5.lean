import Mathlib

open Set

namespace PA

-- @@core
noncomputable abbrev answer : ℝ :=
  (400 / 3 : ℝ) * ((3 + Real.sqrt 73) / 16)

-- The sparrow is at (s*t, 0); the predator starts at (0, h).
-- Its constant speed is v, and its first capture time is T.
def Pursuit (s v T h : ℝ) (x y : ℝ → ℝ) : Prop :=
  ContinuousOn x (Icc 0 T) ∧
  ContinuousOn y (Icc 0 T) ∧
  x 0 = 0 ∧ y 0 = h ∧
  x T = s * T ∧ y T = 0 ∧
  (∀ t ∈ Ico 0 T, 0 < (s * t - x t) ^ 2 + (y t) ^ 2) ∧
  (∀ t ∈ Ioo 0 T,
    HasDerivAt x
      (v * (s * t - x t) / Real.sqrt ((s * t - x t) ^ 2 + (y t) ^ 2)) t ∧
    HasDerivAt y
      (-v * y t / Real.sqrt ((s * t - x t) ^ 2 + (y t) ^ 2)) t)

-- Coordinates are in feet, with y positive upward.
-- The equality asserts existence as well as uniqueness of the distance.
theorem statement :
    {d : ℝ | ∃ (s v T : ℝ) (xh yh xe ye : ℝ → ℝ),
      0 < s ∧ 0 < v ∧ 0 < T ∧
      Pursuit s (2 * s) T (-100) xh yh ∧
      Pursuit s v T 50 xe ye ∧
      d = v * T} = {answer} := by
  sorry

-- @@nonvac
-- The statement has no hypotheses; existence is part of its conclusion.
example : True := trivial

end PA
