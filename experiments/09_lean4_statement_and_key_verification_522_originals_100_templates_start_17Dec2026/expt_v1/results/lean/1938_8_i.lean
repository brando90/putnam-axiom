import Mathlib
open Matrix
namespace PA
-- @@core
/-- The matrix of cofactors: entry (i,k) is A_{ik} = (-1)^(i+k) times the minor of a
    obtained by deleting row i and column k. -/
noncomputable def cofactorMatrix (a : Matrix (Fin 4) (Fin 4) ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  Matrix.of fun i k => (-1 : ℝ) ^ (i.val + k.val) * (a.submatrix i.succAbove k.succAbove).det

noncomputable abbrev answer : ℝ → ℝ := fun d => d ^ 3

theorem statement (a : Matrix (Fin 4) (Fin 4) ℝ) :
    (cofactorMatrix a).det = answer a.det := by
  sorry
-- @@nonvac
example : True := trivial
end PA
