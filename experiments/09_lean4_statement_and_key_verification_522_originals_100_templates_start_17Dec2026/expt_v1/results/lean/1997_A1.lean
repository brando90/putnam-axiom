import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 28

-- Normalize by an isometry:
-- F=(0,0), M=(11,0), H=(0,5), O=(11,5),
-- A=(0,a), B=(b,0), C=(c,0).
def Configuration (a b c : ℝ) : Prop :=
  a ≠ 0 ∧ b ≠ c ∧
  b + c = 22 ∧
  -- The altitudes from B and C both give this perpendicularity equation.
  b * c + 5 * a = 0 ∧
  -- Equal squared distances from the circumcenter O.
  (0 - 11 : ℝ)^2 + (a - 5)^2 = (b - 11)^2 + (0 - 5)^2 ∧
  (0 - 11 : ℝ)^2 + (a - 5)^2 = (c - 11)^2 + (0 - 5)^2

theorem statement :
    {l : ℝ | ∃ a b c : ℝ, Configuration a b c ∧ l = |b - c|} =
      {answer} := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ a b c : ℝ, Configuration a b c := by
  refine ⟨15, -3, 25, ?_⟩
  norm_num [Configuration]

end PA
