import Mathlib

open Finset

namespace PA

-- @@core
/-- Stored key `4^k`, as a function of the problem's free input `k`.
The generator's parameters (`k`, `j`) only rename letters, so they are not Lean parameters. -/
noncomputable abbrev answer (k : ℕ) : ℕ := 4 ^ k

/-- Domain: every nonnegative integer `k` is allowed. The letter parameters give no further constraints. -/
def Dom : Prop := True

/-- For every nonnegative integer `k`, `∑_{j=0}^k 2^(k-j) * C(k+j, j) = 4^k`.
Truncated subtraction `k - j` is exact here, because `j ≤ k` on `range (k+1)`. -/
theorem statement (_h : Dom) (k : ℕ) :
    (∑ j ∈ Finset.range (k + 1), 2 ^ (k - j) * Nat.choose (k + j) j) = answer k := by
  sorry

-- @@nonvac
-- The statement has no hypotheses beyond `Dom = True`, which is trivially satisfiable.
example : True := trivial
