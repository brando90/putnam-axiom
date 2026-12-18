import Mathlib
open Polynomial

namespace PA

-- @@core
/-- Representatives with a₀ = 1 (leading coefficient 1) of the polynomials of degree n ≥ 1
whose coefficients are all ±1 and whose zeros are all real (i.e. the polynomial splits over ℝ). -/
def S : Set (Polynomial ℝ) :=
  {p | 1 ≤ p.natDegree ∧ p.leadingCoeff = 1 ∧
    (∀ i ≤ p.natDegree, p.coeff i = 1 ∨ p.coeff i = -1) ∧ p.Splits (RingHom.id ℝ)}

noncomputable abbrev answer : Polynomial ℝ := 2 * X ^ 3 + 2 * X ^ 2 - 2

theorem statement : S.Finite ∧ (∑ᶠ p ∈ S, p) = answer := by sorry

-- @@nonvac
theorem nonvacuity : ∃ p : Polynomial ℝ, 1 ≤ p.natDegree ∧ p.leadingCoeff = 1 ∧
    (∀ i ≤ p.natDegree, p.coeff i = 1 ∨ p.coeff i = -1) ∧ p.Splits (RingHom.id ℝ) := by
  refine ⟨X - C 1, ?_, leadingCoeff_X_sub_C _, ?_, splits_X_sub_C _⟩
  · rw [natDegree_X_sub_C]
  · intro i hi
    rw [natDegree_X_sub_C] at hi
    interval_cases i <;> simp [coeff_X, coeff_one]

end PA
