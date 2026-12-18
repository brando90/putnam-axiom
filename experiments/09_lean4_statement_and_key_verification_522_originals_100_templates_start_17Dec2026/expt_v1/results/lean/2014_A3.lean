import Mathlib

open Filter
open scoped BigOperators Topology

namespace PA

-- @@core
noncomputable def a : ℕ → ℝ
  | 0 => 5 / 2
  | n + 1 => (a n) ^ 2 - 2

noncomputable abbrev answer : ℝ := 3 / 7

theorem statement :
    Tendsto (fun n : ℕ => ∏ k ∈ Finset.range n, (1 - 1 / a k))
      atTop (𝓝 answer) := by
  sorry

-- @@nonvac
example : True := trivial

end PA
