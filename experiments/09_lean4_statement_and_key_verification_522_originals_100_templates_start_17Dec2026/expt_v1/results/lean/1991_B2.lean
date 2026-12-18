import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 1

theorem statement (f g : ℝ → ℝ)
    (hfnc : ¬ ∃ c : ℝ, ∀ x, f x = c) (hgnc : ¬ ∃ c : ℝ, ∀ x, g x = c)
    (hfd : Differentiable ℝ f) (hgd : Differentiable ℝ g)
    (hf : ∀ x y, f (x + y) = f x * f y - g x * g y)
    (hg : ∀ x y, g (x + y) = f x * g y + g x * f y)
    (h0 : deriv f 0 = 0) :
    ∀ x, (f x) ^ 2 + (g x) ^ 2 = answer := by sorry

-- @@nonvac
theorem nonvacuity : ∃ f g : ℝ → ℝ,
    (¬ ∃ c : ℝ, ∀ x, f x = c) ∧ (¬ ∃ c : ℝ, ∀ x, g x = c) ∧
    Differentiable ℝ f ∧ Differentiable ℝ g ∧
    (∀ x y, f (x + y) = f x * f y - g x * g y) ∧
    (∀ x y, g (x + y) = f x * g y + g x * f y) ∧
    deriv f 0 = 0 := by
  refine ⟨Real.cos, Real.sin, ?_, ?_, Real.differentiable_cos, Real.differentiable_sin, ?_, ?_, ?_⟩
  · rintro ⟨c, hc⟩
    have h1 := hc 0
    have h2 := hc Real.pi
    rw [Real.cos_zero] at h1
    rw [Real.cos_pi] at h2
    linarith
  · rintro ⟨c, hc⟩
    have h1 := hc 0
    have h2 := hc (Real.pi / 2)
    rw [Real.sin_zero] at h1
    rw [Real.sin_pi_div_two] at h2
    linarith
  · intro x y; exact Real.cos_add x y
  · intro x y; rw [Real.sin_add]; ring
  · rw [Real.deriv_cos, Real.sin_zero, neg_zero]

end PA
