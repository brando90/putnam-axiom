import Mathlib

open Matrix

namespace PA

-- @@core
/-- `S n`: for `n ≥ 1`, the number of `n × n` matrices with nonnegative integer entries that are
symmetric and whose every column sums to 1; `S 0 = 1` by definition. -/
noncomputable def S (n : ℕ) : ℕ :=
  if n = 0 then 1 else
    Nat.card {M : Matrix (Fin n) (Fin n) ℕ //
      (∀ i j, M i j = M j i) ∧ (∀ j, ∑ i, M i j = 1)}

noncomputable abbrev answer : ℝ → ℝ := fun x => Real.exp (x + x ^ 2 / 2)

theorem statement :
    ∀ x : ℝ, HasSum (fun n : ℕ => (S n : ℝ) * x ^ n / (n.factorial : ℝ)) (answer x) := by
  sorry

-- @@nonvac
example : True := trivial

end PA
