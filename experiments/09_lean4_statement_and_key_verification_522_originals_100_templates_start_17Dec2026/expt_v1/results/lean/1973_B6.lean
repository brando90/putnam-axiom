import Mathlib

open Real

namespace PA

-- @@core

/-- The expression |sin²θ · sin³(2θ) · sin³(4θ) ⋯ sin³(2^{n-1}θ) · sin(2ⁿθ)|. -/
noncomputable def expr (n : ℕ) (θ : ℝ) : ℝ :=
  |Real.sin θ ^ 2 * (∏ k ∈ Finset.Ico 1 n, Real.sin (2 ^ k * θ) ^ 3) * Real.sin (2 ^ n * θ)|

noncomputable abbrev answer : ℝ := Real.pi / 3

/-- For every n ≥ 1, `answer` is the least positive θ in [0, 2π] at which
the expression reaches its maximum over [0, 2π]. -/
theorem statement (n : ℕ) (hn : 1 ≤ n) :
    IsLeast
      {θ : ℝ | 0 < θ ∧ θ ≤ 2 * Real.pi ∧
        ∀ φ ∈ Set.Icc (0 : ℝ) (2 * Real.pi), expr n φ ≤ expr n θ}
      answer := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ n : ℕ, 1 ≤ n := ⟨1, le_refl 1⟩

end PA
