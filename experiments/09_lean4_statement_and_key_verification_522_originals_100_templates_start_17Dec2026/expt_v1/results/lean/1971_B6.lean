import Mathlib

open Finset

namespace PA

-- @@core

/-- The greatest odd divisor of `n`, for `n ≥ 1`: the largest `d ≤ n` with `d ∣ n` and `d` odd. -/
def delta (n : ℕ) : ℕ := Nat.findGreatest (fun d => d ∣ n ∧ d % 2 = 1) n

noncomputable abbrev answer : ℝ := 2 / 3

/-- The least upper bound (supremum) of `|∑_{n=1}^x δ(n)/n - 2x/3|` over positive integers `x`
    is `answer`. -/
theorem statement :
    IsLUB {y : ℝ | ∃ x : ℕ, 0 < x ∧
      y = |(∑ n ∈ Finset.Icc 1 x, ((delta n : ℝ) / (n : ℝ))) - 2 * (x : ℝ) / 3|} answer := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ x : ℕ, 0 < x := ⟨1, Nat.one_pos⟩

end PA
