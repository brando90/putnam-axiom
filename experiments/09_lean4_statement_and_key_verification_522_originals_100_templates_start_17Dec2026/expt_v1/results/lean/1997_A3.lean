import Mathlib

open MeasureTheory Set

namespace PA

-- @@core

/-- The left series: x - x^3/2 + x^5/(2·4) - x^7/(2·4·6) + ⋯,
    whose n-th term is (-1)^n x^(2n+1) / (2·4·⋯·(2n)). -/
noncomputable def leftSeries (x : ℝ) : ℝ :=
  ∑' n : ℕ, (-1 : ℝ) ^ n * x ^ (2 * n + 1) /
    ∏ i ∈ Finset.range n, (2 * ((i : ℝ) + 1))

/-- The right series: 1 + x^2/2^2 + x^4/(2^2·4^2) + x^6/(2^2·4^2·6^2) + ⋯,
    whose n-th term is x^(2n) / (2^2·4^2·⋯·(2n)^2). -/
noncomputable def rightSeries (x : ℝ) : ℝ :=
  ∑' n : ℕ, x ^ (2 * n) /
    ∏ i ∈ Finset.range n, (2 * ((i : ℝ) + 1)) ^ 2

noncomputable abbrev answer : ℝ := Real.sqrt (Real.exp 1)

theorem statement :
    IntegrableOn (fun x : ℝ => leftSeries x * rightSeries x) (Ioi 0) ∧
    (∫ x in Ioi (0 : ℝ), leftSeries x * rightSeries x) = answer := by
  sorry

-- @@nonvac

example : True := trivial

end PA
