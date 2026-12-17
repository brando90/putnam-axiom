import Mathlib

open Real

namespace PA

-- @@core
/-- Domain: the semi-axes of the ellipsoid are positive reals. All generator
parameters are letter names only (rename-only), so they are not Lean parameters;
`a b c` here are the real semi-axes of the ellipsoid. -/
def Dom (a b c : ℝ) : Prop := 0 < a ∧ 0 < b ∧ 0 < c

/-- The key `\frac{1}{2}\sqrt{3}abc`. -/
noncomputable abbrev answer (a b c : ℝ) : ℝ := 1 / 2 * Real.sqrt 3 * a * b * c

/-- The ellipsoid `x²/a² + y²/b² + z²/c² = 1` in ℝ³. -/
def ellipsoid (a b c : ℝ) : Set (Fin 3 → ℝ) :=
  {p | p 0 ^ 2 / a ^ 2 + p 1 ^ 2 / b ^ 2 + p 2 ^ 2 / c ^ 2 = 1}

/-- `tangentFn a b c q p = ∇F(q) · (p - q)` for `F = x²/a² + y²/b² + z²/c²`;
the tangent plane to the ellipsoid at `q` is `{p | tangentFn a b c q p = 0}`. -/
noncomputable def tangentFn (a b c : ℝ) (q p : Fin 3 → ℝ) : ℝ :=
  2 * q 0 / a ^ 2 * (p 0 - q 0) + 2 * q 1 / b ^ 2 * (p 1 - q 1)
    + 2 * q 2 / c ^ 2 * (p 2 - q 2)

/-- The closed chamber of the arrangement {x=0, y=0, z=0, tangent plane at q}
on the side of the origin and in the (closed) octant of `q`. When it is bounded
it is the unique bounded chamber of these four planes. -/
def region (a b c : ℝ) (q : Fin 3 → ℝ) : Set (Fin 3 → ℝ) :=
  {p | (∀ i, 0 ≤ p i * q i) ∧ tangentFn a b c q p ≤ 0}

/-- The smallest volume of a bounded region enclosed by the coordinate planes and
a tangent plane to the ellipsoid is `answer a b c`. -/
theorem statement (a b c : ℝ) (h : Dom a b c) :
    IsLeast
      {V : ℝ | ∃ q ∈ ellipsoid a b c, Bornology.IsBounded (region a b c q) ∧
        V = (MeasureTheory.volume (region a b c q)).toReal}
      (answer a b c) := by sorry

-- @@nonvac
theorem nonvacuity : ∃ a b c : ℝ, Dom a b c ∧
    ∃ q ∈ ellipsoid a b c, Bornology.IsBounded (region a b c q) := by
  refine ⟨1, 1, 1, by unfold Dom; norm_num, fun _ => 1 / Real.sqrt 3, ?_, ?_⟩
  · simp only [ellipsoid, Set.mem_setOf_eq]
    have h3 : Real.sqrt 3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
    rw [div_pow, h3]; norm_num
  · have hs : 0 < Real.sqrt 3 := by positivity
    rw [Metric.isBounded_iff_subset_closedBall 0]
    refine ⟨3, fun p hp => ?_⟩
    simp only [region, tangentFn, Set.mem_setOf_eq] at hp
    obtain ⟨h1, h2⟩ := hp
    have hq : (0:ℝ) < 1 / Real.sqrt 3 := by positivity
    have e : ∀ i, 0 ≤ p i := fun i => by
      have := h1 i
      exact nonneg_of_mul_nonneg_left this hq
    have hsum : p 0 + p 1 + p 2 ≤ 3 * (1 / Real.sqrt 3) := by
      have : 2 * (1 / Real.sqrt 3) / 1 ^ 2 * ((p 0 - 1 / Real.sqrt 3) + (p 1 - 1 / Real.sqrt 3) + (p 2 - 1 / Real.sqrt 3)) ≤ 0 := by linarith
      have hpos : 0 < 2 * (1 / Real.sqrt 3) / 1 ^ 2 := by positivity
      by_contra hc
      push_neg at hc
      nlinarith
    have hb : 3 * (1 / Real.sqrt 3) ≤ 3 := by
      have : 1 ≤ Real.sqrt 3 := by rw [Real.le_sqrt] <;> norm_num
      rw [mul_one_div]; rw [div_le_iff₀ hs]; nlinarith
    rw [Metric.mem_closedBall, dist_zero_right, pi_norm_le_iff_of_nonneg (by norm_num)]
    intro i
    rw [Real.norm_eq_abs, abs_of_nonneg (e i)]
    fin_cases i <;> simp <;> linarith [e 0, e 1, e 2]

end PA
