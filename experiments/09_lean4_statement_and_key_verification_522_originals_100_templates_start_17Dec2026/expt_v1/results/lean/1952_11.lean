import Mathlib

open MeasureTheory

namespace PA

-- @@core

abbrev Point := ℝ × ℝ × ℝ

noncomputable abbrev answer : ℝ := Real.sqrt 2

def dot (p u : Point) : ℝ :=
  p.1 * u.1 + p.2.1 * u.2.1 + p.2.2 * u.2.2

/-- The joining plane is z = 0; the hemisphere lies below it. -/
def hemisphere (r : ℝ) : Set Point :=
  {p | p.1 ^ 2 + p.2.1 ^ 2 + p.2.2 ^ 2 ≤ r ^ 2 ∧
    p.2.2 ≤ 0}

def cylinder (r h : ℝ) : Set Point :=
  {p | p.1 ^ 2 + p.2.1 ^ 2 ≤ r ^ 2 ∧
    0 ≤ p.2.2 ∧ p.2.2 ≤ h}

def body (r h : ℝ) : Set Point :=
  hemisphere r ∪ cylinder r h

/-- Centroid computed using three-dimensional Lebesgue volume. -/
noncomputable def centroid (r h : ℝ) : Point :=
  ((∫ p in body r h, p.1) / (volume (body r h)).toReal,
   (∫ p in body r h, p.2.1) / (volume (body r h)).toReal,
   (∫ p in body r h, p.2.2) / (volume (body r h)).toReal)

/-- The upward vertical direction expressed in body coordinates. -/
def isUnit (u : Point) : Prop :=
  dot u u = 1

/-- The horizontal supporting table expressed in body coordinates
is the plane dot p u = tableLevel r h u. -/
noncomputable def tableLevel (r h : ℝ) (u : Point) : ℝ :=
  sInf ((fun p : Point => dot p u) '' body r h)

def supportedOnHemisphere (r h : ℝ) (u : Point) : Prop :=
  ∃ q ∈ hemisphere r, dot q u = tableLevel r h u

noncomputable def centroidHeight (r h : ℝ) (u : Point) : ℝ :=
  dot (centroid r h) u - tableLevel r h u

/-- Neutral equilibrium means constant gravitational potential
over all orientations supported on the hemispherical surface. -/
def neutralEquilibrium (r h : ℝ) : Prop :=
  ∀ u : Point, isUnit u → supportedOnHemisphere r h u →
    centroidHeight r h u = centroidHeight r h (0, 0, 1)

theorem statement :
    ∀ r h : ℝ, 0 < r → 0 < h →
      (neutralEquilibrium r h ↔ r / h = answer) := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ r h : ℝ, 0 < r ∧ 0 < h :=
  ⟨1, 1, one_pos, one_pos⟩

end PA
