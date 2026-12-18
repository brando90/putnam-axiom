import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer (x₀ y₀ : ℝ) : ℝ :=
  2 * Real.sqrt (x₀ ^ 2 + y₀ ^ 2)

def IsSolution (x y : ℝ → ℝ) : Prop :=
  ∃ u v : ℝ → ℝ,
    (∀ t : ℝ,
      HasDerivAt x (u t) t ∧ HasDerivAt y (v t) t ∧
      HasDerivAt u (-v t - 6 * x t) t ∧
      HasDerivAt v (u t - 6 * y t) t) ∧
    u 0 = 0 ∧ v 0 = 0

-- The rolling circle has radius r; the fixed circle has radius R and center c.
noncomputable def hypocycloid (c : ℝ × ℝ) (α R r θ : ℝ) : ℝ × ℝ :=
  (c.1 + (R - r) * Real.cos (α + θ) +
      r * Real.cos (α - (R - r) / r * θ),
   c.2 + (R - r) * Real.sin (α + θ) +
      r * Real.sin (α - (R - r) / r * θ))

def radii (x y : ℝ → ℝ) : Set (ℝ × ℝ) :=
  {p | 0 < p.2 ∧ p.2 < p.1 ∧
    ∃ (c : ℝ × ℝ) (α : ℝ),
      Set.range (fun t : ℝ => (x t, y t)) =
        Set.range (hypocycloid c α p.1 p.2)}

-- Include the zero solution as a degenerate point curve.
-- Otherwise characterize all possible fixed-radius/rolling-radius pairs.
theorem statement :
    ∀ x y : ℝ → ℝ, IsSolution x y →
      (∀ t : ℝ, x t = 0 ∧ y t = 0) ∨
      ∃ R r₁ r₂ : ℝ,
        0 < r₁ ∧ r₁ < r₂ ∧ r₂ < R ∧
        radii x y = {(R, r₁), (R, r₂)} ∧
        R + r₁ + r₂ = answer (x 0) (y 0) := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ x y : ℝ → ℝ, IsSolution x y ∧ x 0 ≠ 0 := by
  let x : ℝ → ℝ := fun t => 2 * Real.cos (3 * t) + 3 * Real.cos (2 * t)
  let y : ℝ → ℝ := fun t => 2 * Real.sin (3 * t) - 3 * Real.sin (2 * t)
  let u : ℝ → ℝ := fun t => -6 * Real.sin (3 * t) - 6 * Real.sin (2 * t)
  let v : ℝ → ℝ := fun t => 6 * Real.cos (3 * t) - 6 * Real.cos (2 * t)
  refine ⟨x, y, ⟨u, v, ?_, ?_, ?_⟩, ?_⟩
  · intro t
    have hc3 := ((hasDerivAt_id t).const_mul (3 : ℝ)).cos
    have hc2 := ((hasDerivAt_id t).const_mul (2 : ℝ)).cos
    have hs3 := ((hasDerivAt_id t).const_mul (3 : ℝ)).sin
    have hs2 := ((hasDerivAt_id t).const_mul (2 : ℝ)).sin
    refine ⟨?_, ?_, ?_, ?_⟩
    · convert (hc3.const_mul 2).add (hc2.const_mul 3) using 1
      dsimp [x, u]
      ring
    · convert (hs3.const_mul 2).sub (hs2.const_mul 3) using 1
      dsimp [y, v]
      ring
    · convert (hs3.const_mul (-6)).sub (hs2.const_mul 6) using 1
      dsimp [u, v, x]
      ring
    · convert (hc3.const_mul 6).sub (hc2.const_mul 6) using 1
      dsimp [v, u, y]
      ring
  · simp [u]
  · simp [v]
  · norm_num [x]

end PA
