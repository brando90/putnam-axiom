import Mathlib

open scoped BigOperators

namespace PA

-- @@core
noncomputable def cosinePolynomial (N : ℕ) (a : ℕ → ℝ) (x : ℝ) : ℝ :=
  1 + ∑ n ∈ Finset.Icc 1 N, a n * Real.cos (2 * Real.pi * (n : ℝ) * x)

def Admissible (N : ℕ) (a : ℕ → ℝ) : Prop :=
  1 ≤ N ∧
  (∀ n ∈ Finset.Icc 1 N, 3 ∣ n → a n = 0) ∧
  (∀ x : ℝ, 0 ≤ cosinePolynomial N a x)

noncomputable abbrev answer : ℝ := 3

theorem statement :
    IsGreatest {y : ℝ | ∃ (N : ℕ) (a : ℕ → ℝ),
      Admissible N a ∧ y = cosinePolynomial N a 0} answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (N : ℕ) (a : ℕ → ℝ), Admissible N a := by
  refine ⟨1, fun _ => 0, ?_⟩
  simp [Admissible, cosinePolynomial]

end PA
