import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ → ℝ := fun x => Real.exp (3 * x) + 21

noncomputable def differentialOperator (f : ℝ → ℝ) (x : ℝ) : ℝ :=
  (3 * x ^ 2 + x - 1) * deriv (deriv f) x -
    (9 * x ^ 2 + 9 * x - 2) * deriv f x + (18 * x + 3) * f x

def Admissible (f : ℝ → ℝ) : Prop :=
  Differentiable ℝ f ∧ Differentiable ℝ (deriv f) ∧
  (∀ x : ℝ, differentialOperator f x = 6 * (6 * x + 1)) ∧
  f 0 = 1 ∧ (f (-1) - 2) * (f 1 - 6) = 1

theorem statement (f : ℝ → ℝ) (hf : Admissible f) :
    ∃ (r : ℝ) (a b c : ℤ), r ≠ 0 ∧
      (∀ x : ℝ, differentialOperator (fun t => Real.exp (r * t)) x = 0) ∧
      (f (-2) - (a : ℝ)) * (f 2 - (b : ℝ)) = (c : ℝ) ∧
      (∀ x : ℝ, answer x = Real.exp (r * x) + (a : ℝ) + (b : ℝ) + (c : ℝ)) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ f : ℝ → ℝ, Admissible f := by
  let f : ℝ → ℝ := fun x => 2 - Real.exp (3 * x) + 2 * (x ^ 2 + x)
  let d : ℝ → ℝ := fun x => -(3 * Real.exp (3 * x)) + 2 * (2 * x + 1)
  have hd (x : ℝ) : HasDerivAt f (d x) x := by
    dsimp [f, d]
    convert ((hasDerivAt_const x (2 : ℝ)).sub
      (((hasDerivAt_id x).const_mul 3).exp)).add
      ((((hasDerivAt_id x).pow 2).add (hasDerivAt_id x)).const_mul 2) using 1 <;>
      simp only [id_eq] <;> ring
  have hdd (x : ℝ) : HasDerivAt d (-(9 * Real.exp (3 * x)) + 4) x := by
    dsimp [d]
    convert (((((hasDerivAt_id x).const_mul 3).exp).const_mul 3).neg).add
      ((((hasDerivAt_id x).const_mul 2).add_const 1).const_mul 2) using 1 <;>
      simp only [id_eq] <;> ring
  have hderiv : deriv f = d := funext fun x => (hd x).deriv
  refine ⟨f, ?_, ?_, ?_, ?_, ?_⟩
  · exact fun x => (hd x).differentiableAt
  · rw [hderiv]
    exact fun x => (hdd x).differentiableAt
  · intro x
    unfold differentialOperator
    rw [hderiv, (hdd x).deriv]
    dsimp [f, d]
    ring
  · norm_num [f]
  · have he : Real.exp (-3) * Real.exp 3 = 1 := by
      rw [← Real.exp_add]
      norm_num
    norm_num [f]
    nlinarith [he]

end PA
