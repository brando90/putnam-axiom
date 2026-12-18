import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer (k : ℕ) : ℝ := (k : ℝ) ^ 2 - 1

noncomputable def value (k : ℕ) (A B : ℝ) : ℝ :=
  |(Real.cos ((k : ℝ) * B) * Real.cos A -
      Real.cos ((k : ℝ) * A) * Real.cos B) /
    (Real.cos B - Real.cos A)|

theorem statement (k : ℕ) (hk : 0 < k) :
    IsLeast {M : ℝ | ∀ A B : ℝ,
      Real.cos B - Real.cos A ≠ 0 → value k A B ≤ M}
      (answer k) := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ k : ℕ, 0 < k ∧ ∃ A B : ℝ, Real.cos B - Real.cos A ≠ 0 := by
  refine ⟨1, by decide, Real.pi, 0, ?_⟩
  norm_num

end PA
