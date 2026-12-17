import Mathlib
open Real

namespace PA

-- @@core
/-- All template parameters (point labels `A`, `B`, length letter `a`) are rename-only. -/
def Dom : Prop := True

/-- Key: `√(a/g) · log(1 + √2)`, `a` = rod length, `g` = gravitational acceleration. -/
noncomputable abbrev answer (a g : ℝ) : ℝ := Real.sqrt (a / g) * Real.log (1 + Real.sqrt 2)

/-- `θ t` = angle of the rod from the upward vertical, `ω = θ'`.
Newton: `a θ'' = g sin θ`. "Balanced at the top, then slightly disturbed" is the idealized
zero-energy (separatrix) motion: `a θ'^2 = 2 g (1 - cos θ)` at all times.
Horizontal position: `θ = π/2`; lowest position: `θ = π`. The time taken is `|t₂ - t₁|`. -/
theorem statement (h : Dom) (a g : ℝ) (ha : 0 < a) (hg : 0 < g)
    (θ ω : ℝ → ℝ)
    (hθ : ∀ t, HasDerivAt θ (ω t) t)
    (hω : ∀ t, HasDerivAt ω (g / a * Real.sin (θ t)) t)
    (hE : ∀ t, a * (ω t) ^ 2 = 2 * g * (1 - Real.cos (θ t)))
    (t₁ t₂ : ℝ) (h₁ : θ t₁ = π / 2) (h₂ : θ t₂ = π) :
    |t₂ - t₁| = answer a g := by sorry

-- @@nonvac
lemma sin_two_arctan (u : ℝ) : Real.sin (2 * Real.arctan u) = 2 * u / (1 + u ^ 2) := by
  have hs : 0 < Real.sqrt (1 + u ^ 2) := Real.sqrt_pos.mpr (by positivity)
  have hsq : Real.sqrt (1 + u ^ 2) ^ 2 = 1 + u ^ 2 := Real.sq_sqrt (by positivity)
  rw [Real.sin_two_mul, Real.sin_arctan, Real.cos_arctan]
  field_simp

lemma cos_two_arctan (u : ℝ) : Real.cos (2 * Real.arctan u) = (1 - u ^ 2) / (1 + u ^ 2) := by
  have hs : 0 < Real.sqrt (1 + u ^ 2) := Real.sqrt_pos.mpr (by positivity)
  have hsq : Real.sqrt (1 + u ^ 2) ^ 2 = 1 + u ^ 2 := Real.sq_sqrt (by positivity)
  rw [Real.cos_two_mul, Real.cos_arctan]
  field_simp
  ring

theorem nonvacuity : ∃ (_ : Dom) (a g : ℝ) (_ : 0 < a) (_ : 0 < g) (θ ω : ℝ → ℝ)
    (_ : ∀ t, HasDerivAt θ (ω t) t)
    (_ : ∀ t, HasDerivAt ω (g / a * Real.sin (θ t)) t)
    (_ : ∀ t, a * (ω t) ^ 2 = 2 * g * (1 - Real.cos (θ t)))
    (t₁ t₂ : ℝ), θ t₁ = π / 2 ∧ θ t₂ = π := by
  have hsin : ∀ t, Real.sin (2 * (2 * Real.arctan (Real.exp t)))
      = 4 * Real.exp t * (1 - Real.exp t ^ 2) / (1 + Real.exp t ^ 2) ^ 2 := by
    intro t
    have hp : (0:ℝ) < 1 + Real.exp t ^ 2 := by positivity
    rw [Real.sin_two_mul, sin_two_arctan, cos_two_arctan]
    field_simp; ring
  have hcos : ∀ t, Real.cos (2 * (2 * Real.arctan (Real.exp t)))
      = 1 - 2 * (2 * Real.exp t / (1 + Real.exp t ^ 2)) ^ 2 := by
    intro t
    rw [Real.cos_two_mul, cos_two_arctan]
    have hp : (0:ℝ) < 1 + Real.exp t ^ 2 := by positivity
    field_simp; ring
  refine ⟨trivial, 1, 1, one_pos, one_pos,
    fun t => 2 * (2 * Real.arctan (Real.exp t)),
    fun t => 4 * Real.exp t / (1 + Real.exp t ^ 2), ?_, ?_, ?_,
    Real.log (Real.tan (π / 8)), 0, ?_, ?_⟩
  · intro t
    have h1 := ((Real.hasDerivAt_exp t).arctan).const_mul 2 |>.const_mul 2
    convert h1 using 1
    have hp : (0:ℝ) < 1 + Real.exp t ^ 2 := by positivity
    field_simp; ring
  · intro t
    have hp : (0:ℝ) < 1 + Real.exp t ^ 2 := by positivity
    have h1 : HasDerivAt (fun t => 4 * Real.exp t / (1 + Real.exp t ^ 2))
        ((4 * Real.exp t * (1 + Real.exp t ^ 2) - 4 * Real.exp t * (2 * Real.exp t * Real.exp t))
          / (1 + Real.exp t ^ 2) ^ 2) t := by
      have e := Real.hasDerivAt_exp t
      have n := e.const_mul 4
      have d := (e.pow 2).const_add 1
      have := n.div d hp.ne'
      convert this using 1
      simp
    convert h1 using 1
    rw [hsin]
    field_simp; ring
  · intro t
    rw [hcos]
    have hp : (0:ℝ) < 1 + Real.exp t ^ 2 := by positivity
    field_simp; ring
  · have hpos : 0 < Real.tan (π / 8) :=
      Real.tan_pos_of_pos_of_lt_pi_div_two (by positivity) (by linarith [Real.pi_pos])
    show 2 * (2 * Real.arctan (Real.exp (Real.log (Real.tan (π / 8))))) = π / 2
    rw [Real.exp_log hpos, Real.arctan_tan (by linarith [Real.pi_pos]) (by linarith [Real.pi_pos])]
    ring
  · show 2 * (2 * Real.arctan (Real.exp 0)) = π
    rw [Real.exp_zero, Real.arctan_one]; ring

end PA
