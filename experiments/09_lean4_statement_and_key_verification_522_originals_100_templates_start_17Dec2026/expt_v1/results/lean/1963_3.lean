import Mathlib
open Set

namespace PA

-- @@core
/-- `deltaOp k y = δ(δ-1)⋯(δ-k+1) y` with `δ = x d/dx`, derivatives taken within `[1,∞)`. -/
noncomputable def deltaOp : ℕ → (ℝ → ℝ) → (ℝ → ℝ)
  | 0, y => y
  | k + 1, y => fun x => x * derivWithin (deltaOp k y) (Ici (1:ℝ)) x - (k : ℝ) * deltaOp k y x

noncomputable abbrev answer (n : ℕ) (f : ℝ → ℝ) : ℝ → ℝ :=
  fun x => ∫ t in (1:ℝ)..x, (x - t) ^ (n - 1) / ((n - 1).factorial : ℝ) * (f t / t ^ n)

theorem statement (n : ℕ) (hn : 1 ≤ n) (f : ℝ → ℝ) (hf : ContinuousOn f (Ici 1)) (y : ℝ → ℝ) :
    (ContDiffOn ℝ n y (Ici 1) ∧
      (∀ x ∈ Ici (1:ℝ), deltaOp n y x = f x) ∧
      (∀ k < n, iteratedDerivWithin k y (Ici 1) 1 = 0)) ↔
    (∀ x ∈ Ici (1:ℝ), y x = answer n f x) := by sorry

-- @@nonvac
theorem nonvacuity : ∃ (n : ℕ) (f : ℝ → ℝ), 1 ≤ n ∧ ContinuousOn f (Ici 1) :=
  ⟨1, fun _ => 0, le_refl _, continuousOn_const⟩

end PA
