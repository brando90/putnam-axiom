import Mathlib

namespace PA

-- @@core
noncomputable def f : ℕ → ℝ → ℝ
  | 0 => Real.exp
  | n + 1 => fun x => x * deriv (f n) x

noncomputable abbrev answer : ℝ := Real.exp (Real.exp 1)

theorem statement :
    HasSum (fun n : ℕ => f n 1 / (Nat.factorial n : ℝ)) answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
