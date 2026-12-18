import Mathlib

open Filter

namespace PA

-- @@core
noncomputable def a (d : ℝ) (m : ℕ) : ℕ → ℝ
  | 0 => d / (2 : ℝ) ^ m
  | j + 1 => (a d m j) ^ 2 + 2 * a d m j

noncomputable abbrev answer (d : ℝ) : ℝ := Real.exp d - 1

theorem statement (d : ℝ) :
    Tendsto (fun n : ℕ => a d n n) atTop (nhds (answer d)) := by
  sorry

-- @@nonvac
example : True := trivial

end PA
