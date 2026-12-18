import Mathlib

open Real Set

namespace PA

-- @@core
/-- Eigenvalue/eigenfunction pair indexed by `k : ℕ` and amplitude `B`. -/
noncomputable abbrev answer : ℕ → ℝ → ℝ × (ℝ → ℝ) := fun k B =>
  (4 / ((2 * (k : ℝ) + 1) ^ 2 * Real.pi ^ 2),
   fun x => B * Real.sin ((2 * (k : ℝ) + 1) * Real.pi * x / 2))

theorem statement (lam : ℝ) (f : ℝ → ℝ) (hf : ContinuousOn f (Icc 0 1)) :
    ((∀ x ∈ Icc (0:ℝ) 1, (∫ y in (0:ℝ)..1, min x y * f y) = lam * f x) ∧
      ∃ x ∈ Ioo (0:ℝ) 1, f x ≠ 0) ↔
    ∃ k : ℕ, ∃ B : ℝ, B ≠ 0 ∧ lam = (answer k B).1 ∧
      ∀ x ∈ Icc (0:ℝ) 1, f x = (answer k B).2 x := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (lam : ℝ) (f : ℝ → ℝ), ContinuousOn f (Icc 0 1) :=
  ⟨0, fun _ => 0, continuousOn_const⟩

end PA
