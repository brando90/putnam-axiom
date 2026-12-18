import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer (n : ℤ) : ℕ := (2 * n - 2).toNat

noncomputable def negativeCoefficientsOfSquare (p : Polynomial ℝ) : ℕ := by
  classical
  exact ((p ^ 2).support.filter (fun i => (p ^ 2).coeff i < 0)).card

theorem statement (n : ℤ) (hn : 2 ≤ n) :
    IsGreatest
      {k : ℕ | ∃ p : Polynomial ℝ,
        p.degree = (n.toNat : WithBot ℕ) ∧
        negativeCoefficientsOfSquare p = k}
      (answer n) := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ n : ℤ, 2 ≤ n ∧ ∃ p : Polynomial ℝ,
      p.degree = (n.toNat : WithBot ℕ) := by
  refine ⟨2, by norm_num, Polynomial.X ^ 2, ?_⟩
  simp

end PA
