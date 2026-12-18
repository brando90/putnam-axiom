import Mathlib
open scoped BigOperators

namespace PA
-- @@core
noncomputable abbrev answer : ℤ := 3

noncomputable def rootPolynomial (m : Fin 5 → ℤ) : Polynomial ℤ :=
  ∏ i : Fin 5, (Polynomial.X - Polynomial.C (m i))

noncomputable def coefficientCount (m : Fin 5 → ℤ) : ℕ :=
  (rootPolynomial m).support.card

def attainableCounts : Set ℕ :=
  {k | 0 < k ∧ ∃ m : Fin 5 → ℤ,
    Function.Injective m ∧ coefficientCount m = k}

theorem statement :
    {s : ℤ | ∃ (k : ℕ) (m : Fin 5 → ℤ),
      IsLeast attainableCounts k ∧
      Function.Injective m ∧
      coefficientCount m = k ∧
      s = (k : ℤ) + ∑ i : Fin 5, m i} = {answer} := by
  sorry

-- @@nonvac
example : True := trivial

end PA
