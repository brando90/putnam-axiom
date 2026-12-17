import Mathlib

open Finset

namespace PA

-- @@core
/-- The sum the template asks for, with the problem's own upper limit ⌊(n-1)/2⌋, computed over ℚ. -/
noncomputable def S (n : ℕ) : ℚ :=
  ∑ r ∈ Finset.range ((n - 1) / 2 + 1),
    ((((n : ℚ) - 2 * (r : ℚ)) / (n : ℚ)) * (Nat.choose n r : ℚ)) ^ 2

/-- Template key: (1/n) * C(2n-2, n-1). Both letters are rename-only, so it depends only on n. -/
noncomputable abbrev answer (n : ℕ) : ℚ :=
  (1 / (n : ℚ)) * (Nat.choose (2 * n - 2) (n - 1) : ℚ)

/-- The problem says n is a positive integer. -/
def Dom (n : ℕ) : Prop := 0 < n

theorem statement (n : ℕ) (h : Dom n) : S n = answer n := by sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, Dom n := ⟨1, by unfold Dom; norm_num⟩
