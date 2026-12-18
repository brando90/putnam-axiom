import Mathlib
open BigOperators

namespace PA

-- @@core
abbrev BinaryMatrix (n : ℕ) :=
  Matrix (Fin (2 * n)) (Fin (2 * n)) (Fin 2)

noncomputable def realMatrix {n : ℕ} (A : BinaryMatrix n) :
    Matrix (Fin (2 * n)) (Fin (2 * n)) ℝ :=
  fun i j => ((A i j).val : ℝ)

noncomputable def expectedDet (n : ℕ) : ℝ :=
  (∑ A : BinaryMatrix n,
    Matrix.det (realMatrix A - (realMatrix A).transpose)) /
      (2 : ℝ) ^ ((2 * n) ^ 2)

noncomputable abbrev answer (n : ℕ) : ℝ :=
  ((2 * n).factorial : ℝ) / ((4 : ℝ) ^ n * (n.factorial : ℝ))

theorem statement (n : ℕ) : expectedDet n = answer n := by
  sorry

-- @@nonvac
example : True := trivial

end PA
