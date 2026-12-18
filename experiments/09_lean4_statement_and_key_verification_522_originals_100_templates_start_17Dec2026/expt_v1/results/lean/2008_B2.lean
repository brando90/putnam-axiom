import Mathlib

open Filter
open scoped Topology

namespace PA

-- @@core
noncomputable def F : ℕ → ℝ → ℝ
  | 0 => Real.log
  | n + 1 => fun x => ∫ t in (0 : ℝ)..x, F n t

noncomputable abbrev answer : ℝ := -1

theorem statement :
    Tendsto (fun n : ℕ => (n.factorial : ℝ) * F n 1 / Real.log (n : ℝ))
      atTop (𝓝 answer) := by
  sorry

-- @@nonvac
example : True := trivial

end PA
