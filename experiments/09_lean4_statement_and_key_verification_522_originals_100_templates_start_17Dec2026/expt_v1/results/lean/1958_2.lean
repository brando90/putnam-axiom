import Mathlib

open Real

namespace PA

-- @@core

/-- Reference key: angle (from the upward vertical, measured at the centre of the
fixed sphere) between the line of centres and the vertical when contact is lost. -/
noncomputable abbrev answer : ℝ := Real.arccos (10 / 17)

/-- Model (planar motion, rolling without slipping, starting at rest at the top):
`M` = mass of the top sphere, `a` = common radius, `g` = gravitational acceleration,
`θ` = angle of the line of centres from the vertical, `θd` = angular speed of the
line of centres. The centre of the rolling sphere moves on a circle of radius `2a`,
so its speed is `v = 2 a θd`. No slipping gives spin `ω = v / a`. The moment of
inertia is `I = (2/5) M a²`.
* Energy conservation: `½ M v² + ½ I ω² + M g (2a) cos θ = M g (2a)`.
* Radial equation with zero normal force (the moment contact is lost):
  `M g cos θ - 0 = M v² / (2a)`.
The statement says the unique angle in `(0, π)` where both hold is `answer`. -/
theorem statement (M a g : ℝ) (hM : 0 < M) (ha : 0 < a) (hg : 0 < g) :
    {θ : ℝ | 0 < θ ∧ θ < Real.pi ∧ ∃ θd : ℝ,
        (1 / 2) * M * (2 * a * θd) ^ 2
          + (1 / 2) * ((2 / 5) * M * a ^ 2) * ((2 * a * θd) / a) ^ 2
          + M * g * (2 * a) * Real.cos θ = M * g * (2 * a)
        ∧ M * g * Real.cos θ - 0 = M * (2 * a * θd) ^ 2 / (2 * a)} = {answer} := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ M a g : ℝ, 0 < M ∧ 0 < a ∧ 0 < g :=
  ⟨1, 1, 1, one_pos, one_pos, one_pos⟩

end PA
