import Mathlib

open Filter Topology

namespace PA

-- @@core
/-- The sequence a_0 = 0, a_n = 1 + sin(a_{n-1} - 1). -/
noncomputable def a : ℕ → ℝ
  | 0 => 0
  | (n + 1) => 1 + Real.sin (a n - 1)

noncomputable abbrev answer : ℝ := 1

theorem statement :
    Tendsto (fun n : ℕ => (1 / (n : ℝ)) * ∑ k ∈ Finset.Icc 1 n, a k) atTop (𝓝 answer) := by
  sorry

-- @@nonvac
example : True := trivial

end PA
