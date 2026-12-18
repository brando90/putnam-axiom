import Mathlib

namespace PA

-- @@core
noncomputable def A (n : ℕ) : Matrix (Fin n) (Fin n) ℝ :=
  fun i j => 1 / ((min (i.val + 1) (j.val + 1) : ℕ) : ℝ)

noncomputable abbrev answer (n : ℕ) : ℝ :=
  (-1 : ℝ) ^ (n - 1) /
    ((Nat.factorial (n - 1) : ℝ) * (Nat.factorial n : ℝ))

theorem statement (n : ℕ) (hn : 0 < n) :
    Matrix.det (A n) = answer n := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, 0 < n := by
  exact ⟨1, Nat.zero_lt_succ 0⟩

end PA
