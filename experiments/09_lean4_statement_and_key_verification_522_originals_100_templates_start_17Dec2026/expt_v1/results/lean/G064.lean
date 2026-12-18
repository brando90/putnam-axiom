import Mathlib

open Module

namespace PA

-- @@core
/-- The 0/1 vertices of the unit hypercube in ℝⁿ (the set called Z / Q / R / U / L / M / T / D / O / G in the instances). -/
def cube (n : ℕ) : Set (Fin n → ℝ) := {x | ∀ i, x i = 0 ∨ x i = 1}

/-- Template key: `2^k`. The generator parameters `Z`, `V` are rename-only letters,
so the only Lean inputs are the problem's own free inputs `n`, `k`. -/
noncomputable abbrev answer (k : ℕ) : ℕ := 2 ^ k

/-- The problem's own condition `0 ≤ k ≤ n`. -/
def Dom (n k : ℕ) : Prop := k ≤ n

/-- Maximum over all k-dimensional subspaces V of ℝⁿ of |Z ∩ V| equals 2^k. -/
theorem statement (n k : ℕ) (h : Dom n k) :
    IsGreatest
      {m : ℕ | ∃ V : Submodule ℝ (Fin n → ℝ), finrank ℝ V = k ∧
        m = (cube n ∩ (V : Set (Fin n → ℝ))).ncard}
      (answer k) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n k : ℕ, Dom n k := ⟨0, 0, le_refl 0⟩

end PA
