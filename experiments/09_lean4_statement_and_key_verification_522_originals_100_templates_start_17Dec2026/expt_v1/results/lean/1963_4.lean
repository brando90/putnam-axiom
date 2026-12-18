import Mathlib

open Filter

namespace PA

-- @@core

/-- Reference key: the greatest lower bound of the limsup is 1. -/
noncomputable abbrev answer : EReal := 1

/-- The set of all values of `limsup_{n→∞} n * ((1 + a_{n+1}) / a_n - 1)` (taken in `EReal`,
since it may be `+∞`) over all sequences of positive reals. The problem asks for the best
lower bound: it is the least element of this set. -/
theorem statement :
    IsLeast
      {L : EReal | ∃ a : ℕ → ℝ, (∀ n, 0 < a n) ∧
        L = Filter.limsup
          (fun n : ℕ => (((n : ℝ) * ((1 + a (n + 1)) / a n - 1) : ℝ) : EReal)) atTop}
      answer := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ a : ℕ → ℝ, ∀ n, 0 < a n :=
  ⟨fun _ => 1, fun _ => one_pos⟩

end PA
