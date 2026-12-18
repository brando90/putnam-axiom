import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 2 / 5

-- The rectangle has vertices (±b/2, ±h/2) on the unit circle.
-- The triangle has base endpoints (±b/2, h/2) and apex (0, 1).
def Configuration (b h : ℝ) : Prop :=
  0 < b ∧ 0 < h ∧ (b / 2) ^ 2 + (h / 2) ^ 2 = 1

def rectangleArea (b h : ℝ) : ℝ := b * h

noncomputable def triangleArea (b h : ℝ) : ℝ :=
  b * (1 - h / 2) / 2

theorem statement (b h : ℝ) (hc : Configuration b h) :
    rectangleArea b h = triangleArea b h ↔ h = answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ b h : ℝ, Configuration b h := by
  refine ⟨8 / 5, 6 / 5, ?_⟩
  norm_num [Configuration]

end PA
