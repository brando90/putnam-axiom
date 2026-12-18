import Mathlib

open Finset

namespace PA

-- @@core
/-- The set of sign 4-tuples realized by solutions with all coordinates nonzero. -/
def signTuples (a b : Fin 4 → ℝ) : Set (Fin 4 → SignType) :=
  { s | ∃ x : Fin 4 → ℝ, (∀ i, x i ≠ 0) ∧
      (∑ i, a i * x i = 0) ∧ (∑ i, b i * x i = 0) ∧
      ∀ i, SignType.sign (x i) = s i }

noncomputable abbrev answer : ℕ := 8

theorem statement :
    IsGreatest
      { N : ℕ | ∃ a b : Fin 4 → ℝ, a 0 * b 1 - a 1 * b 0 ≠ 0 ∧
          N = (signTuples a b).ncard }
      answer := by sorry

-- @@nonvac
theorem nonvacuity : ∃ a b : Fin 4 → ℝ, a 0 * b 1 - a 1 * b 0 ≠ 0 := by
  refine ⟨![1, 0, 0, 0], ![0, 1, 0, 0], ?_⟩
  norm_num

end PA
