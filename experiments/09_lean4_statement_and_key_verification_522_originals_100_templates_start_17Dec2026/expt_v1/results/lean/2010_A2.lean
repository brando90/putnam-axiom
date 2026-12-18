import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ → ℝ := fun x => x

def Admissible (f : ℝ → ℝ) : Prop :=
  Differentiable ℝ f ∧
  (∀ (x : ℝ) (n : ℕ), 0 < n →
    deriv f x = (f (x + (n : ℝ)) - f x) / (n : ℝ)) ∧
  f 1 = 1 ∧ f 2 = 2

theorem statement : ∀ f : ℝ → ℝ, Admissible f ↔ f = answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ f : ℝ → ℝ, Admissible f := by
  refine ⟨fun x => x, differentiable_id, ?_, rfl, rfl⟩
  intro x n hn
  have hn0 : (n : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hn)
  simp [hn0]

end PA
