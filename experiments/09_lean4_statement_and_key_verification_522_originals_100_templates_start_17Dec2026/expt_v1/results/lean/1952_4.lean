import Mathlib

open Real

namespace PA

-- @@core

/-- Radius on the flag map of the parallel with co-latitude `α` (in radians):
proportional to the co-latitude, with proportionality constant `k`. -/
noncomputable def mapRadius (k α : ℝ) : ℝ := k * α

/-- East–West linear scale at co-latitude `α`, on an earth of radius `R`.
A parallel of length `2π R sin α` is drawn as a circle of length `2π · mapRadius k α`. -/
noncomputable def ewScale (k R α : ℝ) : ℝ := mapRadius k α / (R * Real.sin α)

/-- North–South linear scale at co-latitude `α`. A meridian arc `R dα` is drawn
as a radial segment `d(mapRadius k α)`. -/
noncomputable def nsScale (k R α : ℝ) : ℝ := deriv (fun a => mapRadius k a) α / R

noncomputable abbrev answer : ℝ := 4 * Real.pi / (3 * Real.sqrt 3)

/-- At 30° S (co-latitude 120° = 2π/3), East–West distances are exaggerated
relative to North–South distances by the factor `answer`, whatever the map
constant `k` and earth radius `R` are. -/
theorem statement (k R : ℝ) (hk : 0 < k) (hR : 0 < R) :
    ewScale k R (2 * Real.pi / 3) / nsScale k R (2 * Real.pi / 3) = answer := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ k R : ℝ, 0 < k ∧ 0 < R :=
  ⟨1, 1, one_pos, one_pos⟩

end PA
