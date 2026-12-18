import Mathlib

namespace PA

-- @@core
/-- Number of decimal digits of `x`, with `0` written as the single digit "0". -/
def numDigits (x : ℕ) : ℕ := max 1 (Nat.digits 10 x).length

/-- `A n` for `n ≥ 1`: `A 1 = 0`, `A 2 = 1`, and for `n > 2`, `A n` is the decimal
concatenation of `A (n-1)` followed by `A (n-2)`. `A 0` is an unused placeholder. -/
def A : ℕ → ℕ
  | 0 => 0
  | 1 => 0
  | 2 => 1
  | (n + 3) => A (n + 2) * 10 ^ numDigits (A (n + 1)) + A (n + 1)

noncomputable abbrev answer : ℕ → ℕ := fun m => 3 * m ^ 2 - 2 * m

/-- The sum of the first `m` indices `n ≥ 1` with `11 ∣ A n` equals `answer m`. -/
theorem statement (m : ℕ) :
    (∑ k ∈ Finset.range m, Nat.nth (fun n => 1 ≤ n ∧ 11 ∣ A n) k) = answer m := by
  sorry

-- @@nonvac
example : True := trivial

end PA
