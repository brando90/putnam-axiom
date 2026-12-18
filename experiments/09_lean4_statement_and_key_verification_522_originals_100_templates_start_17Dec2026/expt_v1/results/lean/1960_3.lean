import Mathlib

open scoped BigOperators

namespace PA

-- @@core
noncomputable abbrev answer : ℝ :=
  Real.exp (Real.exp (Real.exp (Real.exp 1)))

noncomputable def objective (t : Fin 5 → ℝ) : ℝ :=
  ∑ j : Fin 5, (1 - t j) * Real.exp (∑ k ∈ Finset.Iic j, t k)

theorem statement : IsGreatest (Set.range objective) answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
