import Mathlib

namespace PA

-- @@core
/-- Stored reference key. -/
noncomputable abbrev answer : ℝ := 4

/-- The best upper bound of |f'(x)| on |x| ≤ 1, over all real quadratics
f(x) = a x^2 + b x + c with |f(x)| ≤ 1 on |x| ≤ 1, is `answer`; it is attained. -/
theorem statement :
    IsGreatest
      {m : ℝ | ∃ a b c : ℝ,
        (∀ x : ℝ, |x| ≤ 1 → |a * x ^ 2 + b * x + c| ≤ 1) ∧
        ∃ x : ℝ, |x| ≤ 1 ∧ m = |2 * a * x + b|}
      answer := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ a b c : ℝ, ∀ x : ℝ, |x| ≤ 1 → |a * x ^ 2 + b * x + c| ≤ 1 :=
  ⟨0, 0, 0, fun x _ => by simp⟩

end PA
