import Mathlib

open Matrix

namespace PA

-- @@core

/-- The cofactor of entry `(i, j)`: `(-1)^(i+j)` times the determinant of the
`2 × 2` matrix obtained by striking out row `i` and column `j`. -/
noncomputable def cofactor (M : Matrix (Fin 3) (Fin 3) ℝ) (i j : Fin 3) : ℝ :=
  (-1 : ℝ) ^ (i.val + j.val) * (M.submatrix i.succAbove j.succAbove).det

/-- The problem's hypotheses on a real `3 × 3` matrix. -/
def Cond (M : Matrix (Fin 3) (Fin 3) ℝ) : Prop :=
  M.det = 0 ∧ ∀ i j : Fin 3, cofactor M i j = M i j ^ 2

noncomputable abbrev answer : ℝ := 0

/-- Every such matrix has largest entry equal to `answer`. -/
theorem statement :
    ∀ M : Matrix (Fin 3) (Fin 3) ℝ, Cond M →
      IsGreatest (Set.range fun p : Fin 3 × Fin 3 => M p.1 p.2) answer := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ M : Matrix (Fin 3) (Fin 3) ℝ, Cond M := by
  refine ⟨0, ?_, ?_⟩
  · simp
  · intro i j
    simp [cofactor]

end PA
