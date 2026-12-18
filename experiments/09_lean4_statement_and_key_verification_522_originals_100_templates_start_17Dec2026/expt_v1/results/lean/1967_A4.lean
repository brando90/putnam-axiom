import Mathlib

open MeasureTheory intervalIntegral

namespace PA

-- @@core

/-- `λ` admits a solution: a real function `u`, continuous on `[0,1]`, such that
`u x = 1 + λ ∫_x^1 u(y) u(y-x) dy` for every `x ∈ [0,1]`. -/
def HasSolution (lam : ℝ) : Prop :=
  ∃ u : ℝ → ℝ, ContinuousOn u (Set.Icc (0:ℝ) 1) ∧
    ∀ x ∈ Set.Icc (0:ℝ) 1, u x = 1 + lam * ∫ y in x..1, u y * u (y - x)

noncomputable abbrev answer : ℝ := 1 / 2

/-- `answer` is the least `L` such that no solution exists for any `λ > L`. -/
theorem statement :
    IsLeast {L : ℝ | ∀ lam : ℝ, L < lam → ¬ HasSolution lam} answer := by
  sorry

-- @@nonvac

/-- The solution predicate is satisfiable: `λ = 0`, `u ≡ 1`. -/
theorem nonvacuity : ∃ lam : ℝ, HasSolution lam :=
  ⟨0, fun _ => 1, continuousOn_const, fun x _ => by simp⟩

end PA
