import Mathlib

namespace PA

-- @@core
abbrev Point := ℝ × ℝ

def upper (u : ℝ) : Point := (u, u ^ 2)
def lower (t : ℝ) : Point := (t, -(t ^ 2))

def rotate (c s : ℝ) (p : Point) : Point :=
  (c * p.1 - s * p.2, s * p.1 + c * p.2)

noncomputable def speed (t : ℝ) : ℝ :=
  Real.sqrt (1 + 4 * t ^ 2)

-- Signed arc length from the vertex for either parabola.
noncomputable def arc (t : ℝ) : ℝ :=
  ∫ x in (0 : ℝ)..t, speed x

-- No slip from initial vertex contact, with aligned oriented unit tangents.
def RollingPose (t u c s : ℝ) : Prop :=
  arc u = arc t ∧ c ^ 2 + s ^ 2 = 1 ∧
    rotate c s (1 / speed u, 2 * u / speed u) =
      (1 / speed t, -(2 * t) / speed t)

-- The rigid placement identifies the selected contact points.
def place (t u c s : ℝ) (p : Point) : Point :=
  lower t + rotate c s (p - upper u)

noncomputable abbrev answer : Set Point :=
  {p | p.2 = (1 : ℝ) / 4}

theorem statement :
    {p : Point | ∃ t u c s : ℝ,
      RollingPose t u c s ∧
      p = place t u c s (0, (1 : ℝ) / 4)} = answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ t u c s : ℝ, RollingPose t u c s := by
  refine ⟨0, 0, 1, 0, ?_⟩
  norm_num [RollingPose, rotate, speed]

example : True := trivial

end PA
