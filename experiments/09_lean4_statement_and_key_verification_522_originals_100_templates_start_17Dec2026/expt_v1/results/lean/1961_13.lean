import Mathlib
open Set Real
namespace PA
-- @@core
/-- Stored key: the first positive zero of the Sturm comparison solution `u = cos (√3 x)`. -/
noncomputable abbrev answer : ℝ := Real.pi / (2 * Real.sqrt 3)

/-- `y` solves `y'' = -(1 + √x) y` on `[0, ∞)` with `y 0 = 1`, `y' 0 = 0`. -/
def IsSolY (y y' : ℝ → ℝ) : Prop :=
  y 0 = 1 ∧ y' 0 = 0 ∧
  ∀ x : ℝ, 0 ≤ x →
    HasDerivWithinAt y (y' x) (Ici 0) x ∧
    HasDerivWithinAt y' (-(1 + Real.sqrt x) * y x) (Ici 0) x

/-- `u` solves `u'' + 3u = 0` with `u 0 = 1`, `u' 0 = 0`. -/
def IsSolU (u u' : ℝ → ℝ) : Prop :=
  u 0 = 1 ∧ u' 0 = 0 ∧
  ∀ x : ℝ, HasDerivAt u (u' x) x ∧ HasDerivAt u' (-3 * u x) x

theorem statement :
    (∀ y y' : ℝ → ℝ, IsSolY y y' →
      (∃! ξ : ℝ, ξ ∈ Ioo 0 (Real.pi / 2) ∧ y ξ = 0) ∧
      (∀ ξ ∈ Ioo 0 (Real.pi / 2), y ξ = 0 → answer < ξ)) ∧
    (∀ u u' : ℝ → ℝ, IsSolU u u' →
      0 < answer ∧ u answer = 0 ∧ ∀ x ∈ Ico 0 answer, u x ≠ 0) := by
  sorry

-- @@nonvac
/-- Witness for the comparison-equation hypotheses: `u = cos (√3 x)`.
Existence of a solution `y` of `y'' = -(1+√x) y` on `[0,∞)` follows from Picard–Lindelöf
(continuous coefficient) but is not proved here. -/
theorem nonvacuity : ∃ u u' : ℝ → ℝ, IsSolU u u' := by
  refine ⟨fun x => Real.cos (Real.sqrt 3 * x), fun x => -(Real.sqrt 3 * Real.sin (Real.sqrt 3 * x)),
    by simp, by simp, fun x => ⟨?_, ?_⟩⟩
  · have h := ((hasDerivAt_id x).const_mul (Real.sqrt 3)).cos
    convert h using 1; simp; ring
  · have h := (((hasDerivAt_id x).const_mul (Real.sqrt 3)).sin.const_mul (Real.sqrt 3)).neg
    have h3 : Real.sqrt 3 * Real.sqrt 3 = 3 := Real.mul_self_sqrt (by norm_num)
    convert h using 1
    simp only [id, mul_one]
    linear_combination (Real.cos (Real.sqrt 3 * x)) * h3
end PA
