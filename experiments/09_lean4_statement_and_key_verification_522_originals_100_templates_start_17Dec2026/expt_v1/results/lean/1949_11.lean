import Mathlib

open Filter

namespace PA

-- @@core

/-- Reference key: e (stored as an extended real, since the limsup can be +∞). -/
noncomputable abbrev answer : EReal := ((Real.exp 1 : ℝ) : EReal)

/-- The greatest lower bound, over all sequences of positive reals, of
  limsup_{n→∞} ((a₁ + a_{n+1}) / a_n)^n is `answer`.
  Indices start at 1 as in the problem; requiring `a 0 > 0` costs nothing, because
  `a 0` only appears in the term for n = 0, which does not affect the limsup. -/
theorem statement :
    IsGLB {L : EReal | ∃ a : ℕ → ℝ, (∀ n, 0 < a n) ∧
      L = Filter.limsup
        (fun n : ℕ => ((((a 1 + a (n + 1)) / a n) ^ n : ℝ) : EReal)) atTop}
      answer := by
  sorry

-- @@nonvac

/-- The admissible sequences are non-empty: the constant sequence 1 is positive. -/
theorem nonvacuity : ∃ a : ℕ → ℝ, ∀ n, 0 < a n :=
  ⟨fun _ => 1, fun _ => one_pos⟩

end PA
