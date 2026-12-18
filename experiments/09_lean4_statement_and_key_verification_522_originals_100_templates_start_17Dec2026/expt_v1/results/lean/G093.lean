import Mathlib

open Polynomial

namespace PA

-- @@core

/-- The template has only rename-only (variable-letter) parameters, so `Dom` is `True`.
The answer is a function of the problem's free input `n`. -/
def Dom : Prop := True

/-- The key `± 1/n!` as a set of reals. -/
noncomputable abbrev answer (n : ℕ) : Set ℝ := {1 / (n.factorial : ℝ), -(1 / (n.factorial : ℝ))}

/-- Hypotheses of the problem. -/
def Hyp (n : ℕ) (p : Polynomial ℝ) : Prop :=
  Even n ∧ 0 < n ∧ p.Monic ∧ p.natDegree = 2 * n ∧
    ∀ k : ℤ, 1 ≤ |k| → |k| ≤ n → p.eval (1 / (k : ℝ)) = (k : ℝ) ^ 2

theorem statement (_h : Dom) (n : ℕ) (p : Polynomial ℝ) (hp : Hyp n p) :
    {x : ℝ | x ≠ 0 ∧ (¬ ∃ k : ℤ, 1 ≤ |k| ∧ |k| ≤ n ∧ x = k) ∧ p.eval (1 / x) = x ^ 2}
      = answer n := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ (n : ℕ) (p : Polynomial ℝ), Dom ∧ Hyp n p := by
  refine ⟨2, X ^ 4 - C (21 / 4 : ℝ) * X ^ 2 + C (21 / 4 : ℝ), trivial, ?_, by norm_num, ?_, ?_, ?_⟩
  · decide
  · monicity!
  · compute_degree!
  · intro k h1 h2
    have h2' : |k| ≤ 2 := by exact_mod_cast h2
    rcases abs_le.mp h2' with ⟨hl, hu⟩
    interval_cases k <;> norm_num at h1 ⊢

end PA
