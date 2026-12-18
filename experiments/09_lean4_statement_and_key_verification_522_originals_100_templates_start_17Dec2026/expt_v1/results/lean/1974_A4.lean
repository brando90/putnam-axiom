import Mathlib

open Finset

namespace PA

-- @@core
/-- Stored key: n / 2^(n-1) * C(n-1, ⌊(n-1)/2⌋). At n = 0, Lean's truncated subtraction gives 0 / 1 * C(0,0) = 0. -/
noncomputable abbrev answer : ℕ → ℝ :=
  fun n => (n : ℝ) / (2 : ℝ) ^ (n - 1) * (((n - 1).choose ((n - 1) / 2) : ℕ) : ℝ)

/-- For every number of tosses n, the closed form of
  (1/2^(n-1)) * ∑_{k < n/2} (n - 2k) * C(n,k)  (the sum is E|H - T|). -/
theorem statement (n : ℕ) :
    (1 / (2 : ℝ) ^ (n - 1)) *
      (∑ k ∈ (Finset.range (n + 1)).filter (fun k => 2 * k < n),
        ((n : ℝ) - 2 * (k : ℝ)) * ((n.choose k : ℕ) : ℝ)) = answer n := by
  sorry

-- @@nonvac
example : True := trivial

end PA
