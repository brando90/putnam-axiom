import Mathlib

open Set Filter

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 29

def admissible (n : ℕ) (t : Fin (n + 1) → ℝ) (f : ℝ → ℝ) : Prop :=
  StrictMono t ∧
  (∀ k : Fin n, t k.castSucc + 1 ≤ t k.succ) ∧
  ContinuousOn f (Ici (t 0)) ∧
  f (t 0) = 1 / 2 ∧
  (∀ x : ℝ, t 0 < x → (∀ k : Fin (n + 1), x ≠ t k) →
    DifferentiableAt ℝ f x ∧ DifferentiableAt ℝ (deriv f) x) ∧
  (∀ k : Fin (n + 1),
    Tendsto (deriv f) (nhdsWithin (t k) (Ioi (t k))) (nhds 0)) ∧
  (∀ k : Fin n, ∀ x ∈ Ioo (t k.castSucc) (t k.succ),
    deriv (deriv f) x = (k.val : ℝ) + 1) ∧
  (∀ x : ℝ, t (Fin.last n) < x → deriv (deriv f) x = (n : ℝ) + 1)

def feasible (T : ℝ) : Prop :=
  0 ≤ T ∧ ∃ (n : ℕ) (t : Fin (n + 1) → ℝ) (f : ℝ → ℝ),
    admissible n t f ∧ f (t 0 + T) = 2023

theorem statement : IsLeast {T : ℝ | feasible T} answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ T : ℝ, feasible T := by
  let f : ℝ → ℝ := fun x => (x ^ 2 + 1) / 2
  have hd : ∀ x : ℝ, HasDerivAt f x x := by
    intro x
    convert (((hasDerivAt_id x).pow 2).add_const 1).div_const 2 using 1
    simp
  have hderiv : deriv f = fun x : ℝ => x := funext (fun x => (hd x).deriv)
  have ha : admissible 0 (fun _ => 0) f := by
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · intro i j hij
      have heq : i = j := by ext; omega
      exact False.elim ((ne_of_lt hij) heq)
    · intro k
      exact Fin.elim0 k
    · exact (show Continuous f from by fun_prop).continuousOn
    · norm_num [f]
    · intro x hx hne
      exact ⟨(hd x).differentiableAt, hderiv ▸ differentiableAt_id⟩
    · intro k
      rw [hderiv]
      exact continuousAt_id.tendsto.mono_left nhdsWithin_le_nhds
    · intro k
      exact Fin.elim0 k
    · intro x hx
      simp [hderiv]
  refine ⟨Real.sqrt 4045, Real.sqrt_nonneg _, 0, (fun _ => 0), f, ha, ?_⟩
  norm_num [f, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 4045)]

end PA
