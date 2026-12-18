import Mathlib

open Matrix

namespace PA

-- @@core
/-- The `(2n+1) × (2n+1)` skew-symmetric matrix `M_n`: below the diagonal, entry `(i,j)` is `1`
if `i - j ≤ n` (first `n` subdiagonals) and `-1` otherwise; above the diagonal it is the negative
of the transposed entry; the diagonal is `0`. -/
def M (n : ℕ) : Matrix (Fin (2 * n + 1)) (Fin (2 * n + 1)) ℝ := fun i j =>
  if (j : ℕ) < (i : ℕ) then (if (i : ℕ) - (j : ℕ) ≤ n then 1 else -1)
  else if (i : ℕ) < (j : ℕ) then (if (j : ℕ) - (i : ℕ) ≤ n then -1 else 1)
  else 0

noncomputable abbrev answer : ℕ → ℕ := fun n => 2 * n

theorem statement : ∀ n : ℕ, 0 < n → (M n).rank = answer n := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, 0 < n := ⟨1, Nat.one_pos⟩

-- sanity check: the definition reproduces the displayed M_1
example : M 1 = !![0, -1, 1; 1, 0, -1; -1, 1, 0] := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [M]

end PA
