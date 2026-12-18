import Mathlib

open Polynomial

namespace PA

-- @@core
noncomputable def Gamma (p : Polynomial ℝ) : ℝ :=
  ∑ i ∈ Finset.range (p.natDegree + 1), (p.coeff i) ^ 2

noncomputable def f : Polynomial ℝ :=
  3 * X ^ 2 + 7 * X + 2

noncomputable abbrev answer : Polynomial ℝ :=
  6 * X ^ 2 + 5 * X + 1

theorem statement :
    answer.eval 0 = 1 ∧
    ∀ n : ℕ, 1 ≤ n → Gamma (f ^ n) = Gamma (answer ^ n) := by
  sorry

-- @@nonvac
example : True := trivial

end PA
