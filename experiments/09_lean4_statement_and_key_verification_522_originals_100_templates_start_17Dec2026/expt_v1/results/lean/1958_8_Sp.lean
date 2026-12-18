import Mathlib

open Filter Topology

namespace PA

-- @@core
/-- b_n = ∑_{k=0}^n (n choose k)⁻¹ -/
noncomputable def b (n : ℕ) : ℝ :=
  ∑ k ∈ Finset.range (n + 1), ((n.choose k : ℝ))⁻¹

noncomputable abbrev answer : ℝ := 2

theorem statement : Tendsto b atTop (𝓝 answer) := by
  sorry

-- @@nonvac
example : True := trivial

end PA
