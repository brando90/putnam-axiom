import Mathlib

open Filter Topology

namespace PA

-- @@core

/-- `nest k d = √(1 + k √(1 + (k+1) √( ⋯ √(1 + (k+d)) ⋯ )))`, a radical of depth `d+1`. -/
noncomputable def nest : ℕ → ℕ → ℝ
  | k, 0 => Real.sqrt (1 + (k : ℝ))
  | k, d + 1 => Real.sqrt (1 + (k : ℝ) * nest (k + 1) d)

/-- The `d`-th truncation `√(1 + 2√(1 + 3√(⋯ √(1 + (d+1)√(1 + (d+2))))))`. -/
noncomputable def a (d : ℕ) : ℝ := nest 2 d

noncomputable abbrev answer : ℝ := 3

theorem statement : IsLUB (Set.range a) answer ∧ Tendsto a atTop (𝓝 answer) := by sorry

-- @@nonvac

example : True := trivial

end PA
