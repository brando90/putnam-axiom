import Mathlib

open Matrix

namespace PA

-- @@core

/-- The matrix A with entries a_{jk} = cos(jθ + kθ), where θ = 2π/n and j, k run over 1..n
(Lean's `Fin n` index `i` stands for the problem's index `i.val + 1`). -/
noncomputable def A (n : ℕ) : Matrix (Fin n) (Fin n) ℝ :=
  fun j k => Real.cos (((j : ℕ) + 1 : ℝ) * (2 * Real.pi / n) + ((k : ℕ) + 1 : ℝ) * (2 * Real.pi / n))

noncomputable abbrev answer : ℕ → ℝ := fun n => 1 - (n : ℝ) ^ 2 / 4

theorem statement (n : ℕ) (hn : 3 ≤ n) :
    (1 + A n).det = answer n := by sorry

-- @@nonvac

theorem nonvacuity : ∃ n : ℕ, 3 ≤ n := ⟨3, le_refl 3⟩

end PA
