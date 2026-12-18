import Mathlib

open Finset

namespace PA

-- @@core

/-- `m` has the property for `n`: some strictly increasing reals in (-1, 1),
indexed `x 0 < x 1 < ... < x (2n-1)`, make the interval lengths
`x (2i+1)^(2k-1) - x (2i)^(2k-1)` add up to 1 for every integer `k` with `1 ≤ k ≤ m`. -/
def HasProp (n : ℕ) (m : ℤ) : Prop :=
  ∃ x : ℕ → ℝ,
    (∀ i : ℕ, i + 1 < 2 * n → x i < x (i + 1)) ∧
    -1 < x 0 ∧ x (2 * n - 1) < 1 ∧
    ∀ k : ℕ, 1 ≤ k → (k : ℤ) ≤ m →
      (∑ i ∈ Finset.range n, (x (2 * i + 1) ^ (2 * k - 1) - x (2 * i) ^ (2 * k - 1))) = 1

noncomputable abbrev answer : ℕ → ℤ := fun n => (n : ℤ)

theorem statement (n : ℕ) (hn : 0 < n) :
    IsGreatest {m : ℤ | HasProp n m} (answer n) := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ n : ℕ, 0 < n := ⟨1, Nat.one_pos⟩

end PA
