import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := Real.pi / 2

def admissible (r : ℝ) : Prop :=
  0 < r ∧ ∃ f g : ℝ → ℝ,
    Differentiable ℝ f ∧ Differentiable ℝ g ∧
    0 < f 0 ∧ g 0 = 0 ∧
    (∀ x : ℝ, |deriv f x| ≤ |g x|) ∧
    (∀ x : ℝ, |deriv g x| ≤ |f x|) ∧
    f r = 0

theorem statement : IsLeast {r : ℝ | admissible r} answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ r : ℝ, admissible r := by
  refine ⟨Real.pi / 2, div_pos Real.pi_pos (by norm_num),
    Real.cos, Real.sin, Real.differentiable_cos, Real.differentiable_sin,
    ?_, ?_, ?_, ?_, ?_⟩
  · norm_num
  · simp
  · intro x
    simp [Real.deriv_cos]
  · intro x
    simp [Real.deriv_sin]
  · exact Real.cos_pi_div_two

end PA
