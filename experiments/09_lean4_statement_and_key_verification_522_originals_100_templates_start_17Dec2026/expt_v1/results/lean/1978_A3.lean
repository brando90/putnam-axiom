import Mathlib
open MeasureTheory

namespace PA

-- @@core
def p (x : ℝ) : ℝ :=
  2 + 4 * x + 3 * x ^ 2 + 5 * x ^ 3 + 3 * x ^ 4 + 4 * x ^ 5 + 2 * x ^ 6

noncomputable def I (k : ℝ) : ℝ :=
  ∫ x in Set.Ioi (0 : ℝ), Real.rpow x k / p x

noncomputable abbrev answer : ℝ := 2

theorem statement :
    (∀ k : ℝ, 0 < k → k < 5 →
      IntegrableOn (fun x : ℝ => Real.rpow x k / p x) (Set.Ioi 0)) ∧
    {k : ℝ | 0 < k ∧ k < 5 ∧
      ∀ t : ℝ, 0 < t → t < 5 → I k ≤ I t} = {answer} := by
  sorry

-- @@nonvac
example : True := trivial

end PA
