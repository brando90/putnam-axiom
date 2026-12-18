import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℚ := 2019 / 1010

def FitsData (p : Polynomial ℝ) : Prop :=
  p.natDegree = 1008 ∧
  ∀ n : ℕ, n ≤ 1008 →
    p.eval (2 * (n : ℝ) + 1) = (Nat.fib (2 * n + 1) : ℝ)

theorem statement :
    ∀ p : Polynomial ℝ, FitsData p →
      ∃ j k : ℤ, 1 ≤ j ∧ 1 ≤ k ∧
        (j : ℚ) / (k : ℚ) = answer ∧
        p.eval 2019 =
          (Nat.fib j.toNat : ℝ) - (Nat.fib k.toNat : ℝ) := by
  sorry

-- @@nonvac
-- A witness is the Newton interpolation polynomial for the given values.
-- Its leading coefficient is F_1009 / (2^1008 * 1008!), which is nonzero.
-- A complete Lean proof of this witness's interpolation and exact degree
-- has not been obtained here.

end PA
