import Mathlib

open Polynomial

namespace PA

-- @@core
noncomputable def f (n : ℕ) : ℝ :=
  ∑ k ∈ Finset.Icc 1 n, (Nat.factorial k : ℝ)

noncomputable abbrev answer : Polynomial ℝ :=
  2 * X + 5

theorem statement :
    {D : Polynomial ℝ | ∃ P Q : Polynomial ℝ,
      (∀ n : ℕ, 1 ≤ n →
        f (n + 2) = P.eval (n : ℝ) * f (n + 1) + Q.eval (n : ℝ) * f n) ∧
      D = P - Q} = {answer} := by
  sorry

-- @@nonvac
example : True := trivial

end PA
