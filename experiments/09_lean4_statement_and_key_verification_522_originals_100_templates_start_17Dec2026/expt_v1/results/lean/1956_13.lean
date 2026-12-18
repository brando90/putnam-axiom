import Mathlib

namespace PA

-- @@core
-- T n represents the source term T_{n+1}.
noncomputable def T : ℕ → ℝ
  | 0 => 2
  | n + 1 => T n ^ 2 - T n + 1

noncomputable abbrev answer : ℝ := 1

theorem statement : HasSum (fun n : ℕ => 1 / T n) answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
