import Mathlib
open Set

namespace PA

-- @@core
/-- The reference key `15 x^3`, as a function on the positive reals. -/
noncomputable abbrev answer : ℝ → ℝ := fun x => 15 * x ^ 3

/-- The problem's hypotheses on `f : (0,∞) → (0,∞)`, modelled as `ℝ → ℝ`.
Only values on `(0,∞)` matter. -/
def Good (f : ℝ → ℝ) : Prop :=
  (∀ x : ℝ, 0 < x → 0 < f x) ∧
  DifferentiableOn ℝ f (Ioi 0) ∧
  (∃ a : ℝ, 0 < a ∧ ∀ x : ℝ, 0 < x → deriv f (a / x) = x / f x) ∧
  f 1 = 15 ∧ f 2 = 120

/-- `f` satisfies the hypotheses iff `f = 15 x^3` on `(0,∞)`. This gives both
existence and uniqueness. -/
theorem statement (f : ℝ → ℝ) : Good f ↔ EqOn f answer (Ioi 0) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ f : ℝ → ℝ, Good f := by
  refine ⟨fun x => 15 * x ^ 3, ?_, ?_, ?_, ?_, ?_⟩
  · intro x hx; positivity
  · exact (by fun_prop : Differentiable ℝ (fun x : ℝ => 15 * x ^ 3)).differentiableOn
  · refine ⟨Real.sqrt (1 / 675), by positivity, ?_⟩
    intro x hx
    have hd : deriv (fun x : ℝ => 15 * x ^ 3) = fun y => 15 * (3 * y ^ 2) := by
      funext y
      have h := ((hasDerivAt_pow 3 y).const_mul (15 : ℝ)).deriv
      convert h using 1
      norm_num
    rw [hd]
    have hs : Real.sqrt (1 / 675) ^ 2 = 1 / 675 := Real.sq_sqrt (by norm_num)
    show 15 * (3 * (Real.sqrt (1 / 675) / x) ^ 2) = x / (15 * x ^ 3)
    rw [div_pow, hs]
    field_simp
    ring
  · norm_num
  · norm_num

end PA
