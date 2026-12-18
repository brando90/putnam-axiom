import Mathlib
open Real

namespace PA

-- @@core
/-- All template parameters (var_r, fnc_f, fnc_g) are rename-only letters. -/
def Dom : Prop := True

noncomputable abbrev answer : ℝ := Real.pi / 2

/-- The set of admissible `r`. -/
def Admissible (r : ℝ) : Prop :=
  0 < r ∧ ∃ f g : ℝ → ℝ, Differentiable ℝ f ∧ Differentiable ℝ g ∧
    f 0 > 0 ∧ g 0 = 0 ∧
    (∀ x, |deriv f x| ≤ |g x|) ∧ (∀ x, |deriv g x| ≤ |f x|) ∧ f r = 0

theorem statement (h : Dom) : IsLeast {r : ℝ | Admissible r} answer := by sorry

-- @@nonvac
theorem nonvacuity : Dom := trivial

/-- Sanity: the key value itself is admissible (witness cos, sin). -/
example : Admissible answer := by
  refine ⟨by positivity, Real.cos, Real.sin, Real.differentiable_cos,
    Real.differentiable_sin, by simp, by simp, ?_, ?_, by simp [answer]⟩
  · intro x; simp [Real.deriv_cos']
  · intro x; simp

end PA
