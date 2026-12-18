import Mathlib

open Set

namespace PA

-- @@core
noncomputable abbrev answer (c g t : ℝ) : ℝ :=
  -g * t / c + g / c ^ 2 * Real.sin (c * t) - g / c ^ 2 +
    g / c ^ 2 * Real.cos (c * t)

def Motion (c g : ℝ) (x y vx vy : ℝ → ℝ) : Prop :=
  x 0 = 0 ∧ y 0 = 0 ∧ vx 0 = 0 ∧ vy 0 = 0 ∧
  ∀ t : ℝ, 0 ≤ t →
    HasDerivWithinAt x (vx t) (Ici 0) t ∧
    HasDerivWithinAt y (vy t) (Ici 0) t ∧
    HasDerivWithinAt vx (c * vy t) (Ici 0) t ∧
    HasDerivWithinAt vy (-c * vx t - g) (Ici 0) t

theorem statement (c g : ℝ) (x y vx vy : ℝ → ℝ)
    (hc : 0 < c) (hg : 0 < g) (hm : Motion c g x y vx vy) :
    ∀ t : ℝ, 0 ≤ t →
      x t = -g * t / c + g / c ^ 2 * Real.sin (c * t) ∧
      y t = g / c ^ 2 * (Real.cos (c * t) - 1) ∧
      x t + y t = answer c g t := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (c g : ℝ) (x y vx vy : ℝ → ℝ),
    0 < c ∧ 0 < g ∧ Motion c g x y vx vy := by
  refine ⟨1, 1, (fun t => Real.sin t - t), (fun t => Real.cos t - 1),
    (fun t => Real.cos t - 1), (fun t => -Real.sin t), by norm_num,
    by norm_num, ?_⟩
  refine ⟨by simp, by simp, by simp, by simp, ?_⟩
  intro t ht
  refine ⟨?_, ?_, ?_, ?_⟩
  · exact ((Real.hasDerivAt_sin t).sub (hasDerivAt_id t)).hasDerivWithinAt
  · simpa using
      ((Real.hasDerivAt_cos t).sub_const 1).hasDerivWithinAt (s := Ici 0)
  · simpa using
      ((Real.hasDerivAt_cos t).sub_const 1).hasDerivWithinAt (s := Ici 0)
  · convert (Real.hasDerivAt_sin t).neg.hasDerivWithinAt
      (s := Ici 0) using 1
    ring

end PA
