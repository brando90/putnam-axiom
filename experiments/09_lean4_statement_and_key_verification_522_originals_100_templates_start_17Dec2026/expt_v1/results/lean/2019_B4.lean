import Mathlib

open Real

namespace PA

-- @@core
/-- The stored reference key: `2 ln 2 - 1/2`. -/
noncomputable abbrev answer : ℝ := 2 * Real.log 2 - 1 / 2

/-- Partial derivative in `x` of a curried function of two variables. -/
noncomputable def px (f : ℝ → ℝ → ℝ) (x y : ℝ) : ℝ := deriv (fun t => f t y) x
/-- Partial derivative in `y`. -/
noncomputable def py (f : ℝ → ℝ → ℝ) (x y : ℝ) : ℝ := deriv (fun t => f x t) y
/-- Second partial derivative in `x`. -/
noncomputable def pxx (f : ℝ → ℝ → ℝ) (x y : ℝ) : ℝ := deriv (fun t => px f t y) x
/-- Second partial derivative in `y`. -/
noncomputable def pyy (f : ℝ → ℝ → ℝ) (x y : ℝ) : ℝ := deriv (fun t => py f x t) y

/-- Membership in the class `𝓕`: twice continuously differentiable on `x ≥ 1, y ≥ 1`,
satisfying both PDEs (stated on the interior; by continuity of the derivatives this is
equivalent to the one-sided equations on the boundary). -/
def InF (f : ℝ → ℝ → ℝ) : Prop :=
  ContDiffOn ℝ 2 (fun p : ℝ × ℝ => f p.1 p.2) (Set.Ici (1:ℝ) ×ˢ Set.Ici (1:ℝ)) ∧
  (∀ x y : ℝ, 1 < x → 1 < y →
    x * px f x y + y * py f x y = x * y * Real.log (x * y)) ∧
  (∀ x y : ℝ, 1 < x → 1 < y →
    x ^ 2 * pxx f x y + y ^ 2 * pyy f x y = x * y)

/-- For every `f ∈ 𝓕`, the minimum over `s ≥ 1` of the mixed second difference exists
and equals `answer` (in particular it is independent of `f`). -/
theorem statement (f : ℝ → ℝ → ℝ) (hf : InF f) :
    IsLeast {v : ℝ | ∃ s : ℝ, 1 ≤ s ∧
      v = f (s + 1) (s + 1) - f (s + 1) s - f s (s + 1) + f s s} answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ f : ℝ → ℝ → ℝ, InF f := by
  refine ⟨fun x y => (x * y * (Real.log x + Real.log y) - x * y) / 2, ?_, ?_, ?_⟩
  · have h1 : ∀ p ∈ Set.Ici (1:ℝ) ×ˢ Set.Ici (1:ℝ), p.1 ≠ 0 := by
      intro p hp; have := hp.1; simp only [Set.mem_Ici] at this; linarith
    have h2 : ∀ p ∈ Set.Ici (1:ℝ) ×ˢ Set.Ici (1:ℝ), p.2 ≠ 0 := by
      intro p hp; have := hp.2; simp only [Set.mem_Ici] at this; linarith
    have hl1 : ContDiffOn ℝ 2 (fun p : ℝ × ℝ => Real.log p.1) (Set.Ici (1:ℝ) ×ˢ Set.Ici (1:ℝ)) :=
      ContDiffOn.log contDiffOn_fst h1
    have hl2 : ContDiffOn ℝ 2 (fun p : ℝ × ℝ => Real.log p.2) (Set.Ici (1:ℝ) ×ˢ Set.Ici (1:ℝ)) :=
      ContDiffOn.log contDiffOn_snd h2
    exact ((((contDiffOn_fst.mul contDiffOn_snd).mul (hl1.add hl2)).sub
      (contDiffOn_fst.mul contDiffOn_snd)).div_const 2)
  · have hx : ∀ x y : ℝ, 0 < x → 0 < y →
        px (fun x y => (x * y * (Real.log x + Real.log y) - x * y) / 2) x y
          = y * (Real.log x + Real.log y) / 2 := by
      intro x y hx0 hy0
      unfold px
      have : HasDerivAt (fun t => (t * y * (Real.log t + Real.log y) - t * y) / 2)
          (((1 * y) * (Real.log x + Real.log y) + x * y * (x⁻¹ + 0) - 1 * y) / 2) x := by
        have := ((((hasDerivAt_id x).mul_const y).mul
          ((Real.hasDerivAt_log hx0.ne').add (hasDerivAt_const x (Real.log y)))).sub
          ((hasDerivAt_id x).mul_const y)).div_const 2
        simpa using this
      rw [this.deriv]; field_simp
    have hy : ∀ x y : ℝ, 0 < x → 0 < y →
        py (fun x y => (x * y * (Real.log x + Real.log y) - x * y) / 2) x y
          = x * (Real.log x + Real.log y) / 2 := by
      intro x y hx0 hy0
      unfold py
      have : HasDerivAt (fun t => (x * t * (Real.log x + Real.log t) - x * t) / 2)
          (((x * 1) * (Real.log x + Real.log y) + x * y * (0 + y⁻¹) - x * 1) / 2) y := by
        have := ((((hasDerivAt_id y).const_mul x).mul
          ((hasDerivAt_const y (Real.log x)).add (Real.hasDerivAt_log hy0.ne'))).sub
          ((hasDerivAt_id y).const_mul x)).div_const 2
        simpa using this
      rw [this.deriv]; field_simp
    intro x y hx1 hy1
    rw [hx x y (by linarith) (by linarith), hy x y (by linarith) (by linarith),
      Real.log_mul (by positivity) (by positivity)]
    ring
  · have hx : ∀ x y : ℝ, 0 < x → 0 < y →
        px (fun x y => (x * y * (Real.log x + Real.log y) - x * y) / 2) x y
          = y * (Real.log x + Real.log y) / 2 := by
      intro x y hx0 hy0
      unfold px
      have : HasDerivAt (fun t => (t * y * (Real.log t + Real.log y) - t * y) / 2)
          (((1 * y) * (Real.log x + Real.log y) + x * y * (x⁻¹ + 0) - 1 * y) / 2) x := by
        have := ((((hasDerivAt_id x).mul_const y).mul
          ((Real.hasDerivAt_log hx0.ne').add (hasDerivAt_const x (Real.log y)))).sub
          ((hasDerivAt_id x).mul_const y)).div_const 2
        simpa using this
      rw [this.deriv]; field_simp
    have hy : ∀ x y : ℝ, 0 < x → 0 < y →
        py (fun x y => (x * y * (Real.log x + Real.log y) - x * y) / 2) x y
          = x * (Real.log x + Real.log y) / 2 := by
      intro x y hx0 hy0
      unfold py
      have : HasDerivAt (fun t => (x * t * (Real.log x + Real.log t) - x * t) / 2)
          (((x * 1) * (Real.log x + Real.log y) + x * y * (0 + y⁻¹) - x * 1) / 2) y := by
        have := ((((hasDerivAt_id y).const_mul x).mul
          ((hasDerivAt_const y (Real.log x)).add (Real.hasDerivAt_log hy0.ne'))).sub
          ((hasDerivAt_id y).const_mul x)).div_const 2
        simpa using this
      rw [this.deriv]; field_simp
    intro x y hx1 hy1
    have hx0 : (0:ℝ) < x := by linarith
    have hy0 : (0:ℝ) < y := by linarith
    have exx : pxx (fun x y => (x * y * (Real.log x + Real.log y) - x * y) / 2) x y
        = y / (2 * x) := by
      unfold pxx
      have hev : (fun t => px (fun x y => (x * y * (Real.log x + Real.log y) - x * y) / 2) t y)
          =ᶠ[nhds x] (fun t => y * (Real.log t + Real.log y) / 2) := by
        filter_upwards [lt_mem_nhds hx0] with t ht
        exact hx t y ht hy0
      rw [hev.deriv_eq]
      have : HasDerivAt (fun t => y * (Real.log t + Real.log y) / 2) (y * (x⁻¹ + 0) / 2) x :=
        (((Real.hasDerivAt_log hx0.ne').add (hasDerivAt_const x (Real.log y))).const_mul y).div_const 2
      rw [this.deriv]; field_simp; left; ring
    have eyy : pyy (fun x y => (x * y * (Real.log x + Real.log y) - x * y) / 2) x y
        = x / (2 * y) := by
      unfold pyy
      have hev : (fun t => py (fun x y => (x * y * (Real.log x + Real.log y) - x * y) / 2) x t)
          =ᶠ[nhds y] (fun t => x * (Real.log x + Real.log t) / 2) := by
        filter_upwards [lt_mem_nhds hy0] with t ht
        exact hy x t hx0 ht
      rw [hev.deriv_eq]
      have : HasDerivAt (fun t => x * (Real.log x + Real.log t) / 2) (x * (0 + y⁻¹) / 2) y :=
        (((hasDerivAt_const y (Real.log x)).add (Real.hasDerivAt_log hy0.ne')).const_mul x).div_const 2
      rw [this.deriv]; field_simp; left; ring
    rw [exx, eyy]; field_simp; ring
end PA
