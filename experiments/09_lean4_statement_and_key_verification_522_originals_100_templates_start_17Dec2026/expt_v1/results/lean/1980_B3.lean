import Mathlib

open Real

namespace PA

-- @@core

/-- The sequence `u_0 = a`, `u_{n+1} = 2 u_n - n^2`, over the reals. -/
noncomputable def u (a : ℝ) : ℕ → ℝ
  | 0 => a
  | n + 1 => 2 * u a n - ((n : ℝ) ^ 2)

noncomputable abbrev answer : ℝ := 3

/-- `answer` is the least real `a` for which `u_n > 0` for every `n ≥ 0`. -/
theorem statement : IsLeast {a : ℝ | ∀ n : ℕ, u a n > 0} answer := by sorry

-- @@nonvac
example : True := trivial
