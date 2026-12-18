import Mathlib
open MeasureTheory Real

namespace PA

-- @@core
/-- Position at parameter `θ` of a point on a circle of radius `r = a` rolling without
slipping on the inner side of a fixed circle of radius `R = 3a` centred at `O`.
`θ` is the polar angle (about `O`) of the rolling circle's centre, which therefore lies at
distance `R - r` from `O`. Rolling without slipping makes the arc lengths equal, `R θ = r (θ + ψ)`,
so the rolling circle turns by `-(R - r)/r · θ` relative to fixed axes.
`α` is the initial angular position of the tracing point on the rolling circle, so any point
on its circumference can be chosen. -/
noncomputable def curvePt (a : ℝ) (O : ℝ × ℝ) (α θ : ℝ) : ℝ × ℝ :=
  (O.1 + (3 * a - a) * Real.cos θ + a * Real.cos (α - (3 * a - a) / a * θ),
   O.2 + (3 * a - a) * Real.sin θ + a * Real.sin (α - (3 * a - a) / a * θ))

/-- The closed curve traced as the rolling circle's centre makes one full revolution. -/
def curve (a : ℝ) (O : ℝ × ℝ) (α : ℝ) : Set (ℝ × ℝ) :=
  curvePt a O α '' Set.Icc 0 (2 * Real.pi)

/-- Region contained within the curve: the points whose connected component in the
complement of the curve is bounded. Points on the curve itself are included, since their
component is empty; the curve has measure zero. -/
def enclosed (a : ℝ) (O : ℝ × ℝ) (α : ℝ) : Set (ℝ × ℝ) :=
  {p | Bornology.IsBounded (connectedComponentIn (curve a O α)ᶜ p)}

noncomputable abbrev answer (a : ℝ) : ℝ := 2 * Real.pi * a ^ 2

theorem statement (a : ℝ) (ha : 0 < a) (O : ℝ × ℝ) (α : ℝ) :
    volume (enclosed a O α) = ENNReal.ofReal (answer a) := by sorry

-- @@nonvac
theorem nonvacuity : ∃ a : ℝ, ∃ _O : ℝ × ℝ, ∃ _α : ℝ, 0 < a :=
  ⟨1, (0, 0), 0, one_pos⟩

end PA
