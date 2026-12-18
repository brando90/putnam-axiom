import Mathlib

open Set

namespace PA

-- @@core

/-- Linear functional `x ↦ ⟪(cos θ, sin θ), x⟫`. Its level sets are the lines with normal
direction `θ`, so every line `K` in the plane comes from some `θ`. -/
noncomputable def proj (θ : ℝ) (x : ℝ × ℝ) : ℝ := Real.cos θ * x.1 + Real.sin θ * x.2

/-- Position of the upper support line `L₁` along the normal `θ`. -/
noncomputable def supP (S : Set (ℝ × ℝ)) (θ : ℝ) : ℝ := sSup (proj θ '' S)

/-- Position of the lower support line `L₂` along the normal `θ`. -/
noncomputable def infP (S : Set (ℝ × ℝ)) (θ : ℝ) : ℝ := sInf (proj θ '' S)

/-- The band `B_S(K,t)`: points whose distance from the midline `L̄` is at most `(t/2) w`,
where `w = supP - infP` is the width (distance between the support lines). -/
def band (S : Set (ℝ × ℝ)) (θ t : ℝ) : Set (ℝ × ℝ) :=
  {p | |proj θ p - (supP S θ + infP S θ) / 2| ≤ t / 2 * (supP S θ - infP S θ)}

noncomputable abbrev answer : ℝ := 1 / 3

theorem statement :
    IsLeast {t : ℝ | 0 < t ∧ ∀ S : Set (ℝ × ℝ), S.Nonempty → IsClosed S →
        Bornology.IsBounded S → Convex ℝ S →
        (S ∩ ⋂ θ : ℝ, band S θ t).Nonempty} answer := by
  sorry

-- @@nonvac

-- `statement` has no hypotheses: S is quantified inside the set being minimized.
example : True := trivial

end PA
