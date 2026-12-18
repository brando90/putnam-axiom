import Mathlib
open Real

namespace PA

-- @@core
/-- Reference key: `√(a/g) · log(1 + √2)`. -/
noncomputable abbrev answer (a g : ℝ) : ℝ := Real.sqrt (a / g) * Real.log (1 + Real.sqrt 2)

theorem statement (a g : ℝ) (ha : 0 < a) (hg : 0 < g) (θ ω : ℝ → ℝ)
    (hθ : ∀ t, HasDerivAt θ (ω t) t)
    (hω : ∀ t, HasDerivAt ω (g / a * Real.sin (θ t)) t)
    (hE : ∀ t, a * ω t ^ 2 = 2 * g * (1 - Real.cos (θ t)))
    (t₁ t₂ : ℝ) (h12 : t₁ < t₂) (h1 : θ t₁ = π / 2) (h2 : θ t₂ = π) :
    t₂ - t₁ = answer a g := by sorry

-- @@nonvac
lemma sin_two_arctan (x : ℝ) : Real.sin (2 * Real.arctan x) = 2 * x / (1 + x ^ 2) := by
  have hs : 0 < Real.sqrt (1 + x ^ 2) := Real.sqrt_pos.mpr (by positivity)
  have hs2 : Real.sqrt (1 + x ^ 2) ^ 2 = 1 + x ^ 2 := Real.sq_sqrt (by positivity)
  rw [Real.sin_two_mul, Real.sin_arctan, Real.cos_arctan]
  field_simp

lemma cos_two_arctan (x : ℝ) : Real.cos (2 * Real.arctan x) = (1 - x ^ 2) / (1 + x ^ 2) := by
  have hs : 0 < Real.sqrt (1 + x ^ 2) := Real.sqrt_pos.mpr (by positivity)
  have hs2 : Real.sqrt (1 + x ^ 2) ^ 2 = 1 + x ^ 2 := Real.sq_sqrt (by positivity)
  rw [Real.cos_two_mul, Real.cos_arctan]
  field_simp
  ring

lemma sin_four_arctan (x : ℝ) :
    Real.sin (4 * Real.arctan x) = 4 * x * (1 - x ^ 2) / (1 + x ^ 2) ^ 2 := by
  have h : 4 * Real.arctan x = 2 * (2 * Real.arctan x) := by ring
  rw [h, Real.sin_two_mul, sin_two_arctan, cos_two_arctan]
  field_simp; ring

lemma cos_four_arctan (x : ℝ) :
    Real.cos (4 * Real.arctan x) = 1 - 2 * (2 * x / (1 + x ^ 2)) ^ 2 := by
  have h : 4 * Real.arctan x = 2 * (2 * Real.arctan x) := by ring
  rw [h, Real.cos_two_mul', sin_two_arctan, cos_two_arctan]
  have : (1 + x ^ 2) ≠ 0 := by positivity
  field_simp; ring

theorem nonvacuity : ∃ (a g : ℝ) (_ : 0 < a) (_ : 0 < g) (θ ω : ℝ → ℝ)
    (_ : ∀ t, HasDerivAt θ (ω t) t)
    (_ : ∀ t, HasDerivAt ω (g / a * Real.sin (θ t)) t)
    (_ : ∀ t, a * ω t ^ 2 = 2 * g * (1 - Real.cos (θ t)))
    (t₁ t₂ : ℝ) (_ : t₁ < t₂) (_ : θ t₁ = π / 2), θ t₂ = π := by
  set c : ℝ := Real.tan (π / 8) with hc
  have hc0 : 0 < c := Real.tan_pos_of_pos_of_lt_pi_div_two (by positivity) (by linarith [Real.pi_pos])
  have hc1 : c < 1 := by
    rw [hc, ← Real.tan_pi_div_four]
    exact Real.tan_lt_tan_of_lt_of_lt_pi_div_two (by linarith [Real.pi_pos])
      (by linarith [Real.pi_pos]) (by linarith [Real.pi_pos])
  refine ⟨1, 1, one_pos, one_pos, fun t => 4 * Real.arctan (c * Real.exp t),
    fun t => 4 * (c * Real.exp t) / (1 + (c * Real.exp t) ^ 2), ?_, ?_, ?_,
    0, -Real.log c, ?_, ?_, ?_⟩
  · intro t
    have h1 : HasDerivAt (fun t => c * Real.exp t) (c * Real.exp t) t := by
      simpa using (Real.hasDerivAt_exp t).const_mul c
    have h2 := (h1.arctan).const_mul 4
    convert h2 using 1
    ring
  · intro t
    have h1 : HasDerivAt (fun t => c * Real.exp t) (c * Real.exp t) t := by
      simpa using (Real.hasDerivAt_exp t).const_mul c
    have hden : (1 + (c * Real.exp t) ^ 2) ≠ 0 := by positivity
    have h2 := ((h1.const_mul 4).div ((h1.pow 2).const_add 1) hden)
    convert h2 using 1
    · rw [sin_four_arctan]
      field_simp
      ring
  · intro t
    rw [cos_four_arctan]
    have hden : (1 + (c * Real.exp t) ^ 2) ≠ 0 := by positivity
    field_simp; ring
  · have : Real.log c < 0 := Real.log_neg hc0 hc1
    linarith
  · simp only [Real.exp_zero, mul_one]
    rw [hc, Real.arctan_tan (by linarith [Real.pi_pos]) (by linarith [Real.pi_pos])]
    ring
  · simp only
    rw [Real.exp_neg, Real.exp_log hc0, mul_inv_cancel₀ hc0.ne', Real.arctan_one]
    ring

end PA
