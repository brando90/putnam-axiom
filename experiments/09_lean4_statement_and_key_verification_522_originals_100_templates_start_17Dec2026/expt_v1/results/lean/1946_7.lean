import Mathlib
open Real MeasureTheory Set

namespace PA

-- @@core
/-- Lengths of genuine circular arcs `t ↦ (c₁ + r cos t, c₂ + r sin t)`, `t ∈ [α, β]`,
with endpoints on the unit circle, interior strictly inside the unit disc, which bisect
the area of the closed unit disc. Since the arc is the part of the circle `C(c, r)` lying
in the disc, the two parts are `disc ∩ ball c r` and its complement in the disc. -/
def bisectingArcLengths : Set ℝ :=
  {L | ∃ c₁ c₂ r α β : ℝ, 0 < r ∧ α < β ∧ β - α < 2 * π ∧
    (c₁ + r * cos α) ^ 2 + (c₂ + r * sin α) ^ 2 = 1 ∧
    (c₁ + r * cos β) ^ 2 + (c₂ + r * sin β) ^ 2 = 1 ∧
    (∀ t ∈ Ioo α β, (c₁ + r * cos t) ^ 2 + (c₂ + r * sin t) ^ 2 < 1) ∧
    volume {p : ℝ × ℝ | p.1 ^ 2 + p.2 ^ 2 ≤ 1 ∧ (p.1 - c₁) ^ 2 + (p.2 - c₂) ^ 2 < r ^ 2}
      = ENNReal.ofReal (π / 2) ∧
    L = r * (β - α)}

noncomputable abbrev answer : ℝ := 2

theorem statement : IsGLB bisectingArcLengths answer := by sorry

-- @@nonvac
-- A fully proved witness would require computing exactly the area of a lens-shaped
-- intersection of two discs (equal to π/2), which is out of reach without a substantial
-- measure-theoretic development; existence follows from an intermediate-value argument
-- on nearly-diametric configurations, but is not formalized here.

end PA
