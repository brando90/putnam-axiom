import Mathlib

open Filter Topology

namespace PA

-- @@core
/-- Stored reference key: (1/3) (log 2 + π/√3). -/
noncomputable abbrev answer : ℝ := (1 / 3 : ℝ) * (Real.log 2 + Real.pi / Real.sqrt 3)

/-- The partial sums ∑_{n=1}^N (-1)^(n+1)/(3n-2) converge to `answer`.
The series converges only conditionally, so the sum is stated as the limit of partial sums
(Mathlib's `HasSum` means unconditional summation, which fails here). -/
theorem statement :
    Tendsto (fun N : ℕ => ∑ n ∈ Finset.Icc 1 N, (-1 : ℝ) ^ (n + 1) / (3 * (n : ℝ) - 2))
      atTop (𝓝 answer) := by
  sorry

-- @@nonvac
example : True := trivial

end PA
