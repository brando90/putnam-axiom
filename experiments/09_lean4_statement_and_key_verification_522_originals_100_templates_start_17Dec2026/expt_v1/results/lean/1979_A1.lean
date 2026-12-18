import Mathlib

open scoped BigOperators

namespace PA

-- @@core
noncomputable abbrev answer : ℕ := 660

def Admissible (n : ℕ) (a : Fin n → ℕ) : Prop :=
  0 < n ∧ (∀ i, 0 < a i) ∧ (∑ i, a i) = 1979

def OptimalLength (n : ℕ) : Prop :=
  ∃ a : Fin n → ℕ, Admissible n a ∧
    ∀ (m : ℕ) (b : Fin m → ℕ), Admissible m b →
      (∏ j, b j) ≤ ∏ i, a i

theorem statement : {n : ℕ | OptimalLength n} = {answer} := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (n : ℕ) (a : Fin n → ℕ), Admissible n a := by
  refine ⟨1, fun _ => 1979, ?_⟩
  norm_num [Admissible]

end PA
