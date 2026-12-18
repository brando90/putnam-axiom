import Mathlib

open Real

namespace PA

-- @@core

/-- The integrand's polynomial factor: 1 + (x-t)/1! + ... + (x-t)^(n-1)/(n-1)!. -/
noncomputable def poly (n : ℕ) (x t : ℝ) : ℝ :=
  ∑ k ∈ Finset.range n, (x - t) ^ k / (k.factorial : ℝ)

/-- F_n(x) = ∫_0^x [Σ_{k<n} (x-t)^k/k!] e^{nt} dt. -/
noncomputable def F (n : ℕ) (x : ℝ) : ℝ :=
  ∫ t in (0:ℝ)..x, poly n x t * Real.exp ((n : ℝ) * t)

/-- Stored reference key: (n^n - 1)/(n - 1) e^{nx} + e^x.
    Lean's `x / 0 = 0` makes `answer 1 x = exp x`. -/
noncomputable abbrev answer (n : ℕ) (x : ℝ) : ℝ :=
  ((n : ℝ) ^ n - 1) / ((n : ℝ) - 1) * Real.exp ((n : ℝ) * x) + Real.exp x

/-- Core calculus question: the n-th derivative of F_n equals the key, for every n ≥ 1
    and every real x. The source's "return their sum" instruction is a grading
    convention about syntax, so it cannot be stated extensionally (see NOTES). -/
theorem statement :
    ∀ n : ℕ, 1 ≤ n → ∀ x : ℝ, iteratedDeriv n (F n) x = answer n x := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ n : ℕ, ∃ _x : ℝ, 1 ≤ n := ⟨1, 0, le_refl 1⟩

end PA
