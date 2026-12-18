import Mathlib

open MvPolynomial

namespace PA

-- @@core
noncomputable def expression (ε : ℝ) (n : ℕ) : MvPolynomial (Fin 2) ℝ :=
  (X 0 + X 1) ^ n *
    ((X 0) ^ 2 - C (2 - ε) * X 0 * X 1 + (X 1) ^ 2)

def PositiveCoefficients (ε : ℝ) (n : ℕ) : Prop :=
  ∀ k : ℕ, k ≤ n + 2 →
    0 < coeff (Finsupp.single 0 k + Finsupp.single 1 (n + 2 - k))
      (expression ε n)

noncomputable abbrev answer : ℕ := 1999

theorem statement (ε : ℝ) (hε : 0 < ε ∧ ε < 1) :
    (∃ N : ℕ, ∀ n : ℕ, N ≤ n → PositiveCoefficients ε n) ∧
    IsLeast {n : ℕ | PositiveCoefficients (1 / 500 : ℝ) n} answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ ε : ℝ, 0 < ε ∧ ε < 1 := by
  exact ⟨1 / 500, by norm_num⟩

end PA
