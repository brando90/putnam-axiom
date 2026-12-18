import Mathlib

open MvPolynomial

namespace PA

-- @@core
noncomputable def evalReal (P : MvPolynomial (Fin 3) ℝ) (x y z : ℝ) : ℝ :=
  MvPolynomial.eval ![x, y, z] P

noncomputable def evalComplex (P : MvPolynomial (Fin 3) ℝ) (A B C : ℂ) : ℂ :=
  MvPolynomial.eval₂ (algebraMap ℝ ℂ) ![A, B, C] P

def Admissible (P : MvPolynomial (Fin 3) ℝ) (F : ℝ → ℝ → ℝ)
    (A B C : ℂ) : Prop :=
  (∀ x y z u : ℝ, evalReal P (u * x) (u * y) (u * z) =
    u ^ 2 * F (y - x) (z - x)) ∧
  evalReal P 1 0 0 = 4 ∧
  evalReal P 0 1 0 = 5 ∧
  evalReal P 0 0 1 = 6 ∧
  evalComplex P A B C = 0 ∧
  ‖B - A‖ = 10

noncomputable abbrev answer : ℝ := (5 / 3 : ℝ) * Real.sqrt 30

theorem statement (P : MvPolynomial (Fin 3) ℝ) (F : ℝ → ℝ → ℝ)
    (A B C : ℂ) (h : Admissible P F A B C) :
    ‖C - A‖ = answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (P : MvPolynomial (Fin 3) ℝ) (F : ℝ → ℝ → ℝ)
    (A B C : ℂ), Admissible P F A B C := by
  let P : MvPolynomial (Fin 3) ℝ :=
    5 * (X 1 - X 0) ^ 2 - 7 * (X 1 - X 0) * (X 2 - X 0) +
      6 * (X 2 - X 0) ^ 2
  refine ⟨P, (fun s t => 5 * s ^ 2 - 7 * s * t + 6 * t ^ 2),
    0, 10, ⟨35 / 6, (5 / 6) * Real.sqrt 71⟩, ?_⟩
  unfold Admissible
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro x y z u
    simp [evalReal, P, Matrix.cons_val_two]
    ring
  · norm_num [evalReal, P, Matrix.cons_val_two]
  · norm_num [evalReal, P, Matrix.cons_val_two]
  · norm_num [evalReal, P, Matrix.cons_val_two]
  · norm_num [evalComplex, P, Matrix.cons_val_two]
    apply Complex.ext
    · norm_num [pow_two, Complex.mul_re]
      nlinarith [Real.sq_sqrt (show (0 : ℝ) ≤ 71 by norm_num)]
    · norm_num [Complex.mul_im, pow_two]
      ring
  · norm_num

end PA
