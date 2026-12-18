import Mathlib
open Real Set

namespace PA

-- @@core
/-- Angular speed of the disc: 4 rev/min = 2π·4/60 rad/s = 2π/15 rad/s. -/
noncomputable abbrev ω : ℝ := 2 * Real.pi * 4 / 60

noncomputable abbrev answer : ℝ × ℝ := (-3/2, 0)

/-- Fixed frame, inches and seconds, origin at disc centre, light far along the negative
x-axis, disc rotating counterclockwise. The insect's velocity relative to the disc is
1 in/s toward the light, i.e. (-1, 0); adding the disc's velocity ω × r = (-ω y, ω x) at
the insect's position gives the equation of motion. The insect starts at (3/2, 0). The
statement: there is a first positive time T at which the insect is again on the edge
(radius 3/2), and its position then is `answer`. -/
theorem statement (x y : ℝ → ℝ)
    (hx : ∀ t, HasDerivAt x (-1 - ω * y t) t)
    (hy : ∀ t, HasDerivAt y (ω * x t) t)
    (hx0 : x 0 = 3/2) (hy0 : y 0 = 0) :
    ∃ T : ℝ, 0 < T ∧ x T ^ 2 + y T ^ 2 = (3/2) ^ 2 ∧
      (∀ t ∈ Ioo 0 T, x t ^ 2 + y t ^ 2 < (3/2) ^ 2) ∧
      (x T, y T) = answer := by sorry

-- @@nonvac
theorem nonvacuity : ∃ x y : ℝ → ℝ,
    (∀ t, HasDerivAt x (-1 - ω * y t) t) ∧
    (∀ t, HasDerivAt y (ω * x t) t) ∧
    x 0 = 3/2 ∧ y 0 = 0 := by
  have hω : ω ≠ 0 := by
    have := Real.pi_pos
    unfold ω; positivity
  refine ⟨fun t => (3/2) * Real.cos (ω * t) - (1/ω) * Real.sin (ω * t),
    fun t => (3/2) * Real.sin (ω * t) + (1/ω) * Real.cos (ω * t) - 1/ω, ?_, ?_, ?_, ?_⟩
  · intro t
    have h1 : HasDerivAt (fun t => ω * t) ω t := by
      simpa using (hasDerivAt_id t).const_mul ω
    have hc := (Real.hasDerivAt_cos (ω * t)).comp t h1
    have hs := (Real.hasDerivAt_sin (ω * t)).comp t h1
    convert (hc.const_mul (3/2)).sub (hs.const_mul (1/ω)) using 1
    field_simp
    ring
  · intro t
    have h1 : HasDerivAt (fun t => ω * t) ω t := by
      simpa using (hasDerivAt_id t).const_mul ω
    have hc := (Real.hasDerivAt_cos (ω * t)).comp t h1
    have hs := (Real.hasDerivAt_sin (ω * t)).comp t h1
    convert ((hs.const_mul (3/2)).add (hc.const_mul (1/ω))).sub_const (1/ω) using 1
    field_simp
    ring
  · simp
  · simp

end PA
