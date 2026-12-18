import Mathlib

open Filter
open scoped Topology

namespace PA

-- @@core
noncomputable def F (x : ℝ) : ℝ :=
  (x ^ 4 / Real.exp (x ^ 3)) *
    (∫ u in (0 : ℝ)..x, ∫ v in (0 : ℝ)..(x - u),
      Real.exp (u ^ 3 + v ^ 3))

noncomputable abbrev answer : ℝ := 2 / 9

theorem statement : Tendsto F atTop (𝓝 answer) := by
  sorry

-- @@nonvac
example : True := trivial

end PA
