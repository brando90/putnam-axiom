import Mathlib
open Finset

namespace PA

-- @@core
/-- The `i`-th term (i = 0, 1, …) of the binomial expansion of `(2 + (-1))^(-n)`
in descending powers of 2: `C(-n, i) * 2^(-n-i) * (-1)^i`, with the generalized
binomial coefficient `Ring.choose` on ℤ. -/
noncomputable def term (n i : ℕ) : ℝ :=
  ((Ring.choose (-(n : ℤ)) i : ℤ) : ℝ) * (2 : ℝ) ^ (-((n : ℤ) + i)) * (-1 : ℝ) ^ i

/-- The only parameter is the variable letter, which just renames. -/
def Dom : Prop := True

noncomputable abbrev answer : ℝ := 1 / 2

theorem statement (_h : Dom) :
    ∀ n : ℕ, 0 < n → (∑ i ∈ Finset.range n, term n i) = answer := by sorry

-- @@nonvac
theorem nonvacuity : Dom ∧ ∃ n : ℕ, 0 < n := ⟨trivial, 1, Nat.one_pos⟩

-- sanity check (n = 2): 1/4 + 2/8 = 1/2
example : term 2 0 + term 2 1 = 1 / 2 := by
  simp [term]
  norm_num

end PA
