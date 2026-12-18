import Mathlib

open scoped BigOperators

namespace PA

-- @@core
def Valid (n : ℕ) : Prop :=
  0 < n ∧ n < 10 ^ 100 ∧
  (n : ℤ) ∣ (2 : ℤ) ^ n ∧
  ((n : ℤ) - 1) ∣ (2 : ℤ) ^ n - 1 ∧
  ((n : ℤ) - 2) ∣ (2 : ℤ) ^ n - 2

noncomputable def validNumbers : Finset ℕ := by
  classical
  exact (Finset.range (10 ^ 100)).filter Valid

noncomputable abbrev answer : ℕ := 278

theorem statement :
    validNumbers = {4, 16, 2 ^ 16, 2 ^ 256} ∧
    (∏ n ∈ validNumbers, n) = 2 ^ answer := by
  sorry

-- @@nonvac
example : True := trivial

theorem nonvacuity : ∃ n : ℕ, Valid n := by
  refine ⟨4, ?_⟩
  norm_num [Valid]

end PA
