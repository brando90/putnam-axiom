import Mathlib

open Filter

namespace PA

-- @@core
noncomputable abbrev answer : ℝ → ℝ := fun a => a - 1

def IsSequence (a : ℝ) (S : ℕ → ℝ) : Prop :=
  S 1 = Real.log a ∧
    ∀ n : ℕ, 1 < n →
      S n = ∑ i ∈ Finset.Icc 1 (n - 1), Real.log (a - S i)

theorem statement (a : ℝ) (S : ℕ → ℝ)
    (ha : 1 ≤ a) (hS : IsSequence a S) :
    (∀ n : ℕ, 1 ≤ n → 0 < a - S n) ∧
      Tendsto S atTop (nhds (answer a)) := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ (a : ℝ) (S : ℕ → ℝ), 1 ≤ a ∧ IsSequence a S := by
  refine ⟨1, fun _ => 0, le_rfl, ?_⟩
  simp [IsSequence]

end PA
