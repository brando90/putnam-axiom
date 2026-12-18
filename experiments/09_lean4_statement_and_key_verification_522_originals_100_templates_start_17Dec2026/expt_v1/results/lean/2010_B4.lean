import Mathlib
open Polynomial

namespace PA

-- @@core
noncomputable abbrev answer : Polynomial ℝ := 2 * X + 1

def admissible (p q : Polynomial ℝ) : Prop :=
  (∀ x : ℝ, p.eval x * q.eval (x + 1) - p.eval (x + 1) * q.eval x = 1) ∧
  p.eval 0 = 1 ∧ p.eval 1 = 2 ∧ q.eval 0 = 0

theorem statement :
    (∃! pq : Polynomial ℝ × Polynomial ℝ, admissible pq.1 pq.2) ∧
    {s : Polynomial ℝ | ∃ p q : Polynomial ℝ, admissible p q ∧ p + q = s} =
      {answer} := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ p q : Polynomial ℝ, admissible p q := by
  refine ⟨X + 1, X, ?_⟩
  constructor
  · intro x
    simp only [eval_add, eval_X, eval_one]
    ring
  · norm_num [Polynomial.eval_add, Polynomial.eval_X, Polynomial.eval_one]

end PA
