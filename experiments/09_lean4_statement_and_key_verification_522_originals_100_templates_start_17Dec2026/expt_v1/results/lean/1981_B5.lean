import Mathlib

open Real

namespace PA

-- @@core

/-- Number of ones in the base-two expansion of `n`. -/
def B (n : ℕ) : ℕ := (Nat.digits 2 n).count 1

/-- Stored key: the value is the rational number 4. -/
noncomputable abbrev answer : ℚ := 4

/-- The series ∑_{n ≥ 1} B(n)/(n(n+1)) converges, and its exponential is the
rational number `answer`. Index shifted: term `k` corresponds to `n = k + 1`. -/
theorem statement :
    Summable (fun k : ℕ => ((B (k + 1) : ℝ) / (((k : ℝ) + 1) * ((k : ℝ) + 2)))) ∧
    Real.exp (∑' k : ℕ, ((B (k + 1) : ℝ) / (((k : ℝ) + 1) * ((k : ℝ) + 2)))) =
      ((answer : ℚ) : ℝ) := by
  sorry

-- @@nonvac

example : True := trivial

end PA
