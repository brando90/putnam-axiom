import Mathlib

open Polynomial

namespace PA

-- @@core
noncomputable abbrev answer (n : ℕ) : Set ℝ :=
  {1 / (n.factorial : ℝ), -(1 / (n.factorial : ℝ))}

theorem statement (n : ℕ) (hn : 0 < n) (heven : Even n)
    (p : Polynomial ℝ) (hmonic : p.Monic) (hdeg : p.natDegree = 2 * n)
    (hvalues : ∀ k : ℤ, 1 ≤ |k| → |k| ≤ (n : ℤ) →
      p.eval (1 / (k : ℝ)) = (k : ℝ) ^ 2) :
    {x : ℝ | x ≠ 0 ∧ p.eval (1 / x) = x ^ 2 ∧
      ¬ ∃ k : ℤ, 1 ≤ |k| ∧ |k| ≤ (n : ℤ) ∧ x = (k : ℝ)} = answer n := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (n : ℕ) (p : Polynomial ℝ),
    0 < n ∧ Even n ∧ p.Monic ∧ p.natDegree = 2 * n ∧
    (∀ k : ℤ, 1 ≤ |k| → |k| ≤ (n : ℤ) →
      p.eval (1 / (k : ℝ)) = (k : ℝ) ^ 2) := by
  refine ⟨2, X ^ 4 - C (21 / 4 : ℝ) * X ^ 2 + C (21 / 4 : ℝ),
    by norm_num, by decide, ?_, ?_, ?_⟩
  · monicity!
  · compute_degree!
  · intro k hk₁ hk₂
    obtain ⟨hlo, hhi⟩ := abs_le.mp hk₂
    interval_cases k <;> norm_num [Polynomial.eval_add, Polynomial.eval_sub,
      Polynomial.eval_mul, Polynomial.eval_pow] at *

end PA
