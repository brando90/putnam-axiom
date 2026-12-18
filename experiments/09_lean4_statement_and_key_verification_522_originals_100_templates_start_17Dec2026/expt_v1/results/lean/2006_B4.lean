import Mathlib

namespace PA

-- @@core
def cube (n : ℕ) : Set (Fin n → ℝ) :=
  {x | ∀ i, x i = 0 ∨ x i = 1}

noncomputable def vertexCount {n : ℕ}
    (V : Submodule ℝ (Fin n → ℝ)) : ℕ :=
  (cube n ∩ (V : Set (Fin n → ℝ))).ncard

noncomputable abbrev answer (k : ℕ) : ℕ := 2 ^ k

theorem statement (n k : ℕ) (hk : k ≤ n) :
    IsGreatest
      {m : ℕ | ∃ V : Submodule ℝ (Fin n → ℝ),
        Module.finrank ℝ V = k ∧ vertexCount V = m}
      (answer k) := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ n k : ℕ, k ≤ n ∧
      ∃ V : Submodule ℝ (Fin n → ℝ), Module.finrank ℝ V = k := by
  refine ⟨1, 0, Nat.zero_le 1, ⊥, ?_⟩
  simp

end PA
