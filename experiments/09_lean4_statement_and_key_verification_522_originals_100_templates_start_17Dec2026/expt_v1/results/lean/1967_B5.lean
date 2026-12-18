import Mathlib

open Finset

namespace PA

-- @@core

/-- Generalized binomial coefficient `C(r, i) = r (r-1) ... (r-i+1) / i!` for real `r`. -/
noncomputable def genChoose (r : ℝ) (i : ℕ) : ℝ :=
  (∏ j ∈ Finset.range i, (r - (j : ℝ))) / (Nat.factorial i : ℝ)

/-- The `i`-th term (0-indexed) of the binomial expansion of `(2 + (-1))^(-n)`:
`C(-n, i) * 2^(-n-i) * (-1)^i`. -/
noncomputable def term (n i : ℕ) : ℝ :=
  genChoose (-(n : ℝ)) i * (2 : ℝ) ^ (-((n : ℤ) + (i : ℤ))) * (-1 : ℝ) ^ i

noncomputable abbrev answer : ℝ := 1 / 2

theorem statement : ∀ n : ℕ, 0 < n → (∑ i ∈ Finset.range n, term n i) = answer := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ n : ℕ, 0 < n := ⟨1, by norm_num⟩

end PA
