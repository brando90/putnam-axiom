import Mathlib

open Real

namespace PA

-- @@core

/-- `f n x = cos(x) cos(2x) ⋯ cos(nx)` -/
noncomputable def f (n : ℕ) (x : ℝ) : ℝ :=
  ∏ k ∈ Finset.Icc 1 n, Real.cos ((k : ℝ) * x)

noncomputable abbrev answer : ℕ := 18

theorem statement :
    IsLeast {n : ℕ | 0 < n ∧ |deriv (deriv (f n)) 0| > 2023} answer := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ n : ℕ, 0 < n := ⟨1, Nat.one_pos⟩

end PA
